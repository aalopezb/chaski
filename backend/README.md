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
uvicorn app.main:app --reload
```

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
