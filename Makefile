# Makefile - IMPORTANT: Use TABS not SPACES for indentation!

# Base variables
MANAGE = python manage.py
SOURCE = src

.PHONY: help
help:
	@echo "Available commands:"
	@echo "  make run          - Run development server"
	@echo "  make migrations   - Create migrations"
	@echo "  make migrate      - Apply migrations"
	@echo "  make mm           - Make and apply migrations"
	@echo "  make shell        - Open Django shell"
	@echo "  make super        - Create superuser"
	@echo "  make local-up     - Start local Docker environment"
	@echo "  make local-down   - Stop local Docker environment"

# Development server
run:
	$(MANAGE) migrate
	$(MANAGE) runserver 0.0.0.0:8000

# Database commands
migrations:
	$(MANAGE) makemigrations

migrate:
	$(MANAGE) migrate

mm:
	$(MANAGE) makemigrations
	$(MANAGE) migrate

init:
	$(MANAGE) migrate
	$(MANAGE) init_project

# Django shell
shell:
	$(MANAGE) shell_plus

# Create superuser
super:
	$(MANAGE) createsuperuser

# Celery commands
beat:
	celery -A config_celery.celery beat -l INFO --scheduler django_celery_beat.schedulers:DatabaseScheduler

worker:
	celery -A config_celery.celery worker --concurrency=4 --pool=threads -l INFO

purge:
	celery -A config_celery.celery purge -f

flower:
	celery --app=config_celery.celery \
		--broker="${CELERY_BROKER_URL}" \
		flower \
		--basic_auth="${CELERY_FLOWER_USER}:${CELERY_FLOWER_PASSWORD}"

# Docker production commands
run-local:
	$(MANAGE) migrate --noinput
	$(MANAGE) collectstatic --noinput --clear
	$(MANAGE) init_project
	gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3 --timeout 120 --access-logfile - --error-logfile - --log-level info

run-dev:
	$(MANAGE) migrate --noinput
	$(MANAGE) collectstatic --noinput --clear
	gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3 --timeout 120 --access-logfile - --error-logfile - --log-level info

run-prod:
	$(MANAGE) migrate --noinput
	$(MANAGE) collectstatic --noinput --clear
	gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 4 --timeout 120 --access-logfile - --error-logfile - --log-level warning

# Docker commands
local-up:
	docker compose up --build -d

local-down:
	docker compose down

local-logs:
	docker compose logs -f

local-restart:
	docker compose restart

dev-up:
	docker compose -f docker-compose.yaml -f docker-compose.dev.yaml up --build -d

dev-down:
	docker compose -f docker-compose.yaml -f docker-compose.dev.yaml down

# Clean commands
clean-pyc:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

clean-docker:
	docker compose down -v
	docker system prune -f