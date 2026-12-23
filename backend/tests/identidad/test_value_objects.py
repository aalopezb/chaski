import pytest

from app.identidad.domain.errores import (
    CodigoDactilarInvalido,
    ContrasenaInsegura,
    CorreoInvalido,
    NombreInvalido,
)
from app.identidad.domain.value_objects import (
    CodigoDactilar,
    Contrasena,
    CorreoInstitucional,
    NombrePersona,
)

# --- CorreoInstitucional ---


def test_correo_institucional_valido_se_normaliza_a_minusculas():
    correo = CorreoInstitucional("  AALopezB@UCE.edu.ec ")

    assert correo.valor == "aalopezb@uce.edu.ec"
    assert correo.usuario == "aalopezb"
    assert str(correo) == "aalopezb@uce.edu.ec"


@pytest.mark.parametrize(
    "correo",
    ["", "aalopezb@gmail.com", "aalopezb@uce.edu.ec.com", "@uce.edu.ec", "con espacio@uce.edu.ec"],
)
def test_correo_no_institucional_lanza_error(correo):
    with pytest.raises(CorreoInvalido):
        CorreoInstitucional(correo)


def test_dos_correos_iguales_son_el_mismo_value_object():
    assert CorreoInstitucional("a@uce.edu.ec") == CorreoInstitucional("A@UCE.EDU.EC")


# --- CodigoDactilar ---


@pytest.mark.parametrize(("entrada", "esperado"), [("V4343V", "V4343V"), (" v4343v ", "V4343V")])
def test_codigo_dactilar_valido(entrada, esperado):
    assert CodigoDactilar(entrada).valor == esperado


@pytest.mark.parametrize("codigo", ["", "V4343", "V4343V4242", "443434", "VV343V", "V43-3V"])
def test_codigo_dactilar_invalido(codigo):
    with pytest.raises(CodigoDactilarInvalido):
        CodigoDactilar(codigo)


def test_el_codigo_dactilar_no_se_muestra_completo_en_repr():
    assert "4343" not in repr(CodigoDactilar("V4343V"))


# --- Contrasena ---


def test_contrasena_segura():
    assert Contrasena("Chaski2026").valor == "Chaski2026"


@pytest.mark.parametrize("contrasena", ["", "corta1", "solotexto", "12345678"])
def test_contrasena_insegura(contrasena):
    with pytest.raises(ContrasenaInsegura):
        Contrasena(contrasena)


def test_la_contrasena_no_se_muestra_en_repr():
    assert "Chaski2026" not in repr(Contrasena("Chaski2026"))


# --- NombrePersona ---


def test_nombre_se_limpia_y_capitaliza():
    assert NombrePersona("  maría   josé ").valor == "María José"


@pytest.mark.parametrize("nombre", ["", "A", "Abel123", "x" * 51])
def test_nombre_invalido(nombre):
    with pytest.raises(NombreInvalido):
        NombrePersona(nombre)
