# Django + Django Ninja Blueprint (`apps/`)

Use Django for full-stack web apps (auth, permissions, admin, ORM, SSR) and **Django Ninja** whenever the Django app exposes a JSON API.

## Directory Layout

```text
├── pyproject.toml
├── uv.lock
├── justfile
├── manage.py
├── Dockerfile
├── mkdocs.yml
├── docs/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── urls.py                  # admin/, i18n/, api/ (NinjaAPI), healthz, app urls
│   └── settings/
│       ├── base.py              # django-environ, apps, unfold/unfold_farsi, whitenoise, sentry
│       ├── local.py             # SQLite or local Postgres, DEBUG=True
│       └── prod.py              # Postgres, secure cookies, ManifestStaticFilesStorage
├── apps/
│   ├── common/                  # /healthz view, base TimeStampedModel, alerting helpers
│   └── <domain>/                # models.py, admin.py, services.py, views.py, api.py, schemas.py
├── templates/
│   ├── base.html
│   └── cotton/
└── tests/
    ├── conftest.py
    └── <domain>/
```

## Core Dependencies

```bash
uv add django django-ninja django-unfold django-environ whitenoise uvicorn[standard] psycopg[binary] sentry-sdk
# For Persian/RTL admin, replace django-unfold with:
uv add django-unfold-farsi
# Dev group:
uv add --group dev pytest pytest-django model-bakery ruff ty djlint
```

## Django Ninja Router Wiring

Keep HTTP schema translation thin in `api.py` and business rules in `services.py`:

```python
# config/urls.py
from ninja import NinjaAPI
from apps.orders.api import router as orders_router

api = NinjaAPI(title="App API", version="1.0.0")
api.add_router("/orders", orders_router)
```

- Protect endpoints with Ninja auth (`HttpBearer` / `django_auth`).
- Expose `/healthz` in `apps/common/views.py` checking DB connectivity (`SELECT 1`) and returning `200`/`503`.
- Initialize `sentry_sdk` (`DjangoIntegration`) when `SENTRY_DSN` is configured.
