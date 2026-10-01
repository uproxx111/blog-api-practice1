"""Reads settings/.env and exports config variables."""

from decouple import config

SECRET_KEY = config("BLOG_SECRET_KEY", cast=str)
ENV_ID = config("BLOG_ENV_ID", cast=str, default="local")

DB_NAME = config("BLOG_DB_NAME", cast=str, default="blog")
DB_USER = config("BLOG_DB_USER", cast=str, default="blog")
DB_PASSWORD = config("BLOG_DB_PASSWORD", cast=str, default="")
DB_HOST = config("BLOG_DB_HOST", cast=str, default="localhost")
DB_PORT = config("BLOG_DB_PORT", cast=str, default="5432")
ALLOWED_HOSTS_RAW = config("BLOG_ALLOWED_HOSTS", cast=str, default="")
