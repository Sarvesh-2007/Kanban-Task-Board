#!/bin/bash
# Local & Cluster Deployment Script for Kubernetes
set -e

NAMESPACE="kanban-system"

echo "=========================================="
echo " Deploying Kanban Task Board to Kubernetes"
echo "=========================================="

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "--> Applying Namespace..."
kubectl apply -f kubernetes/namespace.yaml

echo "--> Applying ConfigMap..."
kubectl apply -f kubernetes/configmap.yaml

echo "--> Applying Deployment..."
kubectl apply -f kubernetes/deployment.yaml

echo "--> Applying Service..."
kubectl apply -f kubernetes/service.yaml

echo "--> Applying Ingress..."
kubectl apply -f kubernetes/ingress.yaml

echo "--> Applying HorizontalPodAutoscaler..."
kubectl apply -f kubernetes/hpa.yaml

echo "--> Waiting for rollout completion..."
kubectl rollout status deployment/kanban-task-board -n "$NAMESPACE" --timeout=120s

echo "--> Current Pod Status:"
kubectl get pods -n "$NAMESPACE" -l app=kanban-task-board

echo "--> Service Status:"
kubectl get svc -n "$NAMESPACE"

echo "=========================================="
echo " Deployment Completed Successfully!"
echo "=========================================="
