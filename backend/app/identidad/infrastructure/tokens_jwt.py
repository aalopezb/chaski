"""Adaptador del puerto GeneradorDeTokens con JWT firmado (HS256)."""

from datetime import UTC, datetime, timedelta
from uuid import UUID

import jwt

from app.identidad.application.errores import TokenInvalido

ALGORITMO = "HS256"
EMISOR = "chaski-api"


class TokensJWT:
    def __init__(self, clave_secreta: str, minutos_expiracion: int = 60):
        if len(clave_secreta) < 32:
            raise ValueError("JWT_SECRET debe tener al menos 32 caracteres")
        self._clave = clave_secreta
        self._duracion = timedelta(minutes=minutos_expiracion)

    def crear(self, estudiante_id: UUID, correo: str) -> str:
        ahora = datetime.now(UTC)
        datos = {
            "sub": str(estudiante_id),
            "correo": correo,
            "iss": EMISOR,
            "iat": ahora,
            "exp": ahora + self._duracion,
        }
        return jwt.encode(datos, self._clave, algorithm=ALGORITMO)

    def leer(self, token: str) -> UUID:
        try:
            datos = jwt.decode(
                token,
                self._clave,
                algorithms=[ALGORITMO],
                issuer=EMISOR,
                options={"require": ["sub", "exp", "iss"]},
            )
            return UUID(datos["sub"])
        except jwt.ExpiredSignatureError as error:
            raise TokenInvalido("La sesión expiró, inicia sesión de nuevo") from error
        except (jwt.InvalidTokenError, ValueError) as error:
            raise TokenInvalido() from error
