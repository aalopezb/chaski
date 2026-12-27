class ErrorDeAplicacion(Exception):
    """Error de un caso de uso (no de una regla del dominio)."""


class CorreoYaRegistrado(ErrorDeAplicacion):
    def __init__(self, correo: str):
        super().__init__(f"Ya existe una cuenta con el correo {correo}")


class CredencialesInvalidas(ErrorDeAplicacion):
    def __init__(self):
        # El mismo mensaje para correo inexistente y contraseña incorrecta:
        # así nadie puede averiguar qué correos tienen cuenta.
        super().__init__("Correo o contraseña incorrectos")


class TokenInvalido(ErrorDeAplicacion):
    def __init__(self, motivo: str = "La sesión no es válida o expiró"):
        super().__init__(motivo)
