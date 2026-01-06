# Task 2 — Atomic Decorator

Demonstrates using `@transaction.atomic` to ensure DB writes are all-or-nothing.

## Quickstart
```bash
python -m venv .venv && . .venv/bin/activate
pip install django
python manage.py migrate
python manage.py runserver
```
Use the form and optionally tick **simulate_error** to trigger a rollback.

Generated 2025-08-22 18:01.
