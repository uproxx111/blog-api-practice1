# Blog API

A blog REST API built with Django. Homework 1: project structure and models.

## Project structure

```
manage.py
requirements/   base.txt, dev.txt, prod.txt
logs/           log files (ignored by git)
apps/
  auths/        custom user (login by email)
  blog/         categories, tags, posts, comments
settings/
  .env          secrets (never committed, see .env.example)
  conf.py       reads .env with python-decouple
  base.py       shared settings
  urls.py  wsgi.py  asgi.py
  env/local.py  DEBUG=True, SQLite
  env/prod.py   DEBUG=False, PostgreSQL
```

Load order: `manage.py` -> `settings/env/local.py` -> `settings/base.py` -> `settings/conf.py` -> `settings/.env`.
`BLOG_ENV_ID` in `settings/.env` chooses `local` or `prod`.

## Run

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements/dev.txt
copy settings\.env.example settings\.env     (then set BLOG_SECRET_KEY)
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Lint: `ruff check .`

## ERD

![ERD](docs/erd.svg)

```mermaid
erDiagram
    USER ||--o{ POST : writes
    USER ||--o{ COMMENT : writes
    CATEGORY |o--o{ POST : groups
    POST }o--o{ TAG : has
    POST ||--o{ COMMENT : has
```

## Models

- **auths.User**: `email` (unique, login), `first_name`, `last_name` (max 50, required), `is_active`, `is_staff`.
- **blog.Category**: `name` (unique), `slug` (unique).
- **blog.Tag**: `name` (unique), `slug` (unique).
- **blog.Post**: `author`, `title`, `slug`, `body`, `category` (SET_NULL), `tags` (M2M), `status` (draft/published), `created_at`, `updated_at`.
- **blog.Comment**: `post`, `author`, `body`, `created_at`.
