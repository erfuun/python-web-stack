# Deployment & Alerting

## Release Flow

1. Merge Conventional Commits (`feat:`, `fix:`) into `main`.
2. Merge the automated `release-please` PR to tag a SemVer release and update `CHANGELOG.md`.
3. `cd.yml` builds and scans the GHCR Docker image, deploys, and pings `HEALTHCHECK_PING_URL`.

## Required GitHub Secrets

- `ALERT_WEBHOOK_URL` — Telegram / Discord / Slack webhook for CI & deploy failures.
- `HEALTHCHECK_PING_URL` — Healthchecks.io / Uptime Kuma heartbeat URL.
- `DEPLOY_HOST` / `DEPLOY_USER` — Production host credentials.
