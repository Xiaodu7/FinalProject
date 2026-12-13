# IS601 Final Project - Advanced Calculator Application

## Project Overview

This project extends the calculator application developed in Module 14.
It uses FastAPI, SQLAlchemy, PostgreSQL, and Docker to provide a web-based
calculator with user authentication and calculation history.

For my final project, I added two new calculation operations,
Exponentiation and Modulus. I also updated the backend, frontend,
input validation, and automated tests to support these features.

## Features

- User registration and login
- JWT authentication and password hashing
- Personal calculation history
- Browse, Read, Edit, Add, and Delete (BREAD) operations
- Input validation and error handling
- Automated testing and Docker deployment

## Supported Calculations

| Operation | Input | Result |
|-----------|-------|--------|
| Addition | 8,2 | 10 |
| Subtraction | 8,2 | 6 |
| Multiplication | 8,2 | 16 |
| Division | 8,2 | 4 |
| Exponentiation | 2,3 | 8 |
| Modulus | 10,3 | 1 |

## New Features

### Exponentiation

Calculates the first number raised to the power of the second number.

Example: 2,3 returns 8.

The application validates the number of inputs and handles invalid
or excessively large results.

### Modulus

Calculates the remainder of division.

Example: 10,3 returns 1.

The application prevents modulus by zero and displays an error
message when invalid inputs are provided.

Both operations support calculation history, editing, viewing,
and deletion.

## Technologies

- Python 3.11
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- HTML and JavaScript
- Docker and Docker Compose
- Pytest and Playwright
- GitHub Actions

## Running the Application

### 1. Clone the Repository

```bash
git clone https://github.com/Xiaodu7/FinalProject.git
cd FinalProject
```

### 2. Start Docker

Make sure Docker Desktop is running.

```bash
docker compose up -d --build
```

### 3. Access the Application

- Application: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- pgAdmin: http://localhost:5050

Register a new account, log in, and select a calculation type
from the dashboard.

### 4. Stop the Application

```bash
docker compose down
```

## Running Tests Locally

The following instructions are for Ubuntu or WSL with Python 3.11
and Docker installed.

### Create a Virtual Environment

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

Alternatively, use Conda:

```bash
conda create -n is601final python=3.11 -y
conda activate is601final
```

### Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install --with-deps chromium
```

On my Ubuntu 26.04 WSL environment, I used the following workaround
with the existing browser dependencies installed:

```bash
export PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64
python -m playwright install chromium
```

### Start the Test Database

```bash
docker compose up -d --wait db
export DATABASE_URL='postgresql://postgres:postgres@localhost:5432/fastapi_test_db'
```

Use a dedicated test database because the tests reset database tables.

### Run All Tests

```bash
python -m pytest tests/unit tests/integration tests/e2e
```

### Run Individual Test Categories

```bash
python -m pytest tests/unit
python -m pytest tests/integration
python -m pytest tests/e2e
```

## Testing Results

Local testing results:

- 136 passed
- 0 failed
- 1 skipped
- 86% overall code coverage

The new tests cover calculation logic, invalid inputs, API endpoints,
database operations, authentication requirements, and browser interactions.

## CI/CD Pipeline

GitHub Actions is configured to:

1. Install dependencies.
2. Run unit, integration, and end-to-end tests.
3. Build the Docker image.
4. Perform a Trivy security scan.
5. Publish the Docker image to Docker Hub after successful checks
   on the main branch.

## Repository Links

- GitHub: https://github.com/Xiaodu7/FinalProject
- Docker Hub: https://hub.docker.com/r/xdu7/finalproject
- GitHub Actions: https://github.com/Xiaodu7/FinalProject/actions

## Reflection

One of the main things I learned from this project was how a small
feature can affect different parts of an application. Adding two new
calculation types required changes to the models, validation schemas,
frontend, and existing tests.

The original project also used modulus as an unsupported operation
in one of its tests. After implementing modulus, I had to update that
test while keeping its original purpose.

More details are available in [REFLECTION.md](REFLECTION.md).
