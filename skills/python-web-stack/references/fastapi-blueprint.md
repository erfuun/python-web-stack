# FastAPI Service Blueprint (`src/app/`)

Use FastAPI when the project is a small web service, microservice, or pure JSON API without Django admin/ORM requirements.

## Directory Layout

```text
├── pyproject.toml
├── uv.lock
├── justfile
├── Dockerfile
├── mkdocs.yml
├── docs/
├── src/
│   └── app/
│       ├── __init__.py
│       ├── main.py              # FastAPI app factory, lifespan, Sentry init, routers
│       ├── core/
│       │   ├── config.py        # pydantic-settings BaseSettings
│       │   └── observability.py # Sentry/GlitchTip + uptime heartbeat helper
│       ├── api/
│       │   ├── health.py        # /healthz + dependency readiness
│       │   └── v1/
│       │       └── router.py
│       └── <domain>/            # schemas.py, service.py, models.py, router.py
└── tests/
    ├── conftest.py
    └── test_health.py
```

## Core Dependencies

```bash
uv add fastapi uvicorn[standard] pydantic-settings sentry-sdk httpx
uv add --group dev pytest pytest-asyncio ruff ty
```

If persistence is required, prefer `sqlalchemy[asyncio]` + `asyncpg` / `psycopg[binary]` + `alembic` (with SQLite `aiosqlite` optional for rapid local MVP).

## `core/config.py` & `/healthz` Pattern

```python
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "service"
    environment: str = "local"
    sentry_dsn: str = ""
    healthcheck_ping_url: str = ""
    database_url: str = "sqlite+aiosqlite:///./dev.db"


settings = Settings()
```

Expose `GET /healthz` returning `{"status": "ok", "version": __version__}` with `200 OK` for container `HEALTHCHECK`, load balancers, and external uptime monitors.
