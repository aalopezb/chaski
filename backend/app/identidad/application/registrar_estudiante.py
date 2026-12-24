"""Caso de uso: registro verificado de un estudiante."""

from dataclasses import dataclass

from app.identidad.application.errores import CorreoYaRegistrado
from app.identidad.application.puertos import HasherDeSecretos
from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.repositorio import RepositorioDeEstudiantes
from app.identidad.domain.value_objects import CodigoDactilar, Contrasena, CorreoInstitucional


@dataclass(frozen=True)
class DatosDeRegistro:
    nombre: str
    apellido: str
    correo: str
    codigo_dactilar: str
    contrasena: str


class RegistrarEstudiante:
    def __init__(self, repositorio: RepositorioDeEstudiantes, hasher: HasherDeSecretos):
        self._repositorio = repositorio
        self._hasher = hasher

    def ejecutar(self, datos: DatosDeRegistro) -> Estudiante:
        # 1. Validar formatos con los value objects (lanzan error si algo está mal).
        correo = CorreoInstitucional(datos.correo)
        codigo = CodigoDactilar(datos.codigo_dactilar)
        contrasena = Contrasena(datos.contrasena)

        # 2. Un correo solo puede tener una cuenta.
        if self._repositorio.existe_correo(correo):
            raise CorreoYaRegistrado(correo.valor)

        # 3. Crear el estudiante con los secretos cifrados (nunca en texto plano).
        estudiante = Estudiante.registrar(
            nombre=datos.nombre,
            apellido=datos.apellido,
            correo=correo.valor,
            hash_contrasena=self._hasher.hashear(contrasena.valor),
            hash_codigo_dactilar=self._hasher.hashear(codigo.valor),
        )
        self._repositorio.guardar(estudiante)
        return estudiante
