#!/bin/bash
# Automated Test Execution Script for Kanban Task Board
set -e

echo "=========================================="
echo " Running Automated Test Suites"
echo "=========================================="

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "[1/2] Running HTML/JS Application Tests..."
python -m unittest tests/test_app.py -v

echo "[2/2] Running DevOps Configuration Validation Tests..."
python -m unittest tests/test_configs.py -v

echo "=========================================="
echo " All Tests Passed Successfully!"
echo "=========================================="
