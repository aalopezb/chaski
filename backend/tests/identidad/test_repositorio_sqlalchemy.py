import pytest

from app.identidad.domain.estudiante import Estudiante
from app.identidad.domain.value_objects import CorreoInstitucional
from app.identidad.infrastructure.repositorio_sqlalchemy import RepositorioDeEstudiantesSQLAlchemy

pytestmark = pytest.mark.db


def nuevo(correo="prueba.repo@uce.edu.ec") -> Estudiante:
    return Estudiante.registrar("Ana", "Pérez", correo, "$argon2id$c", "$argon2id$d")


def test_guardar_y_buscar_por_correo(db):
    repositorio = RepositorioDeEstudiantesSQLAlchemy(db)
    estudiante = nuevo()

    repositorio.guardar(estudiante)
    db.expire_all()
    encontrado = repositorio.buscar_por_correo(CorreoInstitucional("PRUEBA.REPO@uce.edu.ec"))

    assert encontrado == estudiante
    assert encontrado.nombre_completo == "Ana Pérez"
    assert encontrado.hash_codigo_dactilar == "$argon2id$d"


def test_existe_correo(db):
    repositorio = RepositorioDeEstudiantesSQLAlchemy(db)
    repositorio.guardar(nuevo())

    assert repositorio.existe_correo(CorreoInstitucional("prueba.repo@uce.edu.ec"))
    assert not repositorio.existe_correo(CorreoInstitucional("otra@uce.edu.ec"))


def test_guardar_dos_veces_actualiza(db):
    repositorio = RepositorioDeEstudiantesSQLAlchemy(db)
    estudiante = nuevo()
    repositorio.guardar(estudiante)

    estudiante.verificar()
    repositorio.guardar(estudiante)
    db.expire_all()

    assert repositorio.obtener(estudiante.id).verificado


def test_guardar_obtener_y_eliminar_codigo(db):
    from app.identidad.domain.codigo_verificacion import CodigoVerificacion
    from app.identidad.infrastructure.repositorio_sqlalchemy import RepositorioDeCodigosSQLAlchemy

    estudiante = nuevo("codigo.repo@uce.edu.ec")
    RepositorioDeEstudiantesSQLAlchemy(db).guardar(estudiante)
    codigos = RepositorioDeCodigosSQLAlchemy(db)

    codigos.guardar(CodigoVerificacion(estudiante_id=estudiante.id, hash_codigo="$argon2id$x"))
    db.expire_all()
    guardado = codigos.obtener(estudiante.id)
    codigos.eliminar(estudiante.id)

    assert guardado.hash_codigo == "$argon2id$x"
    assert not guardado.expirado()
    assert codigos.obtener(estudiante.id) is None
