"""Arma los casos de uso de Pertenencias con sus adaptadores reales."""

from fastapi import Depends
from sqlalchemy.orm import Session

from app.pertenencias.application.consultar_rastreadores import (
    ConsultarHistorial,
    ListarMisRastreadores,
)
from app.pertenencias.infrastructure.repositorio_sqlalchemy import (
    RepositorioDeRastreadoresSQLAlchemy,
)
from app.shared.infrastructure.database import get_db


def get_repositorio_rastreadores(db: Session = Depends(get_db)):
    return RepositorioDeRastreadoresSQLAlchemy(db)


def get_listar_rastreadores(
    repositorio=Depends(get_repositorio_rastreadores),
) -> ListarMisRastreadores:
    return ListarMisRastreadores(repositorio)


def get_consultar_historial(
    repositorio=Depends(get_repositorio_rastreadores),
) -> ConsultarHistorial:
    return ConsultarHistorial(repositorio)
