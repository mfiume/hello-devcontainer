#!/bin/bash
#
# Quick test script to run the dev container locally without VS Code
#

set -e

echo "=================================="
echo "🐳 Building Dev Container..."
echo "=================================="
docker build -t hello-devcontainer -f .devcontainer/Dockerfile .

echo ""
echo "=================================="
echo "🚀 Running Container..."
echo "=================================="
echo "📍 The app will be available at: http://localhost:5000"
echo "🛑 Press Ctrl+C to stop"
echo "=================================="
echo ""

docker run -it --rm \
  -v "$(pwd):/workspace" \
  -w /workspace \
  -p 5000:5000 \
  hello-devcontainer \
  bash -c "pip install -q -r requirements.txt && python app.py"
