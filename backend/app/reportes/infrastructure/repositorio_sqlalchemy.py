"""Adaptador del RepositorioDeReportes con SQLAlchemy + PostGIS."""

from datetime import datetime
from uuid import UUID

from geoalchemy2 import Geometry, WKTElement
from sqlalchemy import cast, func, select
from sqlalchemy.orm import Session

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.reporte import Reporte
from app.reportes.infrastructure.modelos import ReporteModelo

# PostGIS guarda el punto en binario; con ST_Y/ST_X lo leemos como latitud/longitud.
_LATITUD = func.ST_Y(cast(ReporteModelo.ubicacion, Geometry)).label("latitud")
_LONGITUD = func.ST_X(cast(ReporteModelo.ubicacion, Geometry)).label("longitud")


class RepositorioDeReportesSQLAlchemy:
    def __init__(self, session: Session):
        self._session = session

    def guardar(self, reporte: Reporte) -> None:
        modelo = self._session.get(ReporteModelo, reporte.id) or ReporteModelo(id=reporte.id)
        modelo.autor_id = reporte.autor_id
        modelo.categoria = reporte.categoria
        modelo.descripcion = reporte.descripcion
        modelo.ubicacion = WKTElement(reporte.coordenada.como_wkt(), srid=4326)
        modelo.creado_en = reporte.creado_en
        modelo.activo = reporte.activo
        modelo.moderado_por = reporte.moderado_por
        self._session.add(modelo)
        self._session.flush()

    def obtener(self, reporte_id: UUID) -> Reporte | None:
        fila = self._session.execute(
            select(ReporteModelo, _LATITUD, _LONGITUD).where(ReporteModelo.id == reporte_id)
        ).first()
        return _a_dominio(*fila) if fila else None

    def listar_activos(self, limite: int = 100) -> list[Reporte]:
        filas = self._session.execute(
            select(ReporteModelo, _LATITUD, _LONGITUD)
            .where(ReporteModelo.activo.is_(True))
            .order_by(ReporteModelo.creado_en.desc())
            .limit(limite)
        ).all()
        return [_a_dominio(*fila) for fila in filas]

    def buscar_cercanos(
        self,
        centro: Coordenada,
        radio_metros: int,
        desde: datetime,
        categoria: Categoria | None = None,
        limite: int = 200,
    ) -> list[Reporte]:
        punto = WKTElement(centro.como_wkt(), srid=4326)
        consulta = select(ReporteModelo, _LATITUD, _LONGITUD).where(
            ReporteModelo.activo.is_(True),
            ReporteModelo.creado_en >= desde,
            # ST_DWithin usa el índice GiST; con geography, el radio va en metros.
            func.ST_DWithin(ReporteModelo.ubicacion, punto, radio_metros),
        )
        if categoria is not None:
            consulta = consulta.where(ReporteModelo.categoria == categoria)
        filas = self._session.execute(
            consulta.order_by(func.ST_Distance(ReporteModelo.ubicacion, punto)).limit(limite)
        ).all()
        return [_a_dominio(*fila) for fila in filas]


def _a_dominio(modelo: ReporteModelo, latitud: float, longitud: float) -> Reporte:
    return Reporte(
        id=modelo.id,
        autor_id=modelo.autor_id,
        categoria=modelo.categoria,
        coordenada=Coordenada(latitud, longitud),
        descripcion=modelo.descripcion,
        creado_en=modelo.creado_en,
        activo=modelo.activo,
        moderado_por=modelo.moderado_por,
    )
