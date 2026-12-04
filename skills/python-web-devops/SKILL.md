---
name: python-web-devops
description: Use when setting up or updating CI/CD, Dockerfiles, pre-commit hooks, release-please versioning, Dependabot, security checks, runtime or CI alerting, or MkDocs documentation in a Python web project.
---

# Python Web DevOps, Versioning, Security & Docs

## Overview

Day-one production engineering for Python web projects: reproducible `uv` builds, fast local pre-commit, optimized GitHub Actions CI/CD, automated SemVer via `release-please`, multi-layer alerting, and visual Diataxis documentation with Material for MkDocs.

## Day-1 Bootstrap Checklist

Copy and adapt the starter files in `templates/` into every new project:

1. **Tooling & Tasks**: Merge `templates/pyproject.snippet.toml` into `pyproject.toml` and copy `templates/justfile`.
2. **Pre-commit**: Copy `templates/.pre-commit-config.yaml` and run `uv run pre-commit install --hook-type pre-commit --hook-type commit-msg`.
3. **Container**: Copy `templates/Dockerfile` (multi-stage `uv` build, non-root user, `/healthz`).
4. **Versioning & Releases**: Copy `templates/release-please-config.json`, `templates/.release-please-manifest.json`, and `templates/.github/workflows/release.yml` (set `package-name` to match `[project].name`).
5. **CI/CD & Security**: Copy `templates/.github/dependabot.yml` (`uv`, `github-actions`, `docker`) and `templates/.github/workflows/{ci,cd}.yml`.
6. **Documentation**: Copy `templates/mkdocs.yml`, `templates/.github/workflows/docs.yml`, and scaffold the Diataxis `docs/` tree (`tutorials/`, `how-to/`, `reference/`, `explanation/`).

## Feature-Level Contract

For every new feature or architectural change:
- Update the matching Diataxis docs page (`how-to/`, `reference/`, or `explanation/`) and add/update a **Mermaid** diagram when flows, models, or system boundaries change.
- Run `uv run mkdocs build --strict` before wrapping up docs changes.
- Commit with **Conventional Commits** (`feat:`, `fix:`, `docs:`, `chore:`, `ci:`) so `release-please` generates accurate SemVer bumps and `CHANGELOG.md` entries.

## Alerting Layers

1. **Runtime Errors & Traces**: Wire `sentry-sdk` (Sentry or self-hosted GlitchTip via `SENTRY_DSN`) + `/healthz` endpoint.
2. **CI/CD & Deploy Failures**: Keep the failure notification job in `ci.yml` / `cd.yml` wired to repository secret `ALERT_WEBHOOK_URL` (Telegram Bot API / Discord / Slack).
3. **Uptime & Cron Heartbeats**: Ping `HEALTHCHECK_PING_URL` (Healthchecks.io / Uptime Kuma) on deploy completion and scheduled jobs.

## Common Mistakes

- **Using `package-ecosystem: "pip"` with `uv.lock`**: Always use `package-ecosystem: "uv"` in `dependabot.yml`.
- **Running `mypy` or `bandit` separately**: Use `ty` for typechecking and Ruff `S` rules for Python SAST; keep `pip-audit` + Trivy + CodeQL in CI.
- **Unpinned `release-please` version in `uv.lock`**: Include the `extra-files` TOML jsonpath in `release-please-config.json` so `uv.lock` stays synced with `pyproject.toml`.
