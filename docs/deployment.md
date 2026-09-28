# Deployment Guide

This guide details how to deploy the **Kanban Task Board** project locally, via automated Jenkins pipeline, and on AWS cloud infrastructure using Terraform and Ansible.

---

## 1. Prerequisites

Before starting, ensure the following tools are installed on your workstation or build server:
- **Git**: `>= 2.30`
- **Python**: `>= 3.9`
- **Docker**: `>= 20.10`
- **Terraform**: `>= 1.5.0`
- **Ansible**: `>= 2.12`
- **kubectl**: `>= 1.25`

---

## 2. Local Application Setup (Development)

### Run locally with Python HTTP Server
```bash
# Navigate to application directory
cd app

# Start lightweight HTTP server on port 8080
python -m http.server 8080
```
Open browser at: `http://localhost:8080`

### Run local tests
```bash
python -m unittest tests/test_app.py
python -m unittest tests/test_configs.py
# Or use test script
bash scripts/test.sh
```

---

## 3. Docker Container Deployment

### Build local Docker image
```bash
docker build -t kanban-task-board:latest .
```

### Run local container
```bash
docker run -d -p 8080:80 --name kanban-app kanban-task-board:latest
```
Verify container health:
```bash
docker ps
curl http://localhost:8080/healthz
```

---

## 4. Terraform Infrastructure Provisioning (AWS)

> [!WARNING]
> Provisioning AWS resources like EKS and EC2 instances may incur AWS charges. Ensure you run `terraform destroy` when finished!

```bash
cd terraform

# Copy variable overrides if needed
cp terraform.tfvars.example terraform.tfvars

# Initialize Terraform plugins
terraform init

# Validate configuration syntax
terraform validate

# Review execution plan
terraform plan

# Apply infrastructure provisioning
terraform apply -auto-approve

# Configure local kubectl access to new EKS cluster
aws eks update-kubeconfig --name kanban-eks-cluster --region us-east-1
```

---

## 5. Ansible Configuration Management

```bash
cd ansible

# Check playbook syntax without modifying hosts
ansible-playbook -i inventory/hosts.ini site.yml --syntax-check

# Execute dry-run check
ansible-playbook -i inventory/hosts.ini site.yml --check

# Apply server configuration
ansible-playbook -i inventory/hosts.ini site.yml
```

---

## 6. Kubernetes Cluster Deployment

```bash
# Execute deploy script
bash scripts/deploy.sh

# Or run manual step-by-step apply:
kubectl apply -f kubernetes/namespace.yaml
kubectl apply -f kubernetes/configmap.yaml
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/ingress.yaml
kubectl apply -f kubernetes/hpa.yaml

# Monitor rollout status
kubectl rollout status deployment/kanban-task-board -n kanban-system
```

---

## 7. Teardown & Cleanup

```bash
# Delete Kubernetes resources
kubectl delete -f kubernetes/ -n kanban-system

# Destroy AWS infrastructure via Terraform
cd terraform
terraform destroy -auto-approve
```
