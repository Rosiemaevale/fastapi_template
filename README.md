# FastAPI Template

- uv (dependency + venv manager)
- FastAPI
- Uvicorn
- python-dotenv

## Setup

uv env
source .venv/bin/activate
uv sync

## Run

uv run uvicorn app.main:app --reload

## Endpoints

/         -> basic status
/health   -> health check
