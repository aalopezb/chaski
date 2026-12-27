from uuid import uuid4

import jwt
import pytest

from app.identidad.application.errores import TokenInvalido
from app.identidad.infrastructure.tokens_jwt import TokensJWT

CLAVE = "clave-de-pruebas-larga-1234567890"


def test_crear_y_leer_un_token():
    tokens = TokensJWT(CLAVE)
    estudiante_id = uuid4()

    token = tokens.crear(estudiante_id, "aalopezb@uce.edu.ec")

    assert tokens.leer(token) == estudiante_id


def test_el_token_lleva_el_correo_y_expira():
    token = TokensJWT(CLAVE, minutos_expiracion=30).crear(uuid4(), "aalopezb@uce.edu.ec")

    datos = jwt.decode(token, CLAVE, algorithms=["HS256"], issuer="chaski-api")

    assert datos["correo"] == "aalopezb@uce.edu.ec"
    assert datos["exp"] - datos["iat"] == 30 * 60


def test_token_expirado_lanza_token_invalido():
    tokens = TokensJWT(CLAVE, minutos_expiracion=-1)
    token = tokens.crear(uuid4(), "a@uce.edu.ec")

    with pytest.raises(TokenInvalido, match="expiró"):
        tokens.leer(token)


def test_token_firmado_con_otra_clave_es_invalido():
    token = TokensJWT("otra-clave-distinta-0123456789abcdef").crear(uuid4(), "a@uce.edu.ec")

    with pytest.raises(TokenInvalido):
        TokensJWT(CLAVE).leer(token)


def test_texto_cualquiera_es_invalido():
    with pytest.raises(TokenInvalido):
        TokensJWT(CLAVE).leer("no-es-un-jwt")


def test_rechaza_claves_cortas():
    with pytest.raises(ValueError):
        TokensJWT("corta")
