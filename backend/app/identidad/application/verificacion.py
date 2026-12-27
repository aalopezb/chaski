"""Casos de uso de verificación de correo: enviar el código y confirmarlo."""

from app.identidad.application.errores import CodigoExpirado, CodigoIncorrecto
from app.identidad.application.puertos import HasherDeSecretos, NotificadorDeCodigos
from app.identidad.domain.codigo_verificacion import CodigoVerificacion, generar_codigo
from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.repositorio import RepositorioDeCodigos, RepositorioDeEstudiantes
from app.identidad.domain.value_objects import CorreoInstitucional


class EnviarCodigoDeVerificacion:
    def __init__(
        self,
        repositorio_estudiantes: RepositorioDeEstudiantes,
        repositorio_codigos: RepositorioDeCodigos,
        hasher: HasherDeSecretos,
        notificador: NotificadorDeCodigos,
    ):
        self._estudiantes = repositorio_estudiantes
        self._codigos = repositorio_codigos
        self._hasher = hasher
        self._notificador = notificador

    def ejecutar(self, correo: str) -> None:
        """Genera un código nuevo y lo envía. Si el correo no existe o ya está verificado,
        no hace nada (y no lo dice), para no revelar qué correos tienen cuenta."""
        estudiante = self._estudiantes.buscar_por_correo(CorreoInstitucional(correo))
        if estudiante is None or estudiante.verificado:
            return
        self.enviar_a(estudiante)

    def enviar_a(self, estudiante: Estudiante) -> None:
        codigo = generar_codigo()
        self._codigos.guardar(
            CodigoVerificacion(
                estudiante_id=estudiante.id, hash_codigo=self._hasher.hashear(codigo)
            )
        )
        self._notificador.enviar(estudiante.correo.valor, estudiante.nombre.valor, codigo)


class VerificarCorreo:
    def __init__(
        self,
        repositorio_estudiantes: RepositorioDeEstudiantes,
        repositorio_codigos: RepositorioDeCodigos,
        hasher: HasherDeSecretos,
    ):
        self._estudiantes = repositorio_estudiantes
        self._codigos = repositorio_codigos
        self._hasher = hasher

    def ejecutar(self, correo: str, codigo: str) -> Estudiante:
        estudiante = self._estudiantes.buscar_por_correo(CorreoInstitucional(correo))
        if estudiante is None:
            raise CodigoExpirado()
        if estudiante.verificado:
            return estudiante

        guardado = self._codigos.obtener(estudiante.id)
        if guardado is None or guardado.expirado() or guardado.bloqueado():
            raise CodigoExpirado()

        if not self._hasher.verificar(codigo.strip(), guardado.hash_codigo):
            guardado.registrar_intento_fallido()
            self._codigos.guardar(guardado)
            raise CodigoIncorrecto(guardado.intentos_restantes)

        estudiante.verificar()
        self._estudiantes.guardar(estudiante)
        self._codigos.eliminar(estudiante.id)
        return estudiante
