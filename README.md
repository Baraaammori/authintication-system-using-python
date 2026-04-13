# FastAPI Authentication System

A production-style authentication API built with FastAPI, SQLAlchemy, SQLite (default local DB), JWT, and bcrypt hashing.

## Project Structure

```text
python/
├── controllers/
│   ├── auth_controller.py
│   ├── user_controller.py
│   └── stats_controller.py
├── core/
│   ├── config.py
│   ├── deps.py
│   └── security.py
├── models/
│   └── user.py
├── routes/
│   ├── auth.py
│   ├── users.py
│   └── stats.py
├── schemas/
│   ├── auth.py
│   ├── user.py
│   └── stats.py
├── db.py
├── main.py
├── .env.example
├── requirements.txt
└── README.md
```

## Features

- Register (`POST /register`)
- Login (`POST /login`)
- JWT creation and validation
- Password hashing with bcrypt
- Role-based access control (admin/client)
- Admin-only routes:
  - `GET /users` with pagination and filtering
  - `PUT /users/{id}`
  - `DELETE /users/{id}`
- Public stats routes:
  - `GET /stats/count`
  - `GET /stats/average-age`
  - `GET /stats/top-cities`

## Validation Rules

- Email format validation using `EmailStr`
- Unique email constraint
- Phone validation by regex (E.164-like)
- Age must be positive
- Required text fields must be non-empty
- User type must be `admin` or `client`

## Setup

1. Create a virtual environment and activate it.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy environment file and set values:
   ```bash
   copy .env.example .env
   ```
4. Run the server:
   ```bash
   uvicorn main:app --reload
   ```

By default, the app uses a local SQLite file database (`auth_local.db`) so no external database installation is required.

## Optional PostgreSQL

If you want PostgreSQL instead of SQLite, set `DATABASE_URL` in your `.env` file to a PostgreSQL URL and install `psycopg2-binary`.

## Authentication Flow

1. Register with `POST /register`.
2. Login with `POST /login` to get a bearer token.
3. Use `Authorization: Bearer <token>` for protected endpoints.
4. Admin role is required for `/users` routes.

## Example Filters for GET /users

- `GET /users?page=1&size=10`
- `GET /users?city=New%20York`
- `GET /users?age=30&type=client`
- `GET /users?name=ali`
