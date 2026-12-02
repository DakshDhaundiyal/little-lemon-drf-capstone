# Little Lemon Restaurant API

A Django REST Framework capstone project for the Little Lemon restaurant. The application serves a static HTML landing page and exposes menu and table-booking APIs backed by Django models. MySQL is the recommended database; SQLite is available for a quick local smoke test.

## Features

- Django serves HTML at `/` and `/restaurant/`.
- Menu API supports list, retrieve, create, update, and delete.
- Table-booking API supports list, retrieve, create, update, and delete.
- User registration, token authentication, and browsable API session login.
- Bookings are private to the user who created them; staff can manage all bookings.
- Unit/API tests, Insomnia collection, MySQL configuration, Docker Compose, and GitHub Actions CI.

## Requirements

- Python 3.11+
- MySQL 8.0 (recommended) or SQLite for a quick test
- Git

## Installation

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

## MySQL configuration

Start the included MySQL container:

```bash
docker compose up -d db
```

The example container creates database `littlelemon` and user `littlelemon`. Open `.env` and set the connection values for your environment:

```dotenv
DB_ENGINE=django.db.backends.mysql
DB_NAME=littlelemon
DB_USER=littlelemon
DB_PASSWORD=littlelemon_dev_password
DB_HOST=127.0.0.1
DB_PORT=3306
```

The committed `.env.example` contains local development placeholders only. Do not commit real passwords or production secrets.

For a quick SQLite run, remove `.env` or change `DB_ENGINE` to `django.db.backends.sqlite3`. MySQL is the intended capstone configuration and is tested by the included CI workflow.

## Run the application

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000/ for the HTML page and http://127.0.0.1:8000/admin/ for Django admin.

## API paths

The same router is available under both `/api/` and `/restaurant/`.

| Method | Endpoint | Purpose | Auth |
|---|---|---|---|
| GET | `/api/menu/` | List menu items | Public |
| POST | `/api/menu/` | Create a menu item | Required |
| GET | `/api/menu/{id}/` | Retrieve a menu item | Public |
| PUT/PATCH | `/api/menu/{id}/` | Update a menu item | Required |
| DELETE | `/api/menu/{id}/` | Delete a menu item | Required |
| GET | `/api/booking/` | List current user's bookings | Required |
| POST | `/api/booking/` | Create a booking | Required |
| GET | `/api/booking/{id}/` | Retrieve a booking | Required |
| PUT/PATCH | `/api/booking/{id}/` | Update a booking | Required |
| DELETE | `/api/booking/{id}/` | Delete a booking | Required |
| POST | `/api/register/` | Register a user and return a token | Public |
| POST | `/api/token/` | Obtain token using username/password | Public |
| GET | `/api/me/` | Current user's profile | Required |

Plural booking aliases are also available at `/api/bookings/` and `/restaurant/bookings/`. Menu aliases are at `/restaurant/menu/`.

### Register a user

`POST /api/register/`

```json
{
  "username": "lemon_guest",
  "email": "guest@example.com",
  "password": "P!neappleSaffron2026Lime"
}
```

The response contains the new user's public profile and a token.

### Create a menu item

`POST /api/menu/` with header `Authorization: Token YOUR_TOKEN`:

```json
{
  "title": "Greek salad",
  "description": "Crisp lettuce, peppers, olives and feta.",
  "price": "12.50",
  "inventory": 20,
  "category": "Salads"
}
```

### Create a table booking

`POST /api/booking/` with the same authorization header:

```json
{
  "name": "Alex Morgan",
  "no_of_guests": 4,
  "booking_date": "2027-01-15T19:30:00Z",
  "notes": "Window table, if available."
}
```

The authenticated user is assigned automatically; the API does not allow a client to assign a booking to another user.

## Insomnia testing

1. Import `insomnia/Little-Lemon-API.json` into Insomnia.
2. Set `base_url` to `http://127.0.0.1:8000`.
3. Send **Register user** or **Get token** first.
4. Copy the returned token and replace `PASTE_TOKEN_HERE` in each protected request's `Authorization` header with `Token YOUR_TOKEN`.
5. Test the menu and booking requests. The collection includes list, create, update, and delete examples.

You can also use the DRF browser at `/api/menu/` or `/api/booking/`, and the login page at `/api-auth/login/`.

## Run tests

```bash
python manage.py test
```

The tests use the database configured in `.env`. When testing against MySQL, the configured account must have permission to create and drop test databases. The GitHub Actions workflow runs checks and tests against a MySQL 8 service.

## Peer-review notes

The requested endpoint list is also provided in `Readme.txt`. Menu reads are public, menu writes require authentication, and booking endpoints require authentication. A normal user sees only their bookings; staff users can see all bookings.
