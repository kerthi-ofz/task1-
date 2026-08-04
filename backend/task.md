# Application Refactoring & Architecture Prompt

I already have a fully working application with its functionality implemented. **Do not rebuild the application from scratch.** The main task is to **refactor and reorganize the existing codebase** into a clean, scalable, maintainable architecture using the required technology stack and folder structure below.

## 1. Required Technology Stack

The application **must use**:

### Backend

* Python
* FastAPI
* Uvicorn
* PostgreSQL
* Neon Database
* SQLAlchemy or the existing appropriate PostgreSQL ORM/query approach
* Pydantic / Pydantic Settings
* Pytest
* HTTPX / FastAPI TestClient for API testing

### Frontend

* Keep the existing frontend technology **unless it conflicts with the required architecture**.
* The frontend and backend must remain completely separated.

### Database

Use **Neon PostgreSQL** as the database.

Create a dedicated database configuration/connection module:

```text
backend/db.py
```

This file should contain the database connection/session configuration and should load credentials securely from environment variables.

Do **not** hardcode:

* Database URLs
* Passwords
* API keys
* Secrets
* JWT secrets
* Any other credentials

Use `.env` / environment variables where appropriate.

---

# 2. Required Project Structure

The final project should follow this high-level structure:

```text
project-root/
│
├── frontend/
│   └── ...existing frontend application...
│
├── backend/
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   └── ...API route modules...
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── ...business logic...
│   │
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── ...database/repository logic...
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── ...utility/helper modules...
│   │
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py
│   │   ├── test_routes/
│   │   ├── test_services/
│   │   ├── test_repositories/
│   │   └── test_utils/
│   │
│   ├── db.py
│   ├── server.py
│   ├── requirements.txt
│   ├── .env
│   └── .env.example
│
├── README.md
└── .gitignore
```

Adapt the structure to the existing application's modules and features, but **do not violate the architectural separation**.

---

# 3. Architecture Rules

Follow a clean layered architecture:

```text
Frontend
   ↓
Routes / API Layer
   ↓
Services / Business Logic
   ↓
Repositories / Data Access
   ↓
Neon PostgreSQL
```

Each layer must have a clear responsibility.

### Routes

The `routes/` layer should:

* Define FastAPI endpoints
* Handle HTTP requests/responses
* Validate request input
* Call service functions
* Return appropriate response models
* Handle HTTP-specific exceptions

Routes should **not contain complex business logic**.

Example:

```text
POST /users
      ↓
routes/users.py
      ↓
services/user_service.py
      ↓
repositories/user_repository.py
      ↓
Neon PostgreSQL
```

---

### Services

The `services/` layer should contain:

* Business logic
* Validation that is specific to business rules
* Processing/transformation logic
* Coordination between repositories
* Application-level decisions

Services should not directly depend on HTTP request objects.

---

### Repositories

The `repositories/` layer should contain:

* Database queries
* CRUD operations
* Data persistence
* Database-specific operations

Repositories should isolate database access from the service layer.

The service layer should not contain raw SQL/database queries unless there is a strong architectural reason.

---

### Utils

The `utils/` layer should contain genuinely reusable helper functionality such as:

* Authentication helpers
* Password hashing
* JWT utilities
* Common validators
* File utilities
* Logging utilities
* Shared helper functions

Do not dump unrelated application logic into `utils/`.

---

# 4. FastAPI Application Entry Point

Create:

```text
backend/server.py
```

This should be the main FastAPI application entry point.

It should:

* Create the FastAPI application
* Register/import routers
* Configure middleware if required
* Configure startup/shutdown behavior if required
* Configure global exception handlers where appropriate
* Provide health-check endpoint

Example structure:

```python
from fastapi import FastAPI

app = FastAPI()

# Register routers here

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

The application must be runnable using:

```bash
uvicorn server:app --reload
```

when executed from the `backend` directory.

---

# 5. Database Configuration

Create:

```text
backend/db.py
```

This module should provide:

* Neon PostgreSQL connection
* Database engine/session configuration
* Environment-based configuration
* Proper connection handling
* Dependency injection for FastAPI where appropriate

The database URL must come from an environment variable.

Example:

```env
DATABASE_URL=postgresql://...
```

Never commit real credentials.

Create:

```text
backend/.env.example
```

containing placeholder configuration.

---

# 6. Requirements

Create/update:

```text
backend/requirements.txt
```

Include only the dependencies actually required by the application.

Before finalizing:

* Remove unnecessary packages
* Remove duplicate dependencies
* Verify package compatibility
* Ensure the application can be installed from a clean environment

The project should work with:

```bash
pip install -r requirements.txt
```

---

# 7. Unit Testing

The refactored application **must have proper automated tests**.

Use:

```text
pytest
```

and FastAPI's testing utilities.

Testing should cover:

### API Tests

Test:

* Successful requests
* Invalid requests
* Missing required fields
* Invalid data types
* Authentication failures
* Authorization failures
* Not-found scenarios
* Duplicate records
* Server-side validation failures
* Database failures
* Unexpected errors
* Correct HTTP status codes
* Correct response structures

### Service Tests

Test:

* Business logic
* Valid inputs
* Invalid inputs
* Boundary conditions
* Failure scenarios
* Edge cases

Mock repositories/database dependencies where appropriate.

### Repository Tests

Test:

* Create
* Read
* Update
* Delete
* Search/filter operations
* Empty results
* Duplicate data
* Database exceptions

Use a dedicated test database or appropriate database mocking strategy. **Do not allow tests to accidentally modify production Neon data.**

### Utility Tests

Test:

* Validators
* File/helper functions
* Edge cases
* Invalid inputs

---

# 8. Test Isolation

Tests must be isolated and repeatable.

The test suite should:

* Not depend on execution order
* Not depend on production data
* Not require manual setup
* Clean up test data
* Mock external APIs where appropriate
* Mock external services when necessary
* Use fixtures through `conftest.py`

Example:

```text
tests/
├── conftest.py
├── test_routes/
│   ├── test_users.py
│   └── test_products.py
├── test_services/
├── test_repositories/
└── test_utils/
```

Run tests using:

```bash
pytest
```

---

# 9. Error Handling

Implement consistent error handling.

The API should return appropriate HTTP status codes:

```text
400 → Bad Request
401 → Unauthorized
403 → Forbidden
404 → Not Found
409 → Conflict
422 → Validation Error
500 → Internal Server Error
```

Do not expose:

* Database credentials
* Stack traces
* Internal implementation details
* Sensitive information

to the client.

Use proper logging for debugging.

---

# 10. Existing Functionality Must Not Break

This is extremely important.

The existing application already contains working functionality.

While restructuring:

* Preserve existing features
* Preserve existing API behavior where possible
* Preserve request/response contracts
* Preserve frontend functionality
* Preserve database functionality
* Preserve business rules

Do **not** unnecessarily rewrite working functionality.

If an existing implementation is correct, move/refactor it into the appropriate layer rather than replacing it with a completely different implementation.

---

# 11. Refactoring Process

Follow this process:

### Step 1 — Analyze

First inspect the entire existing repository.

Understand:

* Current folder structure
* Current frontend
* Current backend
* Existing APIs
* Existing database logic
* Business logic
* External APIs
* Environment variables
* Dependencies
* Existing tests

**Do not make changes immediately.**

First identify what needs to move where.

---

### Step 2 — Create Architecture Mapping

Before modifying files, determine:

```text
Existing file/function
        ↓
