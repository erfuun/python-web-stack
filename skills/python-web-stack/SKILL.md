---
name: python-web-stack
description: Use when starting, structuring, or adding features to a Python web application, choosing between FastAPI and Django, configuring Django Ninja or Unfold / django-unfold-farsi, or building Django MVP interfaces with Cotton, labb, DaisyUI, Alpine.js, HTMX, or djlint.
---

# Python Web Stack

## Overview

Opinionated, zero-bloat blueprint for Python web development built on `uv`, `ruff`, `ty`, and `just`. Choose the simplest framework that fits the product, enforce clean modular boundaries, and follow existing repo conventions when modifying an established codebase.

## Framework Decision Tree

```text
What are you building?
├─ Small service or API-only backend (no Django admin/ORM needed)
│  └─ FastAPI (`src/app/`) → read references/fastapi-blueprint.md
└─ Full-stack web app (admin, auth, ORM, SSR, or multi-app domain)
   └─ Django (`apps/`) → read references/django-ninja-blueprint.md
      ├─ Needs JSON API? → Django Ninja (`api.py` routers)
      ├─ Admin theme → `django-unfold`
      │  └─ Persian / RTL users? → `django-unfold-farsi` → read references/django-unfold-farsi.md
      └─ MVP UI → Tailwind + `django-cotton` + `labbui` (+ DaisyUI) + Alpine.js + HTMX + `djlint`
         → read references/django-frontend-mvp.md
```

## Quick Reference

| Concern | Standard Choice | Command / Package |
| :--- | :--- | :--- |
| Package & venv | `uv` (never `pip`) | `uv init`, `uv add`, `uv sync`, `uv run` |
| Lint & format | `ruff` (with `S` security rules) | `uv run ruff check .` / `uv run ruff format .` |
| Type checking | `ty` (Astral, never `mypy`) | `uv run ty check` |
| Template lint/format | `djlint` (`--profile=django`) | `uv run djlint templates/ --lint` |
| Task runner | `just` (`justfile`) | `just check`, `just test`, `just dev` |
| DB (prod / local) | PostgreSQL (`psycopg[binary]`) | SQLite allowed for quick local MVP |
| Config | Typed env settings | `pydantic-settings` (FastAPI) / `django-environ` (Django) |
| Static & ASGI | `whitenoise` + `uvicorn` | ASGI-ready from day one |

## Greenfield Workflow

1. Initialize with `uv init` and `pyproject.toml` (pin Python `>=3.12`), adding dev tools (`ruff`, `ty`, `pytest`, plus `djlint` for Django) in `[dependency-groups] dev`.
2. Scaffold the layout from the matching blueprint (`references/fastapi-blueprint.md` or `references/django-ninja-blueprint.md`).
3. Wire `/healthz`, Sentry/GlitchTip error tracking, and optional uptime ping hooks immediately.
4. **REQUIRED SUB-SKILL:** Load `python-web-devops` to wire `.pre-commit-config.yaml`, `justfile`, `Dockerfile`, GitHub Actions CI/CD, `release-please`, Dependabot, alerts, and MkDocs.
5. **REQUIRED SUB-SKILL:** Load `python-web-tdd` before implementing any feature or endpoint.

## Common Mistakes

- **Using `pip` or `mypy`**: Always use `uv` and `ty`.
- **Wrong `unfold_farsi` order**: `unfold_farsi` MUST precede `unfold` in `INSTALLED_APPS`, and `PersianDefaultLanguageMiddleware` MUST precede `LocaleMiddleware`.
- **Raw JS or DRF bloat**: Use Alpine.js + HTMX + `django-cotton`/`labbui` for Django MVP UI, and Django Ninja instead of DRF.
- **Skipping template checks**: Run `uv run djlint --lint` and `--check` on every HTML template change.
