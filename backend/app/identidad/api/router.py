"""Endpoints de Identidad: /auth/..."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.identidad.api.dependencias import get_registrar_estudiante
from app.identidad.api.esquemas import EstudianteSalida, RegistroEntrada
from app.identidad.application.errores import CorreoYaRegistrado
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
