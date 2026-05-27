# Jérémy DIDIER — Portfolio CV (Django + AngularJS)

Site de présentation de CV au design **COMPUTE** (landing sombre, animations, Tailwind). Stack : **Django 5** (API + templates) et **AngularJS 1.8** (interface dynamique).

## Démarrage

```bash
uv sync
npm install && npm run build:css
uv run python manage.py migrate
uv run python manage.py runserver
```

→ http://127.0.0.1:8000/  
→ API : http://127.0.0.1:8000/api/v1/landing/

## Structure

```text
apps/landing/selectors.py   # Contenu CV (source de vérité)
static/js/landing/          # AngularJS
static/partials/            # Sections HTML
static/css/landing.css      # Styles compilés (identique au design d'origine)
static/images/              # Visuels (process, infra, intégrations, sécurité, etc.)
static/videos/bg-hero.mp4   # Vidéo hero
```

Les chemins d’images dans `selectors.py` pointent vers `/static/images/...` et `/static/videos/...` (fichiers versionnés). Pour régénérer les médias depuis le blob d’origine :

```powershell
pwsh ./scripts/fetch-landing-media.ps1
```

## Modifier le contenu

Éditer `apps/landing/selectors.py`, puis recharger la page. Pour le style : `static/css/input.css` puis `npm run build:css`.

## Docker (AngularJS frontend + Django)

Le service **`angular`** compile et surveille le CSS Tailwind (`static/css/landing.css`).  
Le service **`web`** sert Django + les assets AngularJS (`static/js`, `static/partials`).

```bash
# Développement
docker compose up --build

# Production (image multi-stage, CSS inclus)
docker compose -f docker-compose.prod.yml up --build
```

- Frontend AngularJS : http://127.0.0.1:8000/ (via Django)
- Rebuild CSS seul : `docker compose run --rm angular build`

Variables prod (`docker-compose.prod.yml`) : `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`.

## Tests

```bash
uv run pytest
```
