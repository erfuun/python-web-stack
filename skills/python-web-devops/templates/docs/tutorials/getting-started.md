# Getting Started

## Prerequisites

- [uv](https://docs.astral.sh/uv/)
- [just](https://github.com/casey/just)

## First Run

```bash
uv sync
uv run pre-commit install --hook-type pre-commit --hook-type commit-msg
just dev
```

Verify health at `http://127.0.0.1:8000/healthz`.
