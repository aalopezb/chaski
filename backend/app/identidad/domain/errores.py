class ErrorDeIdentidad(ValueError):
    """Error de una regla del dominio de Identidad."""


class CorreoInvalido(ErrorDeIdentidad):
    pass


class CodigoDactilarInvalido(ErrorDeIdentidad):
    pass


class ContrasenaInsegura(ErrorDeIdentidad):
    pass


class NombreInvalido(ErrorDeIdentidad):
    pass
