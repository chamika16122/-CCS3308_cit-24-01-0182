#!/bin/bash
set -e
echo "Starting Docker Application..."
docker rm postgres_db todo_backend todo_frontend 2>/dev/null || true
docker run -d --name postgres_db --network todo-network --volume todo-data:/var/lib/postgresql/data -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=todoapp --restart unless-stopped postgres:15-alpine
sleep 5
docker exec postgres_db psql -U postgres -d todoapp << 'SQL'
CREATE TABLE IF NOT EXISTS todos (id SERIAL PRIMARY KEY, title VARCHAR(255) NOT NULL, description TEXT, completed BOOLEAN DEFAULT FALSE, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
INSERT INTO todos (title, description, completed) VALUES ('Learn Docker', 'Complete the Docker assignment', false), ('Build App', 'Create 3+ services', false);
SQL
docker run -d --name todo_backend --network todo-network -e DB_HOST=postgres_db -e DB_NAME=todoapp -e DB_USER=postgres -e DB_PASSWORD=postgres --restart unless-stopped -p 5000:5000 todo-backend:latest
sleep 2
docker run -d --name todo_frontend --network todo-network --restart unless-stopped -p 3000:80 todo-frontend:latest
echo "✅ Application Started!"
echo "Open: http://localhost:3000"
docker ps -f network=todo-network
