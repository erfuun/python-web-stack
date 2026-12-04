# Django Unfold & `django-unfold-farsi` Reference

Use `django-unfold` for all Django admin interfaces. Whenever the project targets Persian (Farsi) or RTL users, always use [`django-unfold-farsi`](https://github.com/erfuun/django-unfold-farsi) instead of manually patching Unfold templates or CSS.

## Installation (`uv`)

```bash
uv add django-unfold-farsi
```

`django-unfold-farsi` automatically pulls `django`, `django-unfold`, and `jdatetime`.

## Required `settings.py` Wiring

Order is enforced by Django system checks (`unfold_farsi.W001`–`W003`):

```python
from django.templatetags.static import static
from unfold_farsi.settings import apply_unfold_farsi_defaults

INSTALLED_APPS = [
    "unfold_farsi",          # MUST be before unfold
    "unfold",
    "unfold.contrib.filters",
    "unfold.contrib.forms",
    "unfold.contrib.inlines",
    "django.contrib.admin",
    # ...
]

MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "unfold_farsi.middleware.PersianDefaultLanguageMiddleware",  # MUST precede LocaleMiddleware
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    # ...
]

LANGUAGE_CODE = "fa"
LANGUAGES = [("fa", "فارسی"), ("en", "English")]
TIME_ZONE = "Asia/Tehran"
USE_I18N = True
USE_TZ = True

UNFOLD = apply_unfold_farsi_defaults(
    {
        "SITE_TITLE": "پنل مدیریت",
        "SITE_HEADER": "مدیریت",
        # Add project-specific SIDEBAR, SITE_ICON, COLORS overrides here
    },
    static=static,
)
```

## Required `urls.py` & Static Verification

```python
from django.urls import include, path

urlpatterns = [
    path("i18n/", include("django.conf.urls.i18n")),
    # ...
]
```

Always verify wiring after setup:

```bash
uv run python manage.py check
uv run python manage.py collectstatic --noinput
```

## Jalali Dates, Admin & Templates

- **Admin classes**: Inherit `unfold_farsi.admin.ModelAdmin`, `StackedInline`, `TabularInline`, or `JalaliModelAdminMixin` for Solar Hijri (Jalali) changelist formatting with Persian digits and popup date/time pickers.
- **List filters**: Use `JalaliDateListFilter` for Solar Hijri period filtering.
- **Template tags**: Use `{% jdate %}`, `{% jdatetime %}`, `{% jtime %}`, and `{% jrelative %}` in custom templates.
- **Bilingual switch**: Styling keys off `html[dir="rtl"]`; switching to English automatically renders stock LTR Unfold.
