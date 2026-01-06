#!/bin/bash
# Script to stop the server running on port 8000

echo "Stopping server on port 8000..."

# Find processes using port 8000
PIDS=$(lsof -ti:8000)

if [ -z "$PIDS" ]; then
    echo "No process found running on port 8000"
    exit 0
fi

echo "Found processes: $PIDS"

# Kill the processes
for PID in $PIDS; do
    echo "Killing process $PID..."
    kill -9 $PID 2>/dev/null
done

sleep 1

# Verify port is free
if lsof -ti:8000 > /dev/null 2>&1; then
    echo "Warning: Port 8000 may still be in use"
else
    echo "✓ Port 8000 is now free"
fi

