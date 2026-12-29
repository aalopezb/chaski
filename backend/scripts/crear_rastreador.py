"""Asigna un rastreador de prueba a un estudiante registrado.

En el sprint 4 el estudiante lo vinculará desde la app. Uso (desde backend/):
    python -m scripts.crear_rastreador --correo aalopezb@uce.edu.ec --nombre "Mochila"
"""

import argparse

from app.identidad.domain.errores import ErrorDeIdentidad
from app.identidad.domain.value_objects import CorreoInstitucional
from app.identidad.infrastructure.repositorio_sqlalchemy import RepositorioDeEstudiantesSQLAlchemy
from app.pertenencias.domain.errores import ErrorDePertenencia
from app.pertenencias.domain.rastreador import Rastreador
from app.pertenencias.infrastructure.repositorio_sqlalchemy import (
    RepositorioDeRastreadoresSQLAlchemy,
)
from app.shared.infrastructure.database import SessionLocal


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--correo", required=True, help="correo de una cuenta ya registrada")
    parser.add_argument("--codigo", default="CHK-0001")
    parser.add_argument("--nombre", default="Mochila")
    args = parser.parse_args()

    with SessionLocal.begin() as sesion:
        rastreadores = RepositorioDeRastreadoresSQLAlchemy(sesion)
        try:
            estudiante = RepositorioDeEstudiantesSQLAlchemy(sesion).buscar_por_correo(
                CorreoInstitucional(args.correo)
            )
            if estudiante is None:
                raise SystemExit(f"No hay una cuenta con el correo {args.correo}")
            rastreador = Rastreador(args.codigo, estudiante.id, args.nombre)
        except (ErrorDeIdentidad, ErrorDePertenencia) as error:
            raise SystemExit(str(error)) from error
        if rastreadores.buscar_por_codigo(rastreador.codigo):
            raise SystemExit(f"El rastreador {rastreador.codigo} ya existe")
        rastreadores.guardar(rastreador)
    print(f"{rastreador.codigo} ahora rastrea '{rastreador.nombre_pertenencia}' de {args.correo}")


if __name__ == "__main__":
    main()
