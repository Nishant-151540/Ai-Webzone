# Toolworld Backend

Django REST backend for the Toolworld.ai Tools MVP.

## Setup

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements/development.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_tools
python manage.py runserver
```

## MVP APIs

- `GET /api/tools/`
- `GET /api/tools/{slug}/`
- `GET /api/categories/`
- `GET /api/tags/`

Tools support `search`, `category`, `pricing_type`, `tag`, `is_featured`, and `ordering` query params.
