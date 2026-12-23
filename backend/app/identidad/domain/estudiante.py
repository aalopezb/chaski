"""Entidad Estudiante: miembro de la comunidad UCE con cuenta en Chaski."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import UUID, uuid4

from app.identidad.domain.value_objects import CorreoInstitucional, NombrePersona


@dataclass(eq=False, slots=True)
class Estudiante:
    nombre: NombrePersona
    apellido: NombrePersona
    correo: CorreoInstitucional
    hash_contrasena: str
    hash_codigo_dactilar: str
    id: UUID = field(default_factory=uuid4)
    verificado: bool = False
    creado_en: datetime = field(default_factory=lambda: datetime.now(UTC))

    @classmethod
    def registrar(
        cls,
        nombre: str,
        apellido: str,
        correo: str,
        hash_contrasena: str,
        hash_codigo_dactilar: str,
    ) -> "Estudiante":
        """Crea un estudiante nuevo, todavía sin verificar su correo."""
        return cls(
            nombre=NombrePersona(nombre),
            apellido=NombrePersona(apellido),
            correo=CorreoInstitucional(correo),
            hash_contrasena=hash_contrasena,
            hash_codigo_dactilar=hash_codigo_dactilar,
        )

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellido}"

    def verificar(self) -> None:
        """Marca el correo como confirmado. Solo un estudiante verificado puede reportar."""
        self.verificado = True

    def cambiar_hash_contrasena(self, nuevo_hash: str) -> None:
        self.hash_contrasena = nuevo_hash

    def __eq__(self, otro: object) -> bool:
        return isinstance(otro, Estudiante) and otro.id == self.id

    def __hash__(self) -> int:
        return hash(self.id)
