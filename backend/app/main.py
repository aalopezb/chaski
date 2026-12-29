"""Aplicación FastAPI de Chaski."""

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.identidad.api import router as identidad
from app.identidad.domain.errores import ErrorDeIdentidad
from app.pertenencias.api import router as pertenencias
from app.reportes.api import router as reportes
from app.reportes.api import tiempo_real
from app.reportes.domain.errores import ErrorDeReporte
from app.shared.api import health


def create_app() -> FastAPI:
    app = FastAPI(
        title="Chaski API",
        description="Seguridad universitaria colaborativa para la UCE",
        version="0.2.0",
    )
    # Solo hace falta para la versión web de la app: el navegador bloquea las peticiones
    # a otro puerto si el servidor no las permite. El celular no usa CORS.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=get_settings().cors_origenes.split(","),
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health.router)
    app.include_router(identidad.router)
    app.include_router(reportes.router)
    app.include_router(tiempo_real.router)
    app.include_router(pertenencias.router)

    @app.exception_handler(ErrorDeIdentidad)
    @app.exception_handler(ErrorDeReporte)
    async def error_de_dominio(_request: Request, error: ValueError):
        # Las reglas del dominio rotas se devuelven como 422 con un mensaje claro.
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, content={"detail": str(error)}
        )

    return app


app = create_app()
