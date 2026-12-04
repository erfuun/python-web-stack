# Django MVP Frontend Reference (Tailwind + Cotton + Labb + Alpine + HTMX)

For server-rendered Django MVP interfaces, avoid SPA frameworks and avoid raw DOM manipulation JS. Compose pages from reusable server components with `django-cotton`, `labbui` (`labb`), Tailwind CSS (+ DaisyUI), Alpine.js, and HTMX.

## Stack Installation & Setup

```bash
uv add django-cotton django-htmx labbui
uv run labb init --defaults
uv run labb setup
```

Add to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # ...
    "django_cotton",
    "django_htmx",
    "labb",
]
```

Add `"django_htmx.middleware.HtmxMiddleware"` to `MIDDLEWARE`.

## Component & Reactivity Rules

1. **Speed up with `labb` (`labbui`)**: Prefer built-in `<c-lb.*>` components (buttons, forms, modals, tables, badges) before building custom components from scratch.
2. **Custom components with `django-cotton`**: Place project components in `templates/cotton/<component>.html` and invoke them as `<c-component prop="value" />`.
3. **Server interactions with HTMX**:
   - Use `hx-get`, `hx-post`, `hx-target`, and `hx-swap` for server transitions.
   - In Django views, check `request.htmx` (`django-htmx`) to return a partial template instead of the full page layout.
4. **Client UI state with Alpine.js**:
   - Use `x-data`, `x-show`, `x-on`, and `labb` `.x` reactive variants for dropdowns, tabs, modals, and optimistic toggles.
   - Never write custom `document.querySelector` / `addEventListener` scripts when Alpine directives or HTMX attributes solve the problem.
5. **RTL support (when Persian/Arabic)**: Set `dir="rtl"` and `lang="fa"` on `<html>`, and use Tailwind logical utilities (`ps-*`, `pe-*`, `ms-*`, `me-*`, `text-start`, `text-end`).

## Django Template Linting (`djlint`)

Configure `[tool.djlint]` in `pyproject.toml`:

```toml
[tool.djlint]
profile = "django"
ignore = "H006,H030,H031"
indent = 2
max_line_length = 120
```

Run checks on all template edits:

```bash
uv run djlint templates/ --lint
uv run djlint templates/ --check
```