New architectural location
```

For example:

```text
old_api.py
    ↓
routes/users.py

old_business_logic.py
    ↓
services/user_service.py

old_db_queries.py
    ↓
repositories/user_repository.py

old_helpers.py
    ↓
utils/
```

---

### Step 3 — Refactor Incrementally

Move functionality into the new architecture without breaking behavior.

Maintain clear imports and dependencies.

Avoid circular imports.

Preferred dependency direction:

```text
routes
  ↓
services
  ↓
repositories
  ↓
database
```

Avoid:

```text
repositories → routes
services → routes
database → services
```

---

### Step 4 — Add Tests

After restructuring:

1. Add unit tests
2. Add API tests
3. Add edge-case tests
4. Mock external dependencies
5. Run the complete test suite
6. Fix failures

---

### Step 5 — Verify the Application

Verify:

```bash
pip install -r requirements.txt
```

Then:

```bash
uvicorn server:app --reload
```

Then:

```bash
pytest
```

Also verify that the frontend can communicate with the backend correctly.

---

# 12. Code Quality Requirements

Follow these principles:

* Clean code
* SOLID principles where applicable
* DRY
* Single Responsibility Principle
* Type hints
* Pydantic models for request/response validation
* Proper exception handling
* Meaningful variable/function names
* Modular code
* No unnecessary abstraction
* No duplicated logic
* No dead code
* No commented-out old implementations
* No hardcoded secrets

Use async FastAPI/database operations where they provide a real benefit, but do not introduce unnecessary async complexity.

---

# 13. Documentation

Update/create:

```text
README.md
```

Include:

### Project Overview

Explain what the application does.

### Architecture

Explain:

```text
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

### Project Structure

Explain the purpose of each major folder.

### Installation

```bash
pip install -r backend/requirements.txt
```

### Environment Variables

Document required variables using `.env.example`.

### Running Backend

```bash
cd backend
uvicorn server:app --reload
```

### Running Tests

```bash
cd backend
pytest
```

### API Documentation

Explain that FastAPI provides:

```text
/docs
/redoc
```

---

# 14. Important Restrictions

Do NOT:

* Change the application to Node.js/Express
* Change FastAPI to Flask/Django
* Replace Neon PostgreSQL with MongoDB
* Mix frontend and backend code
* Put everything into one Python file
* Put business logic directly inside routes
* Put all database queries inside services
* Hardcode credentials
* Delete existing functionality
* Rewrite the entire application unnecessarily
* Add libraries without a reason
* Create unnecessary architectural layers

The required backend architecture is:

```text
Python
   +
FastAPI
   +
Uvicorn
   +
Neon PostgreSQL
   +
Routes
   +
Services
   +
Repositories
   +
Utils
   +
Pytest
```

---

# 15. Final Verification Checklist

Before considering the task complete, verify all of the following:

* [ ] Frontend and backend are separate
* [ ] Backend uses Python + FastAPI
* [ ] Uvicorn starts the application
* [ ] Neon PostgreSQL is configured correctly
* [ ] Database credentials come from environment variables
* [ ] `routes/` contains API endpoints
* [ ] `services/` contains business logic
* [ ] `repositories/` contains database access
* [ ] `utils/` contains reusable helpers
* [ ] `server.py` is the FastAPI entry point
* [ ] `requirements.txt` is complete and clean
* [ ] `.env.example` exists
* [ ] Unit tests exist
* [ ] API tests exist
* [ ] Edge cases are tested
* [ ] Error scenarios are tested
* [ ] Tests do not touch production data
* [ ] Existing functionality still works
* [ ] Frontend-backend communication works
* [ ] No hardcoded secrets exist
* [ ] No unnecessary dependencies exist
* [ ] No circular imports exist
* [ ] README is updated
* [ ] `pytest` passes
* [ ] Application starts successfully with Uvicorn

## Most Important Instruction

**Treat the existing application as the source of truth for functionality. Your job is primarily to restructure, refactor, test, and improve maintainability — not to reinvent the application.**

Before making destructive changes, understand the existing implementation and preserve working behavior.