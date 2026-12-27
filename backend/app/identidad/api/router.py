"""Endpoints de Identidad: /auth/..."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.identidad.api.dependencias import (
    get_estudiante_actual,
    get_iniciar_sesion,
    get_registrar_estudiante,
)
from app.identidad.api.esquemas import (
    EstudianteSalida,
    LoginEntrada,
    RegistroEntrada,
    TokenSalida,
)
from app.identidad.application.errores import CorreoYaRegistrado, CredencialesInvalidas
from app.identidad.application.iniciar_sesion import IniciarSesion
from app.identidad.application.registrar_estudiante import DatosDeRegistro, RegistrarEstudiante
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
    db: Session = Depends(get_db),
):
    try:
        estudiante = caso_de_uso.ejecutar(DatosDeRegistro(**entrada.model_dump()))
    except CorreoYaRegistrado as error:
        raise HTTPException(status.HTTP_409_CONFLICT, str(error)) from error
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
    db.commit()  # por si se actualizó el hash de la contraseña
    return TokenSalida(access_token=sesion.token, estudiante=_salida(sesion.estudiante))


@router.get("/yo", response_model=EstudianteSalida)
def yo(estudiante: Estudiante = Depends(get_estudiante_actual)):
    """Datos del estudiante dueño del token. Sirve para probar la sesión."""
    return _salida(estudiante)
