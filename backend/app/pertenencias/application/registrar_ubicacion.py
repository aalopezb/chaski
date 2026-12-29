"""Caso de uso: llega una ubicación de un rastreador."""

from dataclasses import dataclass
from datetime import datetime

from app.pertenencias.domain.rastreador import Rastreador, normalizar_codigo
from app.pertenencias.domain.repositorio import RepositorioDeRastreadores
from app.pertenencias.domain.ubicacion import Punto, Ubicacion


class RastreadorDesconocido(Exception):
    def __init__(self, codigo: str):
        super().__init__(f"No existe un rastreador con el código {codigo}")


@dataclass(frozen=True)
class DatosDeUbicacion:
    codigo: str
    latitud: float
    longitud: float
    bateria: int
    registrada_en: datetime


class RegistrarUbicacion:
    def __init__(self, repositorio: RepositorioDeRastreadores):
        self._repositorio = repositorio

    def ejecutar(self, datos: DatosDeUbicacion) -> Rastreador:
        codigo = normalizar_codigo(datos.codigo)
        ubicacion = Ubicacion(
            punto=Punto(datos.latitud, datos.longitud),
            bateria=datos.bateria,
            registrada_en=datos.registrada_en,
        )
        rastreador = self._repositorio.buscar_por_codigo(codigo)
        if rastreador is None:
            raise RastreadorDesconocido(codigo)

        # Un mensaje atrasado entra al historial, pero no cambia dónde está ahora.
        self._repositorio.agregar_ubicacion(rastreador.id, ubicacion)
        rastreador.registrar_ubicacion(ubicacion)
        return rastreador
