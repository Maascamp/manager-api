#!/bin/bash

# Development Environment Setup Script
set -e

echo "🚀 Setting up Manager Assistant Development Environment"

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker Desktop."
    exit 1
fi

# Check if .env file exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp env.example .env
    echo "⚠️  Please update .env with your actual API keys and configuration"
fi

# Set up Python virtual environment
echo "🐍 Setting up Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Start development services
echo "🐳 Starting development services with Docker Compose..."
docker-compose up -d db redis jaeger prometheus

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 10

# Install frontend dependencies
echo "📦 Installing frontend dependencies..."
cd frontend
npm install
cd ..

# Run database migrations
echo "🗄️  Running database migrations..."
python -m alembic upgrade head

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "⚠️  Virtual environment not activated. Activating now..."
    source venv/bin/activate
fi

# Start the application
echo "🎯 Starting Manager Assistant Application..."
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo "Jaeger UI: http://localhost:16686"
echo "Prometheus: http://localhost:9090"
echo "Grafana: http://localhost:3001 (admin/admin)"

# Start backend and frontend in parallel
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload &
cd frontend && npm run dev &
wait
