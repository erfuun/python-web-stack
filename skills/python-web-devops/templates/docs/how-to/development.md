# Local Development & Testing

## Daily Commands

```bash
just check        # ruff + ty + pytest
just format       # auto-fix & format with ruff
just docs-serve   # live MkDocs preview
```

## Testing Workflow (Behavior-First TDD)

Write a failing `pytest` behavior test first, implement minimally, then run `just test`.
