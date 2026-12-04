# Architecture Overview

## System Context

```mermaid
flowchart LR
    Client["Browser / API Client"] -->|HTTPS| App["Web Service (uvicorn)"]
    App -->|SQL| DB["PostgreSQL"]
    App -->|Errors & Traces| Sentry["Sentry / GlitchTip"]
    CD["GitHub Actions CD"] -->|Push Image| GHCR["GHCR"]
    CD -->|Ping| Uptime["Uptime Monitor"]
    CD -->|Failure Alert| Webhook["Telegram / Discord / Slack"]
```

## Key Design Choices

- **Dependency & Type Safety**: `uv` lockfile + `ruff` + `ty` enforced locally and in CI.
- **Documentation**: Kept alongside features using Diataxis + Mermaid diagrams.
