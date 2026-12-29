"""Configuración del backend leída de variables de entorno o del archivo .env."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

RAIZ_REPO = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(RAIZ_REPO / ".env", ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: str = "postgresql+psycopg://chaski:chaski@localhost:5432/chaski"
    jwt_secret: str = "solo-para-desarrollo-cambiar-en-produccion"
    jwt_minutos_expiracion: int = 60
    mqtt_host: str = "localhost"
    mqtt_port: int = 1883
    # Orígenes web permitidos, separados por comas (Expo web usa el puerto 8081)
    cors_origenes: str = "http://localhost:8081"
    # Correos que pueden retirar reportes falsos, separados por comas
    moderadores: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
