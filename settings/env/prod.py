"""Production settings: DEBUG off, PostgreSQL."""

from settings.base import *  # noqa: F403
from settings.conf import ALLOWED_HOSTS_RAW, DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER

DEBUG = False
ALLOWED_HOSTS = [host for host in ALLOWED_HOSTS_RAW.split(",") if host]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": DB_NAME,
        "USER": DB_USER,
        "PASSWORD": DB_PASSWORD,
        "HOST": DB_HOST,
        "PORT": DB_PORT,
    }
}
