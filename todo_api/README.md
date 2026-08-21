# Todo API

A RESTful Todo management API built with **FastAPI** and **PostgreSQL**, featuring JWT-based authentication, user management, and database migrations powered by **Alembic**.

## Features

- 🔐 **JWT Authentication** — secure user registration and login with hashed passwords
- ✅ **Todo CRUD** — create, read, update, and delete todo items per authenticated user
- 🗄️ **PostgreSQL + SQLAlchemy ORM** — robust relational data modeling
- 🔄 **Alembic Migrations** — version-controlled database schema changes
- 🧩 **Layered Architecture** — clear separation between routes, services, models, and validation
- 📄 **Auto-generated API Docs** — interactive Swagger UI out of the box via FastAPI

## Tech Stack

| Layer          | Technology                     |
|----------------|---------------------------------|
| Framework      | FastAPI                        |
| Language       | Python 3.13                    |
| Database       | PostgreSQL                     |
| ORM            | SQLAlchemy                     |
| Migrations     | Alembic                        |
| Auth           | PyJWT, python-jose, Passlib (bcrypt) |
| Validation     | Pydantic                       |
| Server         | Uvicorn                        |

## Project Structure

```
todo_api/
├── alembic/                 # Database migration environment and version history
│   └── versions/
├── config/                  # Database connection and app configuration
│   └── database.py
├── models/                  # SQLAlchemy ORM models
│   ├── user_model.py
│   └── todos_model.py
├── routes/                  # API route definitions (endpoints)
│   ├── user_routes.py
│   └── todo_routes.py
├── schemas/                 # Pydantic request/response schemas
├── services/                # Business logic layer
│   ├── user_services.py
│   └── todos_services.py
├── utils/                   # Shared utilities (auth, token handling)
│   └── auth_utilis.py
├── validations/             # Input validation logic
│   └── validations.py
├── .env                     # Environment variables (not committed)
├── .gitignore
├── alembic.ini               # Alembic configuration
├── main.py                   # Application entry point
├── requirements.txt          # Python dependencies
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.13+
- PostgreSQL (running instance with a database created)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Faizan-Ansari-74/<your-repo-name>.git
cd todo_api
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root with the following variables:

```env
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/<database_name>
SECRET_KEY=<your-secret-key>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Run database migrations

```bash
alembic upgrade head
```

### 6. Start the development server

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Documentation

Once the server is running, interactive documentation is available at:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

## Database Migrations

This project uses Alembic to manage schema changes.

**Generate a new migration after model changes:**
```bash
alembic revision --autogenerate -m "description of change"
```

**Apply migrations:**
```bash
alembic upgrade head
```

**Roll back the last migration:**
```bash
alembic downgrade -1
```

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. After registering and logging in, include the issued token in the `Authorization` header of protected requests:

```
Authorization: Bearer <your_token_here>
```

## Environment Variables

| Variable                      | Description                                  |
|--------------------------------|-----------------------------------------------|
| `DATABASE_URL`                | PostgreSQL connection string                  |
| `SECRET_KEY`                  | Secret key used to sign JWT tokens            |
| `ALGORITHM`                   | JWT signing algorithm (e.g. `HS256`)          |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry duration in minutes              |

## Roadmap

- [ ] Add pagination for todo listing
- [ ] Add unit and integration tests
- [ ] Add role-based access control
- [ ] Dockerize the application

## License

This project is licensed under the MIT License.

## Author

Built and maintained by **Muhammad Faizan** ([@Faizan-Ansari-74](https://github.com/Faizan-Ansari-74))