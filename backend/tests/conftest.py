"""Fixtures compartidas por todas las pruebas."""

import pytest
from sqlalchemy import text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from app.shared.infrastructure.database import engine


@pytest.fixture
def db():
    """Sesión contra PostgreSQL real que deshace todo al terminar la prueba.

    Necesita la base levantada y migrada:
        docker compose up -d db
        alembic upgrade head
    Si la base no está disponible, la prueba se salta en lugar de fallar.
    """
    try:
        conexion = engine.connect()
        conexion.execute(text("SELECT 1"))
        conexion.rollback()
    except OperationalError:
        pytest.skip("PostgreSQL no está disponible (docker compose up -d db)")

    transaccion = conexion.begin()
    sesion = Session(bind=conexion, join_transaction_mode="create_savepoint")
    try:
        yield sesion
    finally:
        sesion.close()
        transaccion.rollback()
        conexion.close()
