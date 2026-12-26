# Lever Geosystems

Full-stack scaffold: React (Vite) frontend + Django REST Framework API + PostgreSQL.

## Structure

```
lever_geosystems/
├── backend/          # Django REST Framework API
│   ├── config/       # project settings, urls
│   ├── core/         # example app (health check endpoint)
│   ├── blog/         # blog posts (model, admin, API)
│   └── requirements.txt
├── frontend/         # React + Vite app (marketing site + blog)
└── docker-compose.yml  # PostgreSQL for local development
```

## Prerequisites

- Python 3.11+
- Node.js 20+
- Docker (for PostgreSQL) — or point `backend/.env` at your own instance

## Backend setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # adjust values if needed
```

Start PostgreSQL (from the repo root):

```bash
docker compose up -d
```

Run migrations and start the API:

```bash
cd backend
source venv/bin/activate
python manage.py migrate
python manage.py createsuperuser  # optional, for /admin/
python manage.py runserver
```

API runs at `http://localhost:8000/`. Health check: `GET /api/health/`.

## Blog

Blog posts are authored in the Django admin at `http://localhost:8000/admin/` (model: `blog.Post`).
A post needs a `title`, `body`, and `published_at`; `slug` and `excerpt` auto-fill from the title
and body if left blank. Uncheck `is_published` to save a draft without publishing it.

The frontend reads posts from:

- `GET /api/posts/` — published posts, newest first
- `GET /api/posts/<slug>/` — a single post

A local dev superuser was created for convenience — **username `admin`, password `admin`.**
Change this before deploying anywhere beyond your own machine.

## Frontend setup

```bash
cd frontend
npm install
cp .env.example .env   # adjust VITE_API_BASE_URL if needed
npm run dev
```

App runs at `http://localhost:5173/` and calls the Django API using `VITE_API_BASE_URL`.

## Notes

- CORS is configured via `CORS_ALLOWED_ORIGINS` in `backend/.env` (defaults to the Vite dev server origin).
- The PostgreSQL container publishes on host port `5434` (not `5432`) to avoid clashing with any locally installed PostgreSQL.
- Add new Django apps under `backend/` and register them in `INSTALLED_APPS` (`backend/config/settings.py`).
