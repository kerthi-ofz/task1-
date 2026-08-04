# ENDZ API Backend - Clean Layered Architecture

This repository contains the backend API and frontend client for the **ENDZ training & software solutions platform**, refactored into a clean, layered architecture.

## Architecture

The backend is built with Python, FastAPI, and SQLAlchemy (with Neon PostgreSQL as the primary database), following a clean separation of concerns:

```
Frontend
   ↓
FastAPI Routes
   ↓
Services
   ↓
Repositories
   ↓
Neon PostgreSQL
```

Each layer has distinct responsibilities:
1. **Routes (API Layer)**: Handles incoming HTTP requests, validates inputs using Pydantic, calls the appropriate service, and returns responses.
2. **Services (Business Logic)**: Houses business logic, domain validation, and coordinates repository calls.
3. **Repositories (Data Access)**: Isolates database CRUD operations and raw queries from the rest of the application.
4. **Neon PostgreSQL**: Cloud-hosted PostgreSQL database.

---

## Project Structure

```text
task i/
├── forntend/                  # Frontend single-page application (HTML, CSS, JS)
└── backend/                   # Python FastAPI Backend
    ├── routes/                # FastAPI endpoints (auth, enquiries, sync, tasks)
    ├── services/              # Business logic modules
    ├── repositories/          # Database CRUD operations
    ├── utils/                 # General helpers and utilities
    ├── tests/                 # Isolated pytest suite
    ├── config.py              # Centralised Pydantic configuration settings
    ├── db.py                  # SQLAlchemy engine & session lifecycle setup
    ├── models.py              # SQLAlchemy database models
    ├── server.py              # FastAPI application entry point
    ├── requirements.txt       # Production & testing dependencies
    ├── .env                   # Local configuration variables
    └── .env.example           # Shared configuration template
```

---

## Installation

1. Make sure you are in the `backend/` directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Environment Variables

Copy `.env.example` to `.env` and fill in the required variables:

```bash
cp .env.example .env
```

Ensure `NEON_DATABASE_URL` is set to your Neon PostgreSQL connection string.

---

## Running Backend

Start the FastAPI application using Uvicorn:

```bash
cd backend
uvicorn server:app --reload
```

---

## Running Tests

We use `pytest` for automated testing. The test suite is fully isolated and runs against an in-memory SQLite database, guaranteeing that production/staging databases are never modified.

To execute tests:

```bash
cd backend
pytest
```

---

## API Documentation

FastAPI automatically generates interactive API documentation. Once the server is running, visit:
* Swagger UI: [http://localhost:3000/docs](http://localhost:3000/docs)
* ReDoc: [http://localhost:3000/redoc](http://localhost:3000/redoc)
