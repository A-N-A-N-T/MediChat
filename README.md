# MediChat

MediChat is an AI-powered full-stack medical web application focused on medicine-related assistance.  
It is structured as a Python backend project with database migration support via Alembic.

Repository: https://github.com/A-N-A-N-T/MediChat

---

## Overview

MediChat is intended to support medical-use workflows such as:

- Retrieving medicine-related information
- Asking questions about medicines
- Analyzing medical reports

The codebase is organized around an application package (`app/`), migration infrastructure (`alembic/` + `alembic.ini`), and test scripts.

---

## Tech Stack

- **Language:** Python
- **Database Migration Tool:** Alembic
- **Containerization Files Present:** Dockerfile, docker-compose.yml

---

## Repository Layout

```text
MediChat/
├── .gitignore
├── Dockerfile
├── alembic.ini
├── alembic/
├── app/
├── docker-compose.yml
├── requirements/
├── test.py
└── test_security.py
```

### Directory/File Notes

- `app/`  
  Main application source code.

- `alembic/`  
  Alembic migration environment and migration scripts.

- `alembic.ini`  
  Alembic configuration file.

- `requirements/`  
  Dependency requirement files.

- `test.py`  
  General testing script.

- `test_security.py`  
  Security-focused test script.

- `Dockerfile` / `docker-compose.yml`  
  Container orchestration/build files currently present in the repo.

---

## Development Workflow

### 1) Clone the repository

```bash
git clone https://github.com/A-N-A-N-T/MediChat.git
cd MediChat
```

### 2) Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

> On Windows PowerShell:
> `.\.venv\Scripts\Activate.ps1`

### 3) Install dependencies

Install using the relevant file(s) from the `requirements/` directory.

```bash
pip install -r requirements/<your-requirements-file>.txt
```

### 4) Apply database migrations

```bash
alembic upgrade head
```

---

## Testing

Run available test scripts directly:

```bash
python test.py
python test_security.py
```

---

## Containerization

Container configuration files are available:

- `Dockerfile`
- `docker-compose.yml`

Use these as the project’s containerization baseline.

---

## Current Status

This repository currently provides the foundational backend/migration/test structure for MediChat.  
For production readiness, ensure runtime configuration, dependency locking, deployment, and CI validation are fully defined in your workflow.

---