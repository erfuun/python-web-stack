# Configuration & API Reference

## Environment Variables

| Variable | Purpose | Default |
| :--- | :--- | :--- |
| `ENVIRONMENT` | Runtime environment (`local`, `prod`) | `local` |
| `DATABASE_URL` | PostgreSQL / SQLite connection string | local default |
| `SENTRY_DSN` | Sentry or GlitchTip DSN | empty (disabled) |
| `HEALTHCHECK_PING_URL` | Uptime monitor heartbeat URL | empty (disabled) |

## OpenAPI Specification

- **FastAPI**: `/docs` and `/openapi.json`
- **Django Ninja**: `/api/docs` and `/api/openapi.json`

<!-- Add module autodoc directives via mkdocstrings:
::: app.core.config
-->
