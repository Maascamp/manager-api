#!/bin/bash

# Testing and Validation Script
set -e

echo "🧪 Running Manager Assistant Tests and Validation"

# Start test services
echo "🐳 Starting test services..."
docker-compose up -d db redis

# Wait for services
echo "⏳ Waiting for services to be ready..."
sleep 5

# Run Python tests
echo "🐍 Running Python tests..."
python -m pytest tests/ -v --cov=src --cov-report=html --cov-report=term

# Run security tests
echo "🔒 Running security tests..."
python -m bandit -r src/ -f json -o bandit-report.json
python -m safety check --json --output safety-report.json

# Run frontend tests
echo "📦 Running frontend tests..."
cd frontend
npm test -- --coverage --watchAll=false
npm run lint
npm run type-check
cd ..

# Run integration tests
echo "🔗 Running integration tests..."
python -m pytest tests/integration/ -v

# Generate test report
echo "📊 Generating test report..."
echo "Test Results Summary:"
echo "- Python tests: $(find . -name "*.py" -path "./src/*" | wc -l) files"
echo "- Frontend tests: $(find frontend/src -name "*.test.*" | wc -l) files"
echo "- Security scan completed"
echo "- Integration tests completed"

echo "✅ All tests completed successfully!"
