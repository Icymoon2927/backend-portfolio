# Backend Portfolio

A Django REST API built while working through the freeCodeCamp Python certification. Each freeCodeCamp project becomes its own Django app with a real database, authentication and tests.

## Current app: User Settings

A per user settings manager. It started as the freeCodeCamp User Configuration Manager (a Python dictionary) and now stores data in PostgreSQL behind a REST API.

### Features

- Create, view, update and delete settings through an API
- Keys and values are stored in lowercase, and duplicate keys are rejected
- Token and session authentication on every endpoint
- Each user sees and changes only their own settings
- A read only history log of every create, update and delete
- Automated tests covering the endpoints, permissions and history

### Tech stack

Python, Django, Django REST Framework, PostgreSQL

### Project structure

```
config/          project settings and main URLs
user_settings/   settings app (models, serializers, views, tests)
  logic.py       the original freeCodeCamp code, kept as reference
```

## Setup (Windows)

1. Clone the repository and open the folder:

```
git clone https://github.com/Icymoon2927/backend-portfolio.git
cd backend-portfolio
```

2. Create and activate a virtual environment, then install the packages:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3. Create a PostgreSQL database named `backend_portfolio_db`.

4. Copy `.env.example` to `.env` and fill in your own values. Set `DB_PORT` to the port your PostgreSQL server uses (5432 by default):

```
copy .env.example .env
```

5. Create the tables, an admin user, and start the server:

```
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API endpoints

All endpoints except the token endpoint require authentication.

| Method | Address | What it does |
|---|---|---|
| POST | `/api/auth/token/` | Exchange username and password for a token |
| GET | `/api/settings/` | List your settings |
| POST | `/api/settings/` | Add a setting |
| GET | `/api/settings/<key>/` | View one setting |
| PUT | `/api/settings/<key>/` | Update a setting |
| DELETE | `/api/settings/<key>/` | Delete a setting |
| GET | `/api/history/` | List your change history |

### Example requests

Get a token:

```
curl -X POST http://127.0.0.1:8000/api/auth/token/ -d "username=YOUR_USER" -d "password=YOUR_PASSWORD"
```

Add a setting:

```
curl -X POST http://127.0.0.1:8000/api/settings/ -H "Authorization: Token YOUR_TOKEN" -H "Content-Type: application/json" -d "{\"key\": \"career\", \"value\": \"backend\"}"
```

## Running the tests

```
python manage.py test
```

Tests run on a temporary database, so your real data is never touched.

## Roadmap

- More apps built from the remaining freeCodeCamp Python projects
- Deployment with a live demo link