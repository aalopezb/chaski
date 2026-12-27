# Cómo contribuir a Chaski

## Antes de abrir un pull request

```bash
# desde la raíz del repositorio
ruff check . --fix      # corrige el orden de imports y errores simples
ruff format .           # da formato al código
cd backend && pytest    # pruebas del backend
cd ../mobile && npm run typecheck && npm test  # tipos y pruebas de la app
```

GitHub Actions corre lo mismo en cada pull request (archivo `.github/workflows/ci.yml`).
Si el check sale en rojo, abre el detalle en la pestaña **Checks** del PR, corrige y vuelve a subir.

## Reglas

- Una rama por tarea, creada desde `main` actualizado.
- Commits pequeños con prefijo `feat:`, `fix:`, `test:`, `docs:`, `refactor:` o `chore:`.
- El PR necesita una aprobación y el CI en verde para unirse.
- Nunca subir `.env` ni claves.
