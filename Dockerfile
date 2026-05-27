# Production: AngularJS assets (CSS) + Django (uv).
FROM node:22-alpine AS angular

WORKDIR /frontend

COPY package.json package-lock.json ./
RUN npm ci

COPY tailwind.config.js ./
COPY static/css/input.css ./static/css/input.css
COPY static/partials ./static/partials
COPY static/js ./static/js
COPY static/images ./static/images
COPY static/videos ./static/videos
COPY templates ./templates

RUN npm run build:css

FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS django

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=config.settings.prod

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY manage.py config/ apps/ templates/ ./
COPY --from=angular /frontend/static ./static

RUN uv run python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["uv", "run", "gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2"]
