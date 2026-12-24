"""Adaptador del RepositorioDeEstudiantes con SQLAlchemy."""

from uuid import UUID

from sqlalchemy import exists, select
from sqlalchemy.orm import Session

from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.value_objects import CorreoInstitucional, NombrePersona
from app.identidad.infrastructure.modelos import EstudianteModelo


class RepositorioDeEstudiantesSQLAlchemy:
    def __init__(self, session: Session):
        self._session = session

    def guardar(self, estudiante: Estudiante) -> None:
        modelo = self._session.get(EstudianteModelo, estudiante.id) or EstudianteModelo(
            id=estudiante.id
        )
        modelo.nombre = estudiante.nombre.valor
        modelo.apellido = estudiante.apellido.valor
        modelo.correo = estudiante.correo.valor
        modelo.hash_contrasena = estudiante.hash_contrasena
        modelo.hash_codigo_dactilar = estudiante.hash_codigo_dactilar
        modelo.verificado = estudiante.verificado
        modelo.creado_en = estudiante.creado_en
        self._session.add(modelo)
        self._session.flush()

    def obtener(self, estudiante_id: UUID) -> Estudiante | None:
        modelo = self._session.get(EstudianteModelo, estudiante_id)
        return _a_dominio(modelo) if modelo else None

    def buscar_por_correo(self, correo: CorreoInstitucional) -> Estudiante | None:
        modelo = self._session.scalar(
            select(EstudianteModelo).where(EstudianteModelo.correo == correo.valor)
        )
        return _a_dominio(modelo) if modelo else None

    def existe_correo(self, correo: CorreoInstitucional) -> bool:
        return bool(
            self._session.scalar(select(exists().where(EstudianteModelo.correo == correo.valor)))
        )


def _a_dominio(modelo: EstudianteModelo) -> Estudiante:
    return Estudiante(
        id=modelo.id,
        nombre=NombrePersona(modelo.nombre),
        apellido=NombrePersona(modelo.apellido),
        correo=CorreoInstitucional(modelo.correo),
        hash_contrasena=modelo.hash_contrasena,
        hash_codigo_dactilar=modelo.hash_codigo_dactilar,
        verificado=modelo.verificado,
        creado_en=modelo.creado_en,
    )
