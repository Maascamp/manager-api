#!/bin/bash

# Manager Assistant Application Setup Script
set -e

echo "🚀 Setting up Manager Assistant Application"

# Check Python version
echo "🐍 Checking Python version..."
python3 --version

# Create virtual environment
echo "📦 Creating Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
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

# Install frontend dependencies
echo "📦 Installing frontend dependencies..."
cd frontend
npm install
cd ..

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp env.example .env
    echo "⚠️  Please update .env with your actual API keys and configuration"
fi

echo "✅ Setup completed successfully!"
echo ""
echo "Next steps:"
echo "1. Update .env with your API keys and configuration"
echo "2. Start development environment: make dev"
echo "3. Or run individual services:"
echo "   - Backend: source venv/bin/activate && python -m uvicorn src.main:app --reload"
echo "   - Frontend: cd frontend && npm run dev"
echo ""
echo "Remember to activate the virtual environment before running Python commands:"
echo "source venv/bin/activate"
