# PFMS Backend

Professional FastAPI + PostgreSQL backend for the Personal Finance Management System.

## Features

- JWT Authentication (Register / Login / Refresh)
- Protected routes with current-user dependency
- Full CRUD for:
  - Transactions (Income and Expenses) + period summary
  - Budgets (with utilization and status)
  - Savings Goals + Contributions
  - Investments + Portfolio summary
  - Debts + Repayments + Debt-to-Income
  - Financial Goals
  - Journal entries
- Strong validation with Pydantic v2
- Async SQLAlchemy 2.0
- CORS ready for the frontend
- Auto-generated OpenAPI docs

## Tech Stack

- Framework: FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy 2.0 (async)
- Auth: JWT (python-jose) + bcrypt
- Validation: Pydantic v2
- Migrations: Alembic (ready)
- Server: Uvicorn

## Quick Start

### 1. PostgreSQL

```sql
CREATE USER pfms_user WITH PASSWORD 'pfms_password';
CREATE DATABASE pfms_db OWNER pfms_user;
GRANT ALL PRIVILEGES ON DATABASE pfms_db TO pfms_user;
```

### 2. Install

```bash
cd pfms-backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Environment

```bash
cp .env.example .env
```

Edit SECRET_KEY and DATABASE_URL if needed.

### 4. Run

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

## API Overview

| Area         | Base Path                  | Auth |
|--------------|----------------------------|------|
| Auth         | /api/v1/auth               | No   |
| Users        | /api/v1/users              | Yes  |
| Transactions | /api/v1/transactions       | Yes  |
| Budgets      | /api/v1/budgets            | Yes  |
| Savings      | /api/v1/savings            | Yes  |
| Investments  | /api/v1/investments        | Yes  |
| Debts        | /api/v1/debts              | Yes  |
| Goals        | /api/v1/goals              | Yes  |
| Journal      | /api/v1/journal            | Yes  |

### Auth flow

1. POST /api/v1/auth/register
2. POST /api/v1/auth/login or /login/json
3. Use Authorization: Bearer <access_token>
4. POST /api/v1/auth/refresh when needed

## Production Notes

- Set a strong SECRET_KEY
- Prefer Alembic migrations over create_all
- Run behind a reverse proxy with HTTPS
- Add rate limiting and structured logging as needed
