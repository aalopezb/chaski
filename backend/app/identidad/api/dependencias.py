"""Arma los casos de uso con sus adaptadores reales (inyección de dependencias)."""

from fastapi import Depends
from sqlalchemy.orm import Session

from app.identidad.application.registrar_estudiante import RegistrarEstudiante
from app.identidad.infrastructure.hasher_argon2 import HasherArgon2
from app.identidad.infrastructure.repositorio_sqlalchemy import RepositorioDeEstudiantesSQLAlchemy
from app.shared.infrastructure.database import get_db

_hasher = HasherArgon2()


def get_hasher() -> HasherArgon2:
    return _hasher


def get_repositorio_estudiantes(db: Session = Depends(get_db)):
    return RepositorioDeEstudiantesSQLAlchemy(db)


def get_registrar_estudiante(
    repositorio=Depends(get_repositorio_estudiantes),
    hasher=Depends(get_hasher),
) -> RegistrarEstudiante:
    return RegistrarEstudiante(repositorio, hasher)
