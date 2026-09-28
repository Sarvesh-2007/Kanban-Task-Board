# Kanban Task Board — DevOps Academic Presentation Deck

---

## 📊 SLIDE 1: Title & Project Information

```text
================================================================================
                           KANBAN TASK BOARD
      End-to-End Automated Cloud & Kubernetes DevOps Delivery Pipeline
================================================================================

Presenter: Senior DevOps Engineer / Project Candidate
Domain: Cloud Infrastructure, DevOps Engineering, Kubernetes Orchestration
Technology Stack: HTML5, JavaScript, Docker, Jenkins, Terraform, Ansible, AWS EKS, Kubernetes
```

### Key Highlights
- **Application**: Responsive HTML5 Drag-and-Drop Kanban Board with LocalStorage persistence.
- **Pipeline**: Automated CI/CD pipeline from Git commit to AWS EKS production rollout.
- **Resilience**: Zero-downtime rolling updates, self-healing pod recovery, and metrics auto-scaling.

---

## 🎯 SLIDE 2: Executive Summary & Problem Statement

### Problem Statement
Deploying web applications manually introduces human error, deployment downtime, configuration drift, and inconsistent environments across development and production servers.

### Solution
Implement a complete **DevOps Automation Pipeline**:

$$\text{GitHub} \longrightarrow \text{Jenkins} \longrightarrow \text{Docker} \longrightarrow \text{Docker Hub} \longrightarrow \text{Terraform} \longrightarrow \text{Ansible} \longrightarrow \text{Kubernetes} \longrightarrow \text{Production}$$

### Primary Assessment Objectives
1. Eliminate manual deployment steps via automated Jenkins triggers.
2. Package static web assets inside minimal Nginx Alpine containers.
3. Provision reproducible AWS cloud infrastructure using Terraform IaC.
4. Configure server software automatically using Ansible playbooks.
5. Guarantee high availability via Kubernetes self-healing and auto-scaling.

---

## 🏗️ SLIDE 3: System Architecture Overview

```mermaid
graph TD
    Developer([Developer]) -->|Git Push| GitHub[GitHub Repository]
    GitHub -->|Webhook Trigger| Jenkins[Jenkins CI/CD Server]

    subgraph Jenkins Automated Pipeline
        Checkout[1. SCM Checkout] --> Validate[2. Validate Configs]
        Validate --> Test[3. Automated App Tests]
        Test --> Build[4. Docker Build Image]
        Build --> Push[5. Docker Hub Push]
        Push --> TF[6. Terraform Plan/Apply]
        TF --> Ansible[7. Ansible Configuration]
        Ansible --> K8s[8. Kubernetes Rollout]
    end

    Push --> DockerHub[(Docker Hub Registry)]

    subgraph AWS Cloud & Kubernetes Cluster
        EKS[AWS EKS Cluster]
        Ingress[Nginx Ingress Controller]
        Service[ClusterIP Service]
        Pod1[Kanban Pod 1]
        Pod2[Kanban Pod 2]
        HPA[Horizontal Pod Autoscaler]

        Ingress --> Service
        Service --> Pod1
        Service --> Pod2
        HPA -.->|Monitor Load| Pod1
    end

    K8s -->|kubectl apply| EKS
    DockerHub -->|Pull Image| Pod1
    DockerHub -->|Pull Image| Pod2
    User([End User / Faculty Evaluator]) -->|HTTP Access| Ingress
```

---

## 💻 SLIDE 4: Frontend Application & LocalStorage

### Architecture & Technology
- **HTML5 & CSS3**: Responsive flexbox layout with custom dark theme aesthetics.
- **ES6 JavaScript**: Pure client-side logic using HTML5 Drag-and-Drop API events (`dragstart`, `dragover`, `drop`).
- **LocalStorage Persistence**: Saves task state automatically in browser storage (`localStorage.getItem()`, `localStorage.setItem()`).

### Core Features Demonstrated
1. **Task Management**: Add, edit, and delete tasks with Low, Medium, and High priority tags.
2. **Column Workflow**: Move tasks dynamically between **To Do**, **In Progress**, and **Done**.
3. **Live Analytics**: Real-time counter updates for total, pending, and completed tasks.
4. **No Database Needed**: Zero backend database requirements, eliminating external database failure points.

---

## 🌿 SLIDE 5: Source Control & Branching Strategy

### Git Flow Workflow
The project implements a strict enterprise Git branching model:

```text
main (Production Releases)
  └── develop (Integration & Testing)
       ├── feature/kanban-drag-and-drop
       ├── feature/terraform-eks-module
       └── bugfix/nginx-security-headers
```

### Git Hygiene Standards
- **Branch Isolation**: Feature work occurs isolated from `main`.
- **Commit Standards**: Conventional commit messages (`feat:`, `fix:`, `docs:`).
- **Git Protections**: `.gitignore` strictly prevents local environment variables, `.tfstate`, or SSH keys from entering source control.

---

