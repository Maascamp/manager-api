#!/bin/bash

# Production Build Script
set -e

echo "🏗️  Building Manager Assistant for Production"

# Build backend Docker image
echo "🐳 Building backend Docker image..."
docker build -t manager-assistant-api:latest .

# Build frontend
echo "📦 Building frontend..."
cd frontend
npm run build
cd ..

# Build frontend Docker image
echo "🐳 Building frontend Docker image..."
docker build -t manager-assistant-frontend:latest ./frontend

# Run security scan on built images
echo "🔒 Running security scan on Docker images..."
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy image manager-assistant-api:latest
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy image manager-assistant-frontend:latest

# Tag images for registry
echo "📝 Tagging images for registry..."
docker tag manager-assistant-api:latest manager-assistant-api:$(date +%Y%m%d-%H%M%S)
docker tag manager-assistant-frontend:latest manager-assistant-frontend:$(date +%Y%m%d-%H%M%S)

echo "✅ Build completed successfully!"
echo "Images ready for deployment:"
echo "- manager-assistant-api:latest"
echo "- manager-assistant-frontend:latest"
