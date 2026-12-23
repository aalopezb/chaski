"""Categorías del mapa colaborativo (sistema de cuatro colores del informe)."""

from enum import StrEnum

from app.reportes.domain.errores import CategoriaInvalida


class Categoria(StrEnum):
    ROJO = "rojo"
    AMARILLO = "amarillo"
    VERDE = "verde"
    GRIS = "gris"

    @property
    def nombre(self) -> str:
        return _NOMBRES[self]

    @property
    def descripcion(self) -> str:
        return _DESCRIPCIONES[self]

    @property
    def es_incidente(self) -> bool:
        """Solo los reportes rojos son incidentes de inseguridad."""
        return self is Categoria.ROJO

    @classmethod
    def desde_texto(cls, valor: str) -> "Categoria":
        try:
            return cls(valor.strip().lower())
        except ValueError as error:
            opciones = ", ".join(c.value for c in cls)
            raise CategoriaInvalida(
                f"Categoría '{valor}' no existe. Opciones: {opciones}"
            ) from error


_NOMBRES = {
    Categoria.ROJO: "Incidentes / Inseguridad",
    Categoria.AMARILLO: "Precaución",
    Categoria.VERDE: "Lugares seguros",
    Categoria.GRIS: "Otros",
}

_DESCRIPCIONES = {
    Categoria.ROJO: "Robos, asaltos, intentos de asalto, acoso, amenazas y peligro inmediato.",
    Categoria.AMARILLO: (
        "Poca iluminación, congestión vehicular, personas sospechosas y riesgo preventivo."
    ),
    Categoria.VERDE: (
        "Puntos de auxilio, presencia policial, garitas de seguridad y zonas de asistencia."
    ),
    Categoria.GRIS: "Eventos o alertas comunitarias que no encajan en las otras categorías.",
}
