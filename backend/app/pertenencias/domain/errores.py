class ErrorDePertenencia(ValueError):
    """Error de una regla del dominio de Pertenencias."""


class PuntoInvalido(ErrorDePertenencia):
    pass


class UbicacionInvalida(ErrorDePertenencia):
    pass


class CodigoDeRastreadorInvalido(ErrorDePertenencia):
    pass


class NombreDePertenenciaInvalido(ErrorDePertenencia):
    pass


class RadioInvalido(ErrorDePertenencia):
    pass
