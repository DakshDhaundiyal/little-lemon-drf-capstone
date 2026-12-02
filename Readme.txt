LITTLE LEMON - COURSERA BACK-END CAPSTONE
==========================================

Base URL (local): http://127.0.0.1:8000

HTML PAGE
---------
GET    /
GET    /restaurant/

MENU API
--------
GET    /api/menu/
POST   /api/menu/
GET    /api/menu/<id>/
PUT    /api/menu/<id>/
PATCH  /api/menu/<id>/
DELETE /api/menu/<id>/

Alternative course-style paths:
GET    /restaurant/menu/
POST   /restaurant/menu/
GET    /restaurant/menu/<id>/
PUT    /restaurant/menu/<id>/
PATCH  /restaurant/menu/<id>/
DELETE /restaurant/menu/<id>/

TABLE BOOKING API (authentication required)
--------------------------------------------
GET    /api/booking/
POST   /api/booking/
GET    /api/booking/<id>/
PUT    /api/booking/<id>/
PATCH  /api/booking/<id>/
DELETE /api/booking/<id>/

Plural aliases are also available at /api/bookings/ and
/restaurant/bookings/.

Alternative course-style paths:
GET    /restaurant/booking/
POST   /restaurant/booking/
GET    /restaurant/booking/<id>/
PUT    /restaurant/booking/<id>/
PATCH  /restaurant/booking/<id>/
DELETE /restaurant/booking/<id>/

AUTHENTICATION
--------------
POST   /api/register/       Create a user; response includes an auth token.
POST   /api/token/          Obtain a token using username and password.
GET    /api/me/             Get the current user's profile.
GET    /api-auth/login/     Browsable API login page.

For protected requests, add this header:
Authorization: Token <your-token>

INSOMNIA
--------
Import insomnia/Little-Lemon-API.json.
Set base_url to http://127.0.0.1:8000.
Register a user, copy the token, and replace PASTE_TOKEN_HERE in each
protected request's Authorization header with Token YOUR_TOKEN.

SETUP
-----
See README.md for virtual environment, MySQL configuration, migrations,
superuser creation, and instructions for running the server and tests.
