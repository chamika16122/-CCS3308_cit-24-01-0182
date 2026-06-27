#!/bin/bash
echo "Stopping Docker Application..."
docker stop $(docker ps -q -f network=todo-network) 2>/dev/null || true
echo "✅ Stopped! Data preserved."
