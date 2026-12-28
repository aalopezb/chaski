"""Esquemas de entrada y salida de la API de Reportes (Pydantic)."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field

from app.reportes.application.consultar_cercanos import ReporteCercano
from app.reportes.domain.reporte import MAX_CARACTERES_DESCRIPCION, Reporte


class ReporteEntrada(BaseModel):
    categoria: str = Field(description="rojo, amarillo, verde o gris", examples=["rojo"])
    latitud: float = Field(examples=[-0.2001])
    longitud: float = Field(examples=[-78.5035])
    descripcion: str | None = Field(
        default=None,
        description=f"Opcional, hasta {MAX_CARACTERES_DESCRIPCION} caracteres",
        examples=["Robo de celular en la parada del bus"],
    )


class ReporteSalida(BaseModel):
    id: UUID
    categoria: str
    categoria_nombre: str
    descripcion: str | None
    latitud: float
    longitud: float
    creado_en: datetime

    @classmethod
    def desde_dominio(cls, reporte: Reporte) -> "ReporteSalida":
        return cls(
            id=reporte.id,
            categoria=reporte.categoria.value,
            categoria_nombre=reporte.categoria.nombre,
            descripcion=reporte.descripcion,
            latitud=reporte.coordenada.latitud,
            longitud=reporte.coordenada.longitud,
            creado_en=reporte.creado_en,
        )


class ReporteCercanoSalida(ReporteSalida):
    distancia_metros: float

    @classmethod
    def desde_cercano(cls, cercano: ReporteCercano) -> "ReporteCercanoSalida":
        base = ReporteSalida.desde_dominio(cercano.reporte)
        return cls(**base.model_dump(), distancia_metros=cercano.distancia_metros)
