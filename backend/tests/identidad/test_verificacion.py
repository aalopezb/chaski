from datetime import UTC, datetime, timedelta

import pytest

from app.identidad.application.errores import CodigoExpirado, CodigoIncorrecto
from app.identidad.application.verificacion import EnviarCodigoDeVerificacion, VerificarCorreo
from app.identidad.domain.codigo_verificacion import MAX_INTENTOS, generar_codigo
from app.identidad.domain.estudiante import Estudiante
from tests.identidad.fakes import (
    HasherFalso,
    NotificadorFalso,
    RepositorioDeCodigosEnMemoria,
    RepositorioEnMemoria,
)

CORREO = "aalopezb@uce.edu.ec"


@pytest.fixture
def entorno():
    estudiantes = RepositorioEnMemoria()
    codigos = RepositorioDeCodigosEnMemoria()
    notificador = NotificadorFalso()
    estudiante = Estudiante.registrar("Abel", "López", CORREO, "hash:Chaski2026", "hash:x")
    estudiantes.guardar(estudiante)
    enviar = EnviarCodigoDeVerificacion(estudiantes, codigos, HasherFalso(), notificador)
    verificar = VerificarCorreo(estudiantes, codigos, HasherFalso())
    return estudiante, codigos, notificador, enviar, verificar


def test_generar_codigo_da_6_digitos():
    for _ in range(50):
        codigo = generar_codigo()
        assert len(codigo) == 6
        assert codigo.isdigit()


def test_enviar_guarda_el_codigo_cifrado_y_lo_notifica(entorno):
    estudiante, codigos, notificador, enviar, _ = entorno

    enviar.ejecutar(CORREO)

    codigo = notificador.enviados[CORREO]
    assert codigos.obtener(estudiante.id).hash_codigo == f"hash:{codigo}"


def test_enviar_a_un_correo_inexistente_no_hace_nada(entorno):
    _, codigos, notificador, enviar, _ = entorno

    enviar.ejecutar("nadie@uce.edu.ec")

    assert notificador.enviados == {}
    assert codigos.codigos == {}


def test_codigo_correcto_verifica_y_borra_el_codigo(entorno):
    estudiante, codigos, notificador, enviar, verificar = entorno
    enviar.ejecutar(CORREO)

    resultado = verificar.ejecutar(CORREO, notificador.enviados[CORREO])

    assert resultado.verificado
    assert codigos.obtener(estudiante.id) is None


def test_codigo_incorrecto_descuenta_intentos(entorno):
    _, _, notificador, enviar, verificar = entorno
    enviar.ejecutar(CORREO)
    incorrecto = "000000" if notificador.enviados[CORREO] != "000000" else "111111"

    with pytest.raises(CodigoIncorrecto) as error:
        verificar.ejecutar(CORREO, incorrecto)

    assert error.value.intentos_restantes == MAX_INTENTOS - 1


def test_despues_de_5_intentos_el_codigo_se_bloquea(entorno):
    _, _, notificador, enviar, verificar = entorno
    enviar.ejecutar(CORREO)
    correcto = notificador.enviados[CORREO]
    incorrecto = "000000" if correcto != "000000" else "111111"
    for _ in range(MAX_INTENTOS):
        with pytest.raises(CodigoIncorrecto):
            verificar.ejecutar(CORREO, incorrecto)

    with pytest.raises(CodigoExpirado):
        verificar.ejecutar(CORREO, correcto)


def test_codigo_expirado(entorno):
    estudiante, codigos, notificador, enviar, verificar = entorno
    enviar.ejecutar(CORREO)
    codigos.obtener(estudiante.id).expira_en = datetime.now(UTC) - timedelta(seconds=1)

    with pytest.raises(CodigoExpirado):
        verificar.ejecutar(CORREO, notificador.enviados[CORREO])


def test_sin_codigo_enviado_lanza_expirado(entorno):
    *_, verificar = entorno

    with pytest.raises(CodigoExpirado):
        verificar.ejecutar(CORREO, "123456")


def test_reenviar_reemplaza_el_codigo_anterior(entorno):
    _, _, notificador, enviar, verificar = entorno
    enviar.ejecutar(CORREO)
    primero = notificador.enviados[CORREO]
    enviar.ejecutar(CORREO)
    segundo = notificador.enviados[CORREO]

    if primero != segundo:
        with pytest.raises(CodigoIncorrecto):
            verificar.ejecutar(CORREO, primero)
    assert verificar.ejecutar(CORREO, segundo).verificado
