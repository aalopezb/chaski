import pytest
from argon2 import PasswordHasher

from app.identidad.application.puertos import HasherDeSecretos
from app.identidad.infrastructure.hasher_argon2 import HasherArgon2

# Parámetros bajos solo para que las pruebas corran rápido.
hasher = HasherArgon2(PasswordHasher(time_cost=1, memory_cost=8, parallelism=1))


def test_cumple_el_puerto():
    assert isinstance(hasher, HasherArgon2)
    puerto: HasherDeSecretos = hasher  # si no cumple, ruff/mypy lo marcan
    assert puerto.hashear("Chaski2026")


def test_el_hash_no_contiene_el_secreto():
    resultado = hasher.hashear("Chaski2026")

    assert "Chaski2026" not in resultado
    assert resultado.startswith("$argon2id$")


def test_verifica_el_secreto_correcto():
    resultado = hasher.hashear("Chaski2026")

    assert hasher.verificar("Chaski2026", resultado)


def test_rechaza_un_secreto_incorrecto():
    resultado = hasher.hashear("Chaski2026")

    assert not hasher.verificar("chaski2026", resultado)


def test_el_mismo_secreto_da_hashes_distintos_por_la_sal():
    assert hasher.hashear("V4343V") != hasher.hashear("V4343V")


def test_un_hash_corrupto_no_lanza_error_solo_devuelve_false():
    assert not hasher.verificar("Chaski2026", "esto-no-es-un-hash")


def test_no_permite_cifrar_un_secreto_vacio():
    with pytest.raises(ValueError):
        hasher.hashear("")


def test_detecta_hashes_con_parametros_viejos():
    debil = hasher.hashear("Chaski2026")

    assert HasherArgon2().necesita_rehash(debil)
    assert not hasher.necesita_rehash(debil)
