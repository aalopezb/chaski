import pytest

from app.identidad.application.errores import CredencialesInvalidas, EstudianteNoVerificado
from app.identidad.application.iniciar_sesion import IniciarSesion
from app.identidad.domain.estudiante import Estudiante
from tests.identidad.fakes import HasherFalso, RepositorioEnMemoria, TokensFalsos


class HasherQuePideRehash(HasherFalso):
    def necesita_rehash(self, hash_guardado: str) -> bool:
        return not hash_guardado.startswith("hash2:")

    def hashear(self, secreto: str) -> str:
        return f"hash2:{secreto}"

    def verificar(self, secreto: str, hash_guardado: str) -> bool:
        return hash_guardado.split(":", 1)[1] == secreto


@pytest.fixture
def repositorio():
    repo = RepositorioEnMemoria()
    estudiante = Estudiante.registrar(
        "Abel", "López", "aalopezb@uce.edu.ec", "hash:Chaski2026", "hash:x"
    )
    estudiante.verificar()
    repo.guardar(estudiante)
    return repo


def test_credenciales_correctas_devuelven_token(repositorio):
    sesion = IniciarSesion(repositorio, HasherFalso(), TokensFalsos()).ejecutar(
        "AALOPEZB@uce.edu.ec", "Chaski2026"
    )

    assert sesion.token == f"token:{sesion.estudiante.id}"
    assert sesion.estudiante.correo.valor == "aalopezb@uce.edu.ec"


@pytest.mark.parametrize(
    ("correo", "contrasena"),
    [
        ("aalopezb@uce.edu.ec", "incorrecta1"),
        ("noexiste@uce.edu.ec", "Chaski2026"),
        ("aalopezb@gmail.com", "Chaski2026"),
    ],
)
def test_credenciales_incorrectas_dan_el_mismo_error(repositorio, correo, contrasena):
    caso = IniciarSesion(repositorio, HasherFalso(), TokensFalsos())

    with pytest.raises(CredencialesInvalidas, match="Correo o contraseña incorrectos"):
        caso.ejecutar(correo, contrasena)


def test_actualiza_el_hash_si_los_parametros_cambiaron(repositorio):
    IniciarSesion(repositorio, HasherQuePideRehash(), TokensFalsos()).ejecutar(
        "aalopezb@uce.edu.ec", "Chaski2026"
    )

    estudiante = next(iter(repositorio.estudiantes.values()))
    assert estudiante.hash_contrasena == "hash2:Chaski2026"


def test_un_estudiante_sin_verificar_no_puede_entrar():
    repositorio = RepositorioEnMemoria()
    repositorio.guardar(
        Estudiante.registrar("Ana", "Pérez", "ana@uce.edu.ec", "hash:Chaski2026", "hash:x")
    )

    with pytest.raises(EstudianteNoVerificado):
        IniciarSesion(repositorio, HasherFalso(), TokensFalsos()).ejecutar(
            "ana@uce.edu.ec", "Chaski2026"
        )
