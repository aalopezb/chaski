"""Esquemas de entrada y salida de la API de Identidad (Pydantic)."""

from uuid import UUID

from pydantic import BaseModel, Field


class RegistroEntrada(BaseModel):
    nombre: str = Field(examples=["Abel"])
    apellido: str = Field(examples=["López"])
    correo: str = Field(examples=["aalopezb@uce.edu.ec"])
    codigo_dactilar: str = Field(
        description="Los 6 primeros caracteres del código dactilar de la cédula",
        examples=["V4343V"],
    )
    contrasena: str = Field(examples=["Chaski2026"])


class EstudianteSalida(BaseModel):
    id: UUID
    nombre_completo: str
    correo: str
    verificado: bool


class LoginEntrada(BaseModel):
    correo: str = Field(examples=["aalopezb@uce.edu.ec"])
    contrasena: str = Field(examples=["Chaski2026"])


class TokenSalida(BaseModel):
    access_token: str
    token_type: str = "bearer"
    estudiante: EstudianteSalida


class VerificarEntrada(BaseModel):
    correo: str = Field(examples=["aalopezb@uce.edu.ec"])
    codigo: str = Field(min_length=6, max_length=6, pattern=r"^\d{6}$", examples=["048213"])


class ReenviarEntrada(BaseModel):
    correo: str = Field(examples=["aalopezb@uce.edu.ec"])


class Mensaje(BaseModel):
    mensaje: str
