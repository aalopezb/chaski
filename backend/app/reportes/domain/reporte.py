"""Entidad Reporte: aviso de un estudiante en un punto del mapa."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import UUID, uuid4

from app.reportes.domain.categoria import Categoria
from app.reportes.domain.coordenada import Coordenada
from app.reportes.domain.errores import DescripcionInvalida

MAX_CARACTERES_DESCRIPCION = 280


@dataclass(eq=False, slots=True)
class Reporte:
    autor_id: UUID
    categoria: Categoria
    coordenada: Coordenada
    descripcion: str | None = None
    id: UUID = field(default_factory=uuid4)
    creado_en: datetime = field(default_factory=lambda: datetime.now(UTC))
    activo: bool = True
    # Quién lo marcó como falso. None si nadie lo ha hecho.
    moderado_por: UUID | None = None

    def __post_init__(self) -> None:
        self.descripcion = _limpiar_descripcion(self.descripcion)

    @classmethod
    def crear(
        cls,
        autor_id: UUID,
        categoria: Categoria | str,
        latitud: float,
        longitud: float,
        descripcion: str | None = None,
    ) -> "Reporte":
        if isinstance(categoria, str):
            categoria = Categoria.desde_texto(categoria)
        return cls(
            autor_id=autor_id,
            categoria=categoria,
            coordenada=Coordenada(latitud, longitud),
            descripcion=descripcion,
        )

    @property
    def es_incidente(self) -> bool:
        return self.categoria.es_incidente

    @property
    def es_falso(self) -> bool:
        return self.moderado_por is not None

    def marcar_como_falso(self, moderador_id: UUID) -> None:
        """Deja de verse en el mapa. No se borra, para saber quién lo creó y quién lo retiró."""
        if self.es_falso:
            return
        self.activo = False
        self.moderado_por = moderador_id

    def __eq__(self, otro: object) -> bool:
        # Dos entidades son la misma si tienen el mismo id.
        return isinstance(otro, Reporte) and otro.id == self.id

    def __hash__(self) -> int:
        return hash(self.id)


def _limpiar_descripcion(texto: str | None) -> str | None:
    if texto is None:
        return None
    texto = " ".join(texto.split())
    if not texto:
        return None
    if len(texto) > MAX_CARACTERES_DESCRIPCION:
        raise DescripcionInvalida(
            f"La descripción admite hasta {MAX_CARACTERES_DESCRIPCION} caracteres"
        )
    return texto
