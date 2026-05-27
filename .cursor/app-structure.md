# Structure applicative

## Apps (`apps/`)

| App | Responsabilité |
|-----|----------------|
| `landing` | Portfolio CV Jérémy DIDIER : contenu (`selectors`), API DRF, shell AngularJS |

## Frontend

- AngularJS 1.8 : `static/js/landing/`, `static/partials/landing-main.html`
- CSS Tailwind compilé : `static/css/landing.css` (design original COMPUTE)

## Configuration

- `config/settings/` : `base.py`, `dev.py`, `qua.py`, `prod.py`

## Docker

- `docker/angular/` : build & watch CSS (frontend AngularJS)
- `docker/django/` : image dev Django (uv)
- `Dockerfile` : image prod multi-stage (angular + gunicorn)
- `docker-compose.yml` : dev (`angular` + `web`)
