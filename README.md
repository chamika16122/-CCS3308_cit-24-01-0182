# Todo Web Application - Docker Deployment

## Project Overview

This is a multi-container Docker application demonstrating containerization, networking, and persistent storage.

### Application Description

The **Todo Web Application** is a full-stack web application that allows users to:
- Create new todos with titles and descriptions
- Mark todos as completed
- Delete todos
- View all todos in real-time
- Persistent data storage across container restarts

## Deployment Requirements

### Software Requirements
- **Docker**: Version 20.10 or higher
- **Docker Compose** (optional): Version 2.0 or higher
- **Bash Shell**: For running shell scripts

### Hardware Requirements
- **Minimum**: 2GB RAM, 10GB free disk space
- **Recommended**: 4GB RAM, 20GB free disk space

## Network and Volume Details

### Docker Network: `todo-network`
**Type**: Bridge Network
**Purpose**: Enables inter-container communication

### Named Volume: `todo-data`
**Purpose**: Persistent storage for PostgreSQL data

## Services

1. **PostgreSQL Database** (postgres_db)
   - Port: 5432 (internal)
   - Volume: todo-data

2. **Flask Backend API** (todo_backend)
   - Port: 5000
   - Database: PostgreSQL

3. **Nginx Frontend** (todo_frontend)
   - Port: 3000
   - Web Server: Nginx

## Quick Start

### Step 1: Prepare Resources
```bash
chmod +x *.sh
./prepare-app.sh
```

### Step 2: Start Application
```bash
./start-app.sh
```

### Step 3: Access Application
Open browser: http://localhost:3000

### Step 4: Stop Application
```bash
./stop-app.sh
```

### Step 5: Remove Everything
```bash
./remove-app.sh
```

## API Endpoints

- `GET /api/health` - Health check
- `GET /api/todos` - Get all todos
- `POST /api/todos` - Create new todo
- `PUT /api/todos/<id>` - Update todo
- `DELETE /api/todos/<id>` - Delete todo

## Useful Commands

```bash
# View running containers
docker ps

# View logs
docker logs -f todo_backend

# Execute command in container
docker exec -it todo_backend bash

# Check database
docker exec postgres_db psql -U postgres -d todoapp -c "SELECT * FROM todos;"
```

## Troubleshooting

### Port Already in Use
```bash
lsof -i :3000
kill -9 <PID>
```

### Docker Not Running
Ensure Docker Desktop is running or Docker daemon is started.

### Database Connection Error
Wait a few seconds and retry. The database may need initialization time.

### Frontend Shows Blank Page
Check browser console for API errors. Verify backend is running.

## Assignment Details

**Course**: CCS3308 - Virtualization and Containers
**Due Date**: 15th August 2025
**Requirements Met**:
- ✅ Multiple services (PostgreSQL, Flask, Nginx)
- ✅ Separate containers
- ✅ Own ports (5432, 5000, 3000)
- ✅ Service communication via network
- ✅ Persistent volume (todo-data)
- ✅ prepare-app.sh, start-app.sh, stop-app.sh, remove-app.sh
- ✅ Complete README documentation

## File Structure
my-docker-app/

├── prepare-app.sh

├── start-app.sh

├── stop-app.sh

├── remove-app.sh

├── README.md

├── docker-compose.yaml (optional)

├── backend/

│   ├── Dockerfile

│   ├── .dockerignore

│   ├── app.py

│   └── requirements.txt

├── frontend/

│   ├── index.html

│   ├── style.css

│   └── script.js

└── db/

└── init.sql
## Support

For issues or questions, review the logs or consult Docker documentation at https://docs.docker.com/
