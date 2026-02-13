#!/bin/bash
# Helper script to run frontend using the local portable node binary

# Get absolute path to temp_node
PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"
NODE_BIN="$PROJECT_ROOT/temp_node/bin"

if [ ! -d "$NODE_BIN" ]; then
    echo "Error: Portable Node.js not found in $NODE_BIN"
    echo "Please ensure the setup process completed successfully."
    exit 1
fi

export PATH="$NODE_BIN:$PATH"

echo "Using Node.js version: $(node -v)"
echo "Using npm version: $(npm -v)"

cd frontend
echo "Starting Frontend..."
npm run dev
