class ErrorDeAplicacion(Exception):
    """Error de un caso de uso (no de una regla del dominio)."""


class CorreoYaRegistrado(ErrorDeAplicacion):
    def __init__(self, correo: str):
        super().__init__(f"Ya existe una cuenta con el correo {correo}")
