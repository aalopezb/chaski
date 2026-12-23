class ErrorDeReporte(ValueError):
    """Error de una regla del dominio de Reportes."""


class CoordenadaInvalida(ErrorDeReporte):
    pass


class CategoriaInvalida(ErrorDeReporte):
    pass


class DescripcionInvalida(ErrorDeReporte):
    pass
