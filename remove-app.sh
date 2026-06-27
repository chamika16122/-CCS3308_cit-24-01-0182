#!/bin/bash
set -e
echo "Removing Docker Application..."
docker stop $(docker ps -q -f network=todo-network) 2>/dev/null || true
docker rm postgres_db todo_backend todo_frontend 2>/dev/null || true
docker rmi todo-backend:latest todo-frontend:latest 2>/dev/null || true
docker network rm todo-network 2>/dev/null || true
docker volume rm todo-data 2>/dev/null || true
echo "✅ Removed!"
