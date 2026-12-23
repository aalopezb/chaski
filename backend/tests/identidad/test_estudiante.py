import pytest

from app.identidad.domain.errores import CorreoInvalido
from app.identidad.domain.estudiante import Estudiante


def registrar(**cambios) -> Estudiante:
    datos = {
        "nombre": "abel",
        "apellido": "lópez",
        "correo": "aalopezb@uce.edu.ec",
        "hash_contrasena": "$argon2id$hash-contrasena",
        "hash_codigo_dactilar": "$argon2id$hash-codigo",
    }
    datos.update(cambios)
    return Estudiante.registrar(**datos)


def test_registrar_crea_un_estudiante_sin_verificar():
    estudiante = registrar()

    assert estudiante.nombre_completo == "Abel López"
    assert estudiante.correo.valor == "aalopezb@uce.edu.ec"
    assert not estudiante.verificado
    assert estudiante.id is not None


def test_registrar_con_correo_externo_lanza_error():
    with pytest.raises(CorreoInvalido):
        registrar(correo="abel@gmail.com")


def test_verificar_marca_al_estudiante_como_verificado():
    estudiante = registrar()

    estudiante.verificar()

    assert estudiante.verificado


def test_cambiar_hash_contrasena():
    estudiante = registrar()

    estudiante.cambiar_hash_contrasena("$argon2id$nuevo")

    assert estudiante.hash_contrasena == "$argon2id$nuevo"


def test_la_identidad_depende_solo_del_id():
    a, b = registrar(), registrar()

    assert a != b
    assert a == a
    assert len({a, b}) == 2
