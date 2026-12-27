"""Arma los casos de uso con sus adaptadores reales (inyección de dependencias)."""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.config import get_settings
from app.identidad.application.errores import TokenInvalido
from app.identidad.application.iniciar_sesion import IniciarSesion
from app.identidad.application.registrar_estudiante import RegistrarEstudiante
from app.identidad.application.verificacion import EnviarCodigoDeVerificacion, VerificarCorreo
from app.identidad.domain.estudiante import Estudiante
from app.identidad.infrastructure.hasher_argon2 import HasherArgon2
from app.identidad.infrastructure.notificador_consola import NotificadorConsola
from app.identidad.infrastructure.repositorio_sqlalchemy import (
    RepositorioDeCodigosSQLAlchemy,
    RepositorioDeEstudiantesSQLAlchemy,
)
from app.identidad.infrastructure.tokens_jwt import TokensJWT
from app.shared.infrastructure.database import get_db

_hasher = HasherArgon2()


def get_hasher() -> HasherArgon2:
    return _hasher


def get_repositorio_estudiantes(db: Session = Depends(get_db)):
    return RepositorioDeEstudiantesSQLAlchemy(db)


def get_registrar_estudiante(
    repositorio=Depends(get_repositorio_estudiantes),
    hasher=Depends(get_hasher),
) -> RegistrarEstudiante:
    return RegistrarEstudiante(repositorio, hasher)


def get_tokens() -> TokensJWT:
    ajustes = get_settings()
    return TokensJWT(ajustes.jwt_secret, ajustes.jwt_minutos_expiracion)


def get_iniciar_sesion(
    repositorio=Depends(get_repositorio_estudiantes),
    hasher=Depends(get_hasher),
    tokens=Depends(get_tokens),
) -> IniciarSesion:
    return IniciarSesion(repositorio, hasher, tokens)


_bearer = HTTPBearer(auto_error=False)


def get_estudiante_actual(
    credenciales: HTTPAuthorizationCredentials | None = Depends(_bearer),
    tokens=Depends(get_tokens),
    repositorio=Depends(get_repositorio_estudiantes),
) -> Estudiante:
    """Dependencia para endpoints que requieren sesión: Authorization: Bearer <token>."""
    no_autorizado = HTTPException(
        status.HTTP_401_UNAUTHORIZED,
        "Inicia sesión para continuar",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if credenciales is None:
        raise no_autorizado
    try:
        estudiante_id = tokens.leer(credenciales.credentials)
    except TokenInvalido as error:
        no_autorizado.detail = str(error)
        raise no_autorizado from error
    estudiante = repositorio.obtener(estudiante_id)
    if estudiante is None:
        raise no_autorizado
    return estudiante


def get_repositorio_codigos(db: Session = Depends(get_db)):
    return RepositorioDeCodigosSQLAlchemy(db)


def get_notificador() -> NotificadorConsola:
    return NotificadorConsola()


def get_enviar_codigo(
    repositorio=Depends(get_repositorio_estudiantes),
    codigos=Depends(get_repositorio_codigos),
    hasher=Depends(get_hasher),
    notificador=Depends(get_notificador),
) -> EnviarCodigoDeVerificacion:
    return EnviarCodigoDeVerificacion(repositorio, codigos, hasher, notificador)


def get_verificar_correo(
    repositorio=Depends(get_repositorio_estudiantes),
    codigos=Depends(get_repositorio_codigos),
    hasher=Depends(get_hasher),
) -> VerificarCorreo:
    return VerificarCorreo(repositorio, codigos, hasher)
