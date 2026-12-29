"""Esquemas de salida de la API de Pertenencias (Pydantic)."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Ubicacion


class UbicacionSalida(BaseModel):
    latitud: float
    longitud: float
    bateria: int
    registrada_en: datetime

    @classmethod
    def desde_dominio(cls, ubicacion: Ubicacion) -> "UbicacionSalida":
        return cls(
            latitud=ubicacion.punto.latitud,
            longitud=ubicacion.punto.longitud,
            bateria=ubicacion.bateria,
            registrada_en=ubicacion.registrada_en,
        )


class RastreadorSalida(BaseModel):
    id: UUID
    codigo: str
    nombre_pertenencia: str
    en_linea: bool
    bateria_baja: bool
    ultima_ubicacion: UbicacionSalida | None

    @classmethod
    def desde_dominio(cls, rastreador: Rastreador) -> "RastreadorSalida":
        ultima = rastreador.ultima_ubicacion
        return cls(
            id=rastreador.id,
            codigo=rastreador.codigo,
            nombre_pertenencia=rastreador.nombre_pertenencia,
            en_linea=rastreador.en_linea(),
            bateria_baja=rastreador.bateria_baja(),
            ultima_ubicacion=UbicacionSalida.desde_dominio(ultima) if ultima else None,
        )
