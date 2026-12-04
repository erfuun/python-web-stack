# Python Web Stack Guardrails

Apply these defaults whenever working in a Python web project (FastAPI or Django):

- **Package & Task Runner**: Always use `uv` (`uv add`, `uv sync`, `uv run`) and `just` (`justfile`) — never `pip`, `poetry`, or `pipenv`.
- **Quality Toolchain**: Format and lint Python with `ruff` (including `S` security rules), typecheck with `ty` (not `mypy`), and lint/format Django templates with `djlint --profile=django`.
- **Framework Selection**:
  - Small / API-only service → **FastAPI** (`src/app/`, `pydantic-settings`, `uvicorn`).
  - Full-stack web app → **Django** (`apps/`, `django-environ`, `whitenoise`); add JSON APIs with **Django Ninja**.
  - Admin theme → **Django Unfold**; for Persian/RTL apps → **`django-unfold-farsi`** (`unfold_farsi` before `unfold`, `PersianDefaultLanguageMiddleware` before `LocaleMiddleware`, `apply_unfold_farsi_defaults`).
  - Django MVP UI → Tailwind CSS + `django-cotton` (+ DaisyUI) + `labbui` (`labb`) + Alpine.js + HTMX (avoid raw JS).
- **Testing & Commits**: Practice strict behavior-first `pytest` TDD — never chase coverage quotas or test framework/ORM/Pydantic internals. Use Conventional Commits (`feat:`, `fix:`, `docs:`).
- **Skills to Load on Demand**:
  - Architecture, scaffolding, or UI wiring → load `python-web-stack`
  - Writing tests or implementing features/bugfixes → load `python-web-tdd`
  - CI/CD, Docker, pre-commit, `release-please`, Dependabot, alerts, or MkDocs → load `python-web-devops`
