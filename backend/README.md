# Chaski: backend (FastAPI)

## Instalar

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Levantar la base y aplicar migraciones

Desde la raíz del repositorio:

```bash
cp .env.example .env      # solo la primera vez
docker compose up -d db
cd backend
alembic upgrade head
```

## Ejecutar la API

```bash
uvicorn app.main:app --reload --host 0.0.0.0
```

`--host 0.0.0.0` permite que el celular se conecte por la red Wi-Fi. Si Windows pregunta por el
firewall, acepta el acceso en redes privadas.

- API: http://localhost:8000
- Documentación interactiva: http://localhost:8000/docs
- Salud: http://localhost:8000/health

## Pruebas y estilo

```bash
pytest
ruff check .
ruff format --check .
```

## Crear una migración nueva

```bash
alembic revision --autogenerate -m "descripcion corta"
```

Revisa siempre el archivo generado en `alembic/versions/` antes de hacer commit.

## Datos de prueba

Carga 30 reportes alrededor de la UCE para ver el mapa con datos:

```bash
python -m scripts.seed_reportes            # crea (o recrea) los 30 reportes
python -m scripts.seed_reportes --limpiar  # los borra
```

## Probar el registro completo

1. `uvicorn app.main:app --reload` y abrir http://localhost:8000/docs
2. `POST /auth/registro` con tus datos (correo `@uce.edu.ec`, código dactilar de 6 caracteres).
3. Mira la consola de uvicorn: aparece `[Chaski] Código de verificación para ...: 123456`.
4. `POST /auth/verificar` con el correo y ese código.
5. `POST /auth/login` devuelve el `access_token`.
6. En /docs pulsa **Authorize**, pega el token y prueba `GET /auth/yo`.

## Probar los reportes

Con la sesión autorizada en /docs, `POST /reportes` con `categoria` (`rojo`, `amarillo`, `verde` o
`gris`), `latitud` y `longitud`. Sin sesión devuelve 401.

## Moderación

Escribe en `.env` los correos que pueden retirar reportes falsos y reinicia uvicorn:

```
MODERADORES=aalopezb@uce.edu.ec
```

Con esa cuenta, `POST /reportes/{id}/falso` quita el reporte del mapa. Con otra devuelve 403.
