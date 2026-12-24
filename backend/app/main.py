"""Aplicación FastAPI de Chaski."""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.identidad.api import router as identidad
from app.identidad.domain.errores import ErrorDeIdentidad
from app.shared.api import health


def create_app() -> FastAPI:
    app = FastAPI(
        title="Chaski API",
        description="Seguridad universitaria colaborativa para la UCE",
        version="0.1.0",
    )
    app.include_router(health.router)
    app.include_router(identidad.router)

    @app.exception_handler(ErrorDeIdentidad)
    async def error_de_dominio(_request: Request, error: ErrorDeIdentidad):
        # Las reglas del dominio rotas se devuelven como 422 con un mensaje claro.
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, content={"detail": str(error)}
        )

    return app


app = create_app()
