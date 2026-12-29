# Chaski

Plataforma móvil colaborativa de seguridad universitaria para la Universidad Central del Ecuador:
registro verificado, mapa colaborativo de incidentes, reporte por voz con IA y rastreo de pertenencias con IoT.

Proyecto final de Programación para Dispositivos Móviles, Carrera de Sistemas de Información (UCE).

## Equipo

| Integrante | Área principal |
|---|---|
| Abel López | Backend base, Identidad, Suscripciones |
| Jhonatan Caluguillin | App móvil React Native |
| Sebastian Benalcazar | Login y seguridad, IA de voz, pruebas |
| Xavier Andrade | Dominio de reportes y pertenencias, MQTT, ESP32 |

## Arquitectura

Diseño guiado por el dominio (DDD) con arquitectura hexagonal. Cada bounded context tiene cuatro capas:

```
backend/app/<contexto>/
├── domain/          # entidades, value objects y reglas (Python puro, sin frameworks)
├── application/     # casos de uso y puertos (interfaces)
├── infrastructure/  # adaptadores: SQLAlchemy, argon2, JWT, MQTT...
└── api/             # routers de FastAPI
```

Contextos: `identidad`, `reportes`, `pertenencias` (sprint 2) y `suscripciones` (sprint 4).

## Estructura del repositorio

```
chaski/
├── backend/          # API en FastAPI + SQLAlchemy + Alembic
├── mobile/           # App en React Native con Expo (TypeScript)
├── docs/             # Lenguaje ubicuo, bounded contexts, decisiones
├── infra/            # Configuración de Mosquitto
├── simulador/        # Rastreador simulado que publica por MQTT
└── docker-compose.yml  # PostgreSQL + PostGIS y Mosquitto
```

## Requisitos

- Python 3.12 o superior (backend)
- Node.js 22 LTS y la app Expo Go en el celular (app móvil)
- Docker Desktop
- Git y Visual Studio Code

## Cómo levantar el proyecto

```bash
# 1. Variables de entorno
cp .env.example .env

# 2. Base de datos y broker MQTT
docker compose up -d
```

Las instrucciones del backend y de la app están en `backend/README.md` y `mobile/README.md`.

## Flujo de trabajo

- Una rama por tarea: `feature/<área>-<qué>`, `fix/<qué>`, `docs/<qué>`, `chore/<qué>`.
- Nunca subir directo a `main`: siempre por pull request con una aprobación.
- Commits pequeños con prefijo: `feat:`, `fix:`, `test:`, `docs:`, `refactor:`, `chore:`.
