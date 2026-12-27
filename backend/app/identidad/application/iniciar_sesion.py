"""Caso de uso: inicio de sesión con correo institucional y contraseña."""

from dataclasses import dataclass

from app.identidad.application.errores import CredencialesInvalidas, EstudianteNoVerificado
from app.identidad.application.puertos import GeneradorDeTokens, HasherDeSecretos
from app.identidad.domain.errores import CorreoInvalido
from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.repositorio import RepositorioDeEstudiantes
from app.identidad.domain.value_objects import CorreoInstitucional


@dataclass(frozen=True)
class Sesion:
    token: str
    estudiante: Estudiante


class IniciarSesion:
    def __init__(
        self,
        repositorio: RepositorioDeEstudiantes,
        hasher: HasherDeSecretos,
        tokens: GeneradorDeTokens,
    ):
        self._repositorio = repositorio
        self._hasher = hasher
        self._tokens = tokens

    def ejecutar(self, correo: str, contrasena: str) -> Sesion:
        try:
            correo_vo = CorreoInstitucional(correo)
        except CorreoInvalido as error:
            raise CredencialesInvalidas() from error

        estudiante = self._repositorio.buscar_por_correo(correo_vo)
        if estudiante is None or not self._hasher.verificar(contrasena, estudiante.hash_contrasena):
            raise CredencialesInvalidas()

        # Solo entra quien confirmó su correo institucional (tarea 1.12).
        if not estudiante.verificado:
            raise EstudianteNoVerificado()

        # Si cambiamos los parámetros de argon2, el hash se actualiza al entrar.
        if self._hasher.necesita_rehash(estudiante.hash_contrasena):
            estudiante.cambiar_hash_contrasena(self._hasher.hashear(contrasena))
            self._repositorio.guardar(estudiante)

        token = self._tokens.crear(estudiante.id, estudiante.correo.valor)
        return Sesion(token=token, estudiante=estudiante)
