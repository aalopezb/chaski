import pytest

from app.identidad.application.errores import CorreoYaRegistrado
from app.identidad.application.registrar_estudiante import DatosDeRegistro, RegistrarEstudiante
from app.identidad.domain.errores import CodigoDactilarInvalido, ContrasenaInsegura, CorreoInvalido
from tests.identidad.fakes import HasherFalso, RepositorioEnMemoria


def datos(**cambios) -> DatosDeRegistro:
    valores = {
        "nombre": "Abel",
        "apellido": "López",
        "correo": "aalopezb@uce.edu.ec",
        "codigo_dactilar": "V4343V",
        "contrasena": "Chaski2026",
    }
    valores.update(cambios)
    return DatosDeRegistro(**valores)


@pytest.fixture
def repositorio():
    return RepositorioEnMemoria()


@pytest.fixture
def registrar(repositorio):
    return RegistrarEstudiante(repositorio, HasherFalso())


def test_registra_un_estudiante_nuevo_sin_verificar(registrar, repositorio):
    estudiante = registrar.ejecutar(datos())

    assert repositorio.obtener(estudiante.id) == estudiante
    assert estudiante.correo.valor == "aalopezb@uce.edu.ec"
    assert not estudiante.verificado


def test_guarda_los_secretos_cifrados(registrar):
    estudiante = registrar.ejecutar(datos())

    assert estudiante.hash_contrasena == "hash:Chaski2026"
    assert estudiante.hash_codigo_dactilar == "hash:V4343V"


def test_el_codigo_dactilar_se_normaliza_antes_de_cifrar(registrar):
    estudiante = registrar.ejecutar(datos(codigo_dactilar=" v4343v "))

    assert estudiante.hash_codigo_dactilar == "hash:V4343V"


def test_no_permite_dos_cuentas_con_el_mismo_correo(registrar):
    registrar.ejecutar(datos())

    with pytest.raises(CorreoYaRegistrado):
        registrar.ejecutar(datos(correo="AALOPEZB@uce.edu.ec"))


@pytest.mark.parametrize(
    ("cambio", "error"),
    [
        ({"correo": "abel@gmail.com"}, CorreoInvalido),
        ({"codigo_dactilar": "123"}, CodigoDactilarInvalido),
        ({"contrasena": "corta"}, ContrasenaInsegura),
    ],
)
def test_datos_invalidos_no_se_guardan(registrar, repositorio, cambio, error):
    with pytest.raises(error):
        registrar.ejecutar(datos(**cambio))

    assert repositorio.estudiantes == {}