## 🧪 SLIDE 6: Automated Testing & Validation

### Dual-Layer Test Automation
The project implements lightweight automated Python unit tests (`unittest`):

1. **Application Layer Tests (`tests/test_app.py`)**:
   - Validates HTML5 structure, required column containers, and CSS linkage.
   - Verifies ES6 script event handlers (`dragstart`, `drop`) and `localStorage` function calls.

2. **DevOps Configuration Tests (`tests/test_configs.py`)**:
   - Validates syntax and existence of `Dockerfile`, `Jenkinsfile`, Terraform `.tf` files, Ansible playbooks, and Kubernetes manifests.

### Test Execution & Output
```bash
python -m unittest discover -s tests -v
# Output: Ran 9 tests in 0.005s -> OK
```

---

## 🐳 SLIDE 7: Docker Containerization

### Container Design Specifications
- **Base Image**: Official `nginx:1.25-alpine` (Minimal attack surface, lightweight ~20MB).
- **Custom Nginx Configuration**:
  - Gzip asset compression enabled.
  - Security headers added (`X-Frame-Options`, `Content-Security-Policy`, `X-Content-Type-Options`).
  - `/healthz` endpoint for container health probes.
- **Dockerfile Healthcheck**: Integrated `HEALTHCHECK` running `wget http://localhost/healthz`.

### Local Container Verification Commands
```bash
docker build -t kanban-task-board:latest .
docker run -d -p 8080:80 --name kanban-app kanban-task-board:latest
curl http://localhost:8080/healthz  # Returns 200 OK
```

---

## ⚙️ SLIDE 8: Jenkins CI/CD Automation

### Declarative Pipeline (`Jenkinsfile`)
12-Stage Automated Pipeline execution:

| Stage | Action |
| :--- | :--- |
| **1. Checkout** | Fetches latest code from GitHub SCM |
| **2. Validate** | Executes configuration syntax tests |
| **3. Test** | Runs unit test suite (`test_app.py`) |
| **4. Build Docker** | Packages application into Nginx image |
| **5. Security Scan** | Inspects Docker image layers and metadata |
| **6. Push Registry**| Authenticates and pushes image to Docker Hub |
| **7. Terraform Plan**| Validates AWS infrastructure specs |
| **8. Terraform Apply**| Provisions/updates EKS infrastructure |
| **9. Ansible Config**| Ensures target server readiness |
| **10. K8s Deploy** | Applies Kubernetes manifests with new image tag |
| **11. Verify Rollout**| Monitors `kubectl rollout status` until healthy |
| **12. Smoke Test** | Sends verification HTTP request to endpoint |

### Credential Protection
Uses `withCredentials()` bindings for `docker-hub-credentials`, `aws-credentials`, and `kubeconfig-credentials`.

---

## 📦 SLIDE 9: Docker Registry Workflow

### Image Tagging Strategy
Images are pushed to Docker Hub using dynamic build tags to support traceable releases and quick rollbacks:

```text
devopsdemo/kanban-task-board:${BUILD_NUMBER}-${GIT_COMMIT_SHORT}
devopsdemo/kanban-task-board:latest
```

### Registry Authentication Pipeline
```groovy
withCredentials([usernamePassword(credentialsId: 'docker-hub-credentials', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
    sh "echo '$PASS' | docker login -u '$USER' --password-stdin"
    sh "docker push devopsdemo/kanban-task-board:${BUILD_TAG}"
    sh "docker push devopsdemo/kanban-task-board:latest"
}
```

---

## 🌐 SLIDE 10: Infrastructure as Code (Terraform)

### Provisioned AWS Resources (`terraform/`)
- **VPC**: Custom CIDR (`10.0.0.0/16`) with public subnets across 2 Availability Zones.
- **Networking**: Internet Gateway and public Route Tables.
- **Security Groups**: Restricted inbound traffic (Ports 80, 443) and VPC internal routing.
- **IAM Roles**: Least-privilege roles for EKS Cluster and Worker Node Group.
- **AWS EKS Cluster**: Managed Kubernetes cluster with auto-scaling `t3.small` node groups.

### Terraform Command Execution
```bash
cd terraform
terraform init        # Initialize providers
terraform validate    # Check syntax validity
terraform plan        # Preview infrastructure plan
terraform apply       # Provision resources on AWS
```

---

## 🔧 SLIDE 11: Configuration Management (Ansible)

### Playbook Architecture (`ansible/`)
- `site.yml`: Master orchestration playbook.
- `inventory/hosts.ini`: Target control plane and node host inventory.

### Modular Roles
1. **`docker` Role**: Installs Docker engine, containerd, and adds user privileges.
2. **`kubernetes` Role**: Installs `kubectl` binary, AWS CLI v2, and verifies cluster toolchain.
3. **`application` Role**: Creates `kanban-system` namespace and sets up host manifest directories.

### Dry-Run Verification
```bash
ansible-playbook -i inventory/hosts.ini site.yml --check
```

---

