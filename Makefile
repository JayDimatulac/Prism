# Makefile
.PHONY: dev test lint type-check migrate seed clean

dev:
	cd infra && docker compose up --build

test:
	cd backend && poetry run pytest tests/ -v --cov=app --cov-report=term-missing

lint:
	cd backend && poetry run ruff check app/ tests/
	cd frontend && npm run lint

type-check:
	cd backend && poetry run mypy app/
	cd frontend && npm run tsc -- --noEmit

format:
	cd backend && poetry run ruff format app/ tests/
	cd frontend && npm run prettier -- --write src/

migrate:
	cd backend && poetry run alembic upgrade head

seed:
	cd backend && poetry run python scripts/seed.py

clean:
	cd infra && docker compose down -v