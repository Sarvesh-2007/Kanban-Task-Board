#!/bin/bash
# Local & CI Build Automation Script for Kanban Task Board
set -e

IMAGE_NAME=${1:-"kanban-task-board"}
TAG=${2:-"latest"}

echo "=========================================="
echo " Building Docker Image: ${IMAGE_NAME}:${TAG}"
echo "=========================================="

# Ensure script is executed from project root
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

# Validate required app files
if [ ! -f "app/index.html" ] || [ ! -f "app/style.css" ] || [ ! -f "app/script.js" ]; then
    echo "Error: Required application files missing in app/ directory!"
    exit 1
fi

# Build Docker Image
docker build -t "${IMAGE_NAME}:${TAG}" .

echo "--> Build successful! Image created: ${IMAGE_NAME}:${TAG}"
docker images | grep "${IMAGE_NAME}" | head -n 1