## ☸️ SLIDE 12: Kubernetes Container Orchestration

### Kubernetes Resources (`kubernetes/`)
- **Namespace**: `kanban-system` for resource isolation.
- **ConfigMap**: Environment configuration data (`APP_ENV`, `APP_TITLE`).
- **Secret**: `regcred` template for private container registry access.
- **Deployment**: 2+ replicas, RollingUpdate strategy, resource limits (`cpu: 250m, memory: 128Mi`), and securityContext.
- **Service**: ClusterIP service exposing Port 80.
- **Ingress**: Nginx Ingress routing HTTP traffic for host `kanban.local`.

---

## 🔄 SLIDE 13: Zero-Downtime Rolling Updates

### Rolling Update Strategy
```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 0  # Guarantees no capacity drops during updates
    maxSurge: 1        # Creates 1 new pod before terminating old pods
```

### Demonstration Commands
```bash
# Update image tag
kubectl set image deployment/kanban-task-board kanban-container=devopsdemo/kanban-task-board:2.0.0 -n kanban-system

# Monitor rollout status in real time
kubectl rollout status deployment/kanban-task-board -n kanban-system

# Rollback to previous version if needed
kubectl rollout undo deployment/kanban-task-board -n kanban-system
```

---

## 🏥 SLIDE 14: Self-Healing & Health Probes

### Multi-Stage Container Health Probes
```yaml
startupProbe:
  httpGet: { path: /healthz, port: 80 }
  initialDelaySeconds: 3
readinessProbe:
  httpGet: { path: /healthz, port: 80 }
  initialDelaySeconds: 5
livenessProbe:
  httpGet: { path: /healthz, port: 80 }
  initialDelaySeconds: 15
```

### Self-Healing Demonstration
1. Delete a running pod: `kubectl delete pod <pod-name> -n kanban-system`
2. Kubernetes detects replica count mismatch (`1/2`).
3. Kubelet automatically schedules a replacement pod within seconds (`2/2`).

---

## 📈 SLIDE 15: Elastic Auto-Scaling (HPA)

### HorizontalPodAutoscaler Configuration (`hpa.yaml`)
- **Min Replicas**: 2 pods
- **Max Replicas**: 10 pods
- **Target Metric**: 70% average CPU utilization

```bash
# Manual Scaling Command
kubectl scale deployment kanban-task-board --replicas=5 -n kanban-system

# View Auto-Scaling Status
kubectl get hpa -n kanban-system
```

---

## 🔒 SLIDE 16: DevOps Security Practices

### Security Matrix
- **Zero Plain-text Secrets**: Credentials handled via Jenkins Store & Kubernetes Secrets.
- **Container Hardening**: Dropped all capabilities (`drop: [ALL]`), allowed only `NET_BIND_SERVICE`.
- **Git Hygiene**: Strict `.gitignore` policy excluding secrets, keys, and `.tfstate`.
- **Least Privilege**: AWS IAM roles restricted specifically to EKS resources.

---

## 🎬 SLIDE 17: Live 5-Minute Faculty Assessment Demo

### Step-by-Step Assessment Demo
1. **0:00 - 1:00**: Show running Kanban app at `http://localhost:8080`, create task, drag to `In Progress`, refresh browser to show LocalStorage persistence.
2. **1:00 - 2:00**: Run automated unit test suite: `python -m unittest discover -s tests -v`.
3. **2:00 - 3:00**: Walk through `Jenkinsfile` and show the 12 pipeline stages.
4. **3:00 - 4:00**: Show `terraform/main.tf` EKS config & `kubernetes/deployment.yaml` rolling update specs.
5. **4:00 - 5:00**: Execute pod deletion (`kubectl delete pod ...`) to demonstrate live self-healing.

---

## ❓ SLIDE 18: Core Viva Assessment Questions & Answers

### Q1: Why use Nginx Alpine for the Docker container?
**A**: Nginx Alpine is extremely lightweight (~20MB), fast, secure, and ideal for serving static HTML/JS assets with low resource consumption.

### Q2: How does Kubernetes guarantee zero downtime during updates?
**A**: By setting `maxUnavailable: 0` and `maxSurge: 1`, Kubernetes starts a new pod first, verifies readiness probes, and only then terminates the old pod.

### Q3: What is the difference between Terraform and Ansible?
**A**: Terraform is an *infrastructure provisioning* tool (creates VPCs, EKS clusters), whereas Ansible is a *configuration management* tool (installs software and tools inside servers).

---

## 🏁 SLIDE 19: Conclusion & Project Outcomes

### Summary of Achievements
- ✅ End-to-end automated DevOps pipeline built and fully tested.
- ✅ HTML5 Drag-and-Drop SPA with LocalStorage client-side persistence.
- ✅ 100% Infrastructure as Code and automated server provisioning.
- ✅ High-availability Kubernetes cluster deployment with rolling updates, self-healing, and auto-scaling.
- ✅ Zero plain-text credentials in repository code.

---
