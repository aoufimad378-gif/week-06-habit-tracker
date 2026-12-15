# Starter — Habit Tracker

A tiny FastAPI + SQLite service for habits and daily check-ins. You'll add two features
on branches, open PRs, and run an AI reviewer.

## Setup
```bash
pip install -r requirements.txt
pytest                      # 3 tests should pass
uvicorn main:app --reload   # http://localhost:8000  (docs at /docs)
```

## Endpoints
- `POST /habits` `{ "name": ... }`
- `GET /habits`
- `POST /habits/{id}/checkin` `{ "day": "2026-09-22" }`
- `GET /habits/{id}/checkins`

## Files
- `main.py` — the app
- `test_main.py` — pytest suite
- `docs/TASKS.md` — the two features to implement

## Local checks

Install with `python -m pip install -r requirements-dev.txt`. Run
`python -m black --check main.py test_main.py` for formatting,
`python -m ruff check main.py test_main.py` for linting, and
`python -m pytest -q` to verify behavior. Pytest returns exit status 1
when a test fails. An intentional failing test was run in a temporary
copy and confirmed this behavior.
