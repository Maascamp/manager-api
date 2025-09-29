# Manager Assistant Application Makefile

.PHONY: help dev test build clean install lint security

# Default target
help:
	@echo "Manager Assistant Application"
	@echo "Available commands:"
	@echo "  dev         - Start development environment"
	@echo "  test         - Run all tests"
	@echo "  build        - Build production images"
	@echo "  clean        - Clean up containers and volumes"
	@echo "  install      - Install dependencies"
	@echo "  lint         - Run linting"
	@echo "  security     - Run security scans"

# Development
dev:
	@echo "🚀 Starting development environment..."
	./scripts/dev.sh

# Testing
test:
	@echo "🧪 Running tests..."
	./scripts/test.sh

# Build
build:
	@echo "🏗️  Building for production..."
	./scripts/build.sh

# Clean up
clean:
	@echo "🧹 Cleaning up..."
	docker-compose down -v
	docker system prune -f

# Install dependencies
install:
	@echo "📦 Installing dependencies..."
	@echo "🐍 Setting up Python virtual environment..."
	python3 -m venv venv
	@echo "🔧 Activating virtual environment..."
	@echo "source venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt && pip install -r requirements-dev.txt" | bash
	@echo "📦 Installing frontend dependencies..."
	cd frontend && npm install

# Linting
lint:
	@echo "🔍 Running linting..."
	python -m black src/ tests/
	python -m isort src/ tests/
	python -m flake8 src/ tests/
	cd frontend && npm run lint
	cd frontend && npm run type-check

# Security
security:
	@echo "🔒 Running security scans..."
	python -m bandit -r src/
	python -m safety check
	cd frontend && npm audit

# Database
db-migrate:
	@echo "🗄️  Running database migrations..."
	python -m alembic upgrade head

db-reset:
	@echo "🗄️  Resetting database..."
	docker-compose down db
	docker volume rm mgr-api_postgres_data || true
	docker-compose up -d db
	sleep 5
	python -m alembic upgrade head

# Docker
docker-up:
	@echo "🐳 Starting Docker services..."
	docker-compose up -d

docker-down:
	@echo "🐳 Stopping Docker services..."
	docker-compose down

# Production
prod:
	@echo "🚀 Starting production environment..."
	docker-compose -f docker-compose.prod.yml up -d
