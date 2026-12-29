"""Adaptador del RepositorioDeRastreadores con SQLAlchemy + PostGIS."""

from uuid import UUID

from geoalchemy2 import Geometry, WKTElement
from sqlalchemy import cast, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.domain.ubicacion import Punto, Ubicacion
from app.pertenencias.infrastructure.modelos import RastreadorModelo, UbicacionModelo


class RepositorioDeRastreadoresSQLAlchemy:
    def __init__(self, session: Session):
        self._session = session

    def guardar(self, rastreador: Rastreador) -> None:
        modelo = self._session.get(RastreadorModelo, rastreador.id) or RastreadorModelo(
            id=rastreador.id
        )
        modelo.codigo = rastreador.codigo
        modelo.dueno_id = rastreador.dueno_id
        modelo.nombre_pertenencia = rastreador.nombre_pertenencia
        self._session.add(modelo)
        self._session.flush()

    def obtener(self, rastreador_id: UUID) -> Rastreador | None:
        modelo = self._session.get(RastreadorModelo, rastreador_id)
        return self._a_dominio(modelo) if modelo else None

    def buscar_por_codigo(self, codigo: str) -> Rastreador | None:
        modelo = self._session.scalar(
            select(RastreadorModelo).where(RastreadorModelo.codigo == codigo)
        )
        return self._a_dominio(modelo) if modelo else None

    def listar_por_dueno(self, dueno_id: UUID) -> list[Rastreador]:
        modelos = self._session.scalars(
            select(RastreadorModelo)
            .where(RastreadorModelo.dueno_id == dueno_id)
            .order_by(RastreadorModelo.nombre_pertenencia)
        )
        return [self._a_dominio(modelo) for modelo in modelos]

    def agregar_ubicacion(self, rastreador_id: UUID, ubicacion: Ubicacion) -> bool:
        # RETURNING solo devuelve el id si la fila se insertó de verdad.
        id_nuevo = self._session.scalar(
            insert(UbicacionModelo)
            .values(
                rastreador_id=rastreador_id,
                punto=WKTElement(ubicacion.punto.como_wkt(), srid=4326),
                bateria=ubicacion.bateria,
                registrada_en=ubicacion.registrada_en,
            )
            .on_conflict_do_nothing(constraint="uq_ubicaciones_rastreador_fecha")
            .returning(UbicacionModelo.id)
        )
        return id_nuevo is not None

    def historial(self, rastreador_id: UUID, limite: int = 100) -> list[Ubicacion]:
        filas = self._session.execute(
            select(
                func.ST_Y(cast(UbicacionModelo.punto, Geometry)),
                func.ST_X(cast(UbicacionModelo.punto, Geometry)),
                UbicacionModelo.bateria,
                UbicacionModelo.registrada_en,
            )
            .where(UbicacionModelo.rastreador_id == rastreador_id)
            .order_by(UbicacionModelo.registrada_en.desc())
            .limit(limite)
        )
        return [
            Ubicacion(Punto(latitud, longitud), bateria, registrada_en)
            for latitud, longitud, bateria, registrada_en in filas
        ]

    def _a_dominio(self, modelo: RastreadorModelo) -> Rastreador:
        # La última ubicación no se guarda aparte: es la primera del historial.
        ultima = self.historial(modelo.id, limite=1)
        return Rastreador(
            id=modelo.id,
            codigo=modelo.codigo,
            dueno_id=modelo.dueno_id,
            nombre_pertenencia=modelo.nombre_pertenencia,
            ultima_ubicacion=ultima[0] if ultima else None,
        )
