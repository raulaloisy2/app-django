"""Settings for local checks and GitHub Actions."""

# Reuse the application settings with an isolated database for checks.
from .settings import *

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    },
}
