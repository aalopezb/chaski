from uuid import UUID, uuid4

REPORTE = {
    "categoria": "rojo",
    "latitud": -0.2001,
    "longitud": -78.5035,
    "descripcion": "Robo de celular en la parada",
}


def test_crear_un_reporte_devuelve_201(cliente, repositorio, estudiante):
    respuesta = cliente.post("/reportes", json=REPORTE)

    assert respuesta.status_code == 201
    cuerpo = respuesta.json()
    assert cuerpo["categoria"] == "rojo"
    assert cuerpo["categoria_nombre"] == "Incidentes / Inseguridad"
    guardado = repositorio.obtener(UUID(cuerpo["id"]))
    assert guardado.autor_id == estudiante.id


def test_sin_sesion_no_se_puede_reportar(anonimo, repositorio):
    respuesta = anonimo.post("/reportes", json=REPORTE)

    assert respuesta.status_code == 401
    assert repositorio.reportes == {}


def test_no_se_puede_reportar_a_nombre_de_otro(cliente, repositorio, estudiante):
    cliente.post("/reportes", json={**REPORTE, "autor_id": str(uuid4())})

    [guardado] = repositorio.reportes.values()
    assert guardado.autor_id == estudiante.id


def test_una_categoria_que_no_existe_devuelve_422(cliente):
    respuesta = cliente.post("/reportes", json={**REPORTE, "categoria": "morado"})

    assert respuesta.status_code == 422
    assert "Opciones: rojo, amarillo, verde, gris" in respuesta.json()["detail"]


def test_una_latitud_imposible_devuelve_422(cliente):
    assert cliente.post("/reportes", json={**REPORTE, "latitud": 95}).status_code == 422


def test_la_version_web_de_la_app_tiene_permiso_cors(anonimo):
    respuesta = anonimo.options(
        "/reportes",
        headers={"Origin": "http://localhost:8081", "Access-Control-Request-Method": "POST"},
    )

    assert respuesta.headers["access-control-allow-origin"] == "http://localhost:8081"
