---
name: python-web-tdd
description: Use when writing tests, implementing features, or fixing bugs in Python FastAPI or Django applications with pytest.
---

# Behavior-First Pytest TDD

## Overview

**Write a failing behavior test first, make it pass minimally, then refactor.** Measure test quality by caught regressions and verified contracts — never by coverage percentage. **Violating the letter of these rules is violating their spirit.**

## The TDD Loop

1. **RED**: Write one focused `pytest` test describing observable behavior (HTTP status + JSON/HTML contract, DB state change, permission rejection, or business rule). Run `uv run pytest <path>` and confirm it fails for the expected reason.
2. **GREEN**: Write the smallest implementation that makes that test pass. No speculative abstractions.
3. **REFACTOR**: Clean up duplication while keeping tests green, then run `uv run pytest`, `uv run ruff check .`, and `uv run ty check`.

**Wrote production code before a failing test?** Delete the production code and start from RED. Do not keep it "as reference."

## What to Test vs. What to Ban

| Test This (High Signal) | Never Test This (LLM Bloat) |
| :--- | :--- |
| Public HTTP/Ninja/FastAPI contracts (status, body, headers, HX-Trigger) | Pydantic built-in type/required-field validation alone |
| Business invariants, calculations, state transitions, rollbacks | Django model field definitions (`max_length`, `blank`, `__str__` trivialities) |
| Auth, ownership, and permission boundaries (`401` / `403`) | Unfold admin class registration or `ModelAdmin.list_display` tuples |
| Real DB queries, unique constraints, and `select_for_update` / idempotency | Trivial property getters/setters or 1-line wrapper pass-throughs |
| Regressions for reported bugs (1 failing test before fix) | Arbitrary `--cov-fail-under=90` coverage targets or dummy tests |

## Mocking Discipline

- **Mock ONLY external network/side-effect boundaries** (payment gateways, email/SMS providers, Telegram webhooks, third-party APIs).
- **NEVER mock the ORM, SQLAlchemy session, Pydantic, or internal service methods** — run against the real test database (`pytest-django` `@pytest.mark.django_db` + `model-bakery`, or FastAPI `httpx.AsyncClient` / `TestClient` with test DB dependency override).
- Prefer one parameterized test over five copy-pasted functions when testing distinct domain edge cases.

## Stack Patterns

```python
# Django + Ninja (pytest-django + model-bakery)
@pytest.mark.django_db
def test_checkout_insufficient_stock_rejects_without_charging(client, user, baker, monkeypatch):
    item = baker.make("catalog.Item", stock=1, price=500)
    charged = False
    monkeypatch.setattr("apps.orders.gateway.charge", lambda *a, **kw: (_ for _ in ()).throw(AssertionError("must not charge")))

    client.force_login(user)
    resp = client.post("/api/orders/checkout", data={"item_id": item.id, "qty": 2}, content_type="application/json")

    assert resp.status_code == 409
    assert not charged
```

## Rationalization Table

| Excuse | Reality |
| :--- | :--- |
| "User/CI asked for >90% coverage" | Push back and keep `--cov-fail-under` out of config. 90% coverage theater tests getters and hides missing domain assertions. |
| "Let's test `CheckoutIn(qty=-1)` to cover schema" | Only test custom validators or business constraints; Pydantic's `gt=0` is Pydantic's job, not yours. |
| "Mocking the repository makes unit tests faster" | Mocked ORMs pass when SQL/migrations/relations are broken in prod. Use transactional DB fixtures. |
| "This endpoint is simple, I'll write tests after" | Tests-after prove "what code happens to do," not "what the feature must guarantee." Write RED first. |

## Red Flags — STOP and Cut Bloat

- `--cov-fail-under` in `pyproject.toml` or CI
- `MagicMock()` replacing Django `QuerySet` or SQLAlchemy `AsyncSession`
- `test_<model>_fields` or `test_<admin>_registered`
- More test lines verifying mocks than verifying real state/responses
