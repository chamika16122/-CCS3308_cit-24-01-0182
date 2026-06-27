#!/bin/bash
set -e
echo "Preparing Docker Application..."
docker network create todo-network 2>/dev/null || true
docker volume create todo-data 2>/dev/null || true
docker build -t todo-backend:latest ./backend
mkdir -p ./frontend
cat > ./frontend/Dockerfile << 'DOCKEREOF'
FROM nginx:alpine
COPY . /usr/share/nginx/html
EXPOSE 80
DOCKEREOF
docker build -t todo-frontend:latest ./frontend
rm -f ./frontend/Dockerfile
docker pull postgres:15-alpine
echo "✅ Preparation Complete!"
