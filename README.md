# python-web-stack

An opinionated Antigravity plugin for building production-ready Python web applications with zero bloat.

## What's Inside

- **Always-on Guardrails (`rules/AGENTS.md`)**: Enforces `uv` + `just`, `ruff` + `ty` + `djlint`, FastAPI vs. Django + Django Ninja routing, `django-unfold` / [`django-unfold-farsi`](https://github.com/erfuun/django-unfold-farsi), behavior-first `pytest` TDD, and Conventional Commits.
- **Architect Subagent (`agents/python-web-architect.md`)**: Scaffolds greenfield apps and audits existing repositories against the stack.
- **Skills (`skills/`)**:
  - `python-web-stack` — Framework selection, FastAPI (`src/app/`) & Django (`apps/`) blueprints, `django-unfold-farsi` wiring, and Django MVP UI (`django-cotton`, `labbui`, Tailwind + DaisyUI, Alpine.js, HTMX, `djlint`).
  - `python-web-tdd` — Strict Red-Green-Refactor `pytest` discipline focused on observable behavior (no `--cov-fail-under=90` coverage theater or ORM mocking).
  - `python-web-devops` — Ready-to-use templates for `pyproject.toml`, `justfile`, `.pre-commit-config.yaml`, multi-stage `uv` `Dockerfile`, `release-please` SemVer, Dependabot (`uv`, `github-actions`, `docker`), GitHub Actions CI/CD + CodeQL + Trivy + `pip-audit`, Sentry/GlitchTip + webhook + uptime alerting, and Material for MkDocs Diataxis docs.
- **Lifecycle Hooks (`hooks.json`)**:
  - `PostToolUse`: Fast `ruff` and `djlint` checks on edited `.py` and Django `.html` files.
  - `Stop`: Smart-scoped single-pass feature gate checking `ruff`, `ty`, `djlint`, `tests/`, and `docs/`.

## Installation

Install directly into your global Antigravity plugins directory:

```bash
git clone https://github.com/erfuun/python-web-stack.git ~/.gemini/config/plugins/python-web-stack
```
