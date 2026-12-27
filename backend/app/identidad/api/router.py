"""Endpoints de Identidad: /auth/..."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.identidad.api.dependencias import (
    get_enviar_codigo,
    get_estudiante_actual,
    get_iniciar_sesion,
    get_registrar_estudiante,
    get_verificar_correo,
)
from app.identidad.api.esquemas import (
    EstudianteSalida,
    LoginEntrada,
    Mensaje,
    ReenviarEntrada,
    RegistroEntrada,
    TokenSalida,
    VerificarEntrada,
)
from app.identidad.application.errores import (
    CodigoExpirado,
    CodigoIncorrecto,
    CorreoYaRegistrado,
    CredencialesInvalidas,
    EstudianteNoVerificado,
)
from app.identidad.application.iniciar_sesion import IniciarSesion
from app.identidad.application.registrar_estudiante import DatosDeRegistro, RegistrarEstudiante
from app.identidad.application.verificacion import EnviarCodigoDeVerificacion, VerificarCorreo
from app.identidad.domain.estudiante import Estudiante
from app.shared.infrastructure.database import get_db

router = APIRouter(prefix="/auth", tags=["identidad"])


def _salida(estudiante: Estudiante) -> EstudianteSalida:
    return EstudianteSalida(
        id=estudiante.id,
        nombre_completo=estudiante.nombre_completo,
        correo=estudiante.correo.valor,
        verificado=estudiante.verificado,
    )


@router.post("/registro", status_code=status.HTTP_201_CREATED, response_model=EstudianteSalida)
def registrar(
    entrada: RegistroEntrada,
    caso_de_uso: RegistrarEstudiante = Depends(get_registrar_estudiante),
    enviar_codigo: EnviarCodigoDeVerificacion = Depends(get_enviar_codigo),
    db: Session = Depends(get_db),
):
    try:
        estudiante = caso_de_uso.ejecutar(DatosDeRegistro(**entrada.model_dump()))
    except CorreoYaRegistrado as error:
        raise HTTPException(status.HTTP_409_CONFLICT, str(error)) from error
    enviar_codigo.enviar_a(estudiante)
    db.commit()
    return _salida(estudiante)


@router.post("/login", response_model=TokenSalida)
def login(
    entrada: LoginEntrada,
    caso_de_uso: IniciarSesion = Depends(get_iniciar_sesion),
    db: Session = Depends(get_db),
):
    try:
        sesion = caso_de_uso.ejecutar(entrada.correo, entrada.contrasena)
    except CredencialesInvalidas as error:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, str(error)) from error
    except EstudianteNoVerificado as error:
        raise HTTPException(status.HTTP_403_FORBIDDEN, str(error)) from error
    db.commit()  # por si se actualizó el hash de la contraseña
    return TokenSalida(access_token=sesion.token, estudiante=_salida(sesion.estudiante))


@router.get("/yo", response_model=EstudianteSalida)
def yo(estudiante: Estudiante = Depends(get_estudiante_actual)):
    """Datos del estudiante dueño del token. Sirve para probar la sesión."""
    return _salida(estudiante)


@router.post("/verificar", response_model=EstudianteSalida)
def verificar(
    entrada: VerificarEntrada,
    caso_de_uso: VerificarCorreo = Depends(get_verificar_correo),
    db: Session = Depends(get_db),
):
    """Confirma el correo con el código de 6 dígitos.
    En desarrollo el código se imprime en la consola donde corre uvicorn."""
    try:
        estudiante = caso_de_uso.ejecutar(entrada.correo, entrada.codigo)
    except CodigoIncorrecto as error:
        db.commit()  # guarda el intento fallido
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(error)) from error
    except CodigoExpirado as error:
        raise HTTPException(status.HTTP_410_GONE, str(error)) from error
    db.commit()
    return _salida(estudiante)


@router.post("/reenviar-codigo", response_model=Mensaje)
def reenviar_codigo(
    entrada: ReenviarEntrada,
    caso_de_uso: EnviarCodigoDeVerificacion = Depends(get_enviar_codigo),
    db: Session = Depends(get_db),
):
    caso_de_uso.ejecutar(entrada.correo)
    db.commit()
    # Misma respuesta exista o no la cuenta, para no revelar correos registrados.
    return Mensaje(mensaje="Si la cuenta existe y no está verificada, enviamos un código nuevo")
