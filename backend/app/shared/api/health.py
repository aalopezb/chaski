"""Endpoint de salud: confirma que la API y la base de datos responden."""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.shared.infrastructure.database import get_db

router = APIRouter(tags=["salud"])


@router.get("/health")
def health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"estado": "error", "base_de_datos": "sin conexión"},
        )
    return {"estado": "ok", "base_de_datos": "ok"}
