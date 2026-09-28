# Kanban Task Board — End-to-End DevOps Project

[![DevOps Pipeline](https://img.shields.io/badge/DevOps-Automated%20Pipeline-blue.svg)](https://github.com/)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-RollingUpdate%20%7C%20HPA-326CE5.svg)](https://kubernetes.io/)
[![Terraform](https://img.shields.io/badge/Terraform-AWS%20EKS-7B42BC.svg)](https://www.terraform.io/)
[![Docker](https://img.shields.io/badge/Docker-Nginx%20Alpine-2496ED.svg)](https://www.docker.com/)
[![Jenkins](https://img.shields.io/badge/Jenkins-Declarative%20Pipeline-D24939.svg)](https://www.jenkins.io/)

A complete, production-ready, academic & enterprise DevOps implementation of an **HTML5 Drag-and-Drop Kanban Task Board** application utilizing LocalStorage.

---

## 1. Project Title
**Kanban Task Board: End-to-End Automated Cloud & Kubernetes DevOps Delivery Pipeline**

---

## 2. Project Description
The **Kanban Task Board** is a responsive HTML5 single-page application (SPA) built using CSS3, ES6 JavaScript, and the HTML5 Drag-and-Drop API. It provides a visual task management board with full persistent CRUD functionality without requiring a backend database.

This project demonstrates a complete automated DevOps pipeline encompassing source control, CI/CD automation, containerization, Infrastructure as Code (IaC), configuration management, Kubernetes orchestration, rolling updates, self-healing, and auto-scaling.

---

## 3. Problem Statement
Deploy and operate the **Kanban Task Board** application across a complete, automated DevOps toolchain with zero manual intervention:

$$\text{GitHub} \longrightarrow \text{Jenkins} \longrightarrow \text{Docker} \longrightarrow \text{Docker Hub} \longrightarrow \text{Terraform} \longrightarrow \text{Ansible} \longrightarrow \text{Kubernetes} \longrightarrow \text{Production}$$

---

## 4. Objectives
- Automated build, test, package, and release cycle using Jenkins.
- Containerization using lightweight Nginx web server image (`nginx:alpine`).
- Declarative Cloud Infrastructure provisioning on AWS via Terraform.
- Automated server configuration management using Ansible playbooks.
- Zero-downtime Rolling Updates on Kubernetes.
- Self-healing resilience and metrics-driven auto-scaling.
- Zero secrets committed to source control.

---

## 5. Application Features
- 📋 **Task Management**: Add, edit, and delete tasks with custom priorities (Low, Medium, High).
- 🔄 **Drag and Drop**: Smooth drag-and-drop task movement between columns (`To Do`, `In Progress`, `Done`).
- 💾 **LocalStorage Persistence**: Automated saving and restoration of board state on browser refresh.
- 📊 **Real-time Statistics**: Dynamic counters for total, pending, and completed tasks.
- 🧹 **Bulk Actions**: Clear all completed tasks with one click.
- 📱 **Responsive UI**: Dark-themed, modern interface optimized for mobile and desktop screens.

---

## 6. Technology Stack

| Domain | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend** | HTML5, CSS3, JavaScript (ES6) | Client-side Kanban UI & Drag-and-Drop |
| **Storage** | Web LocalStorage API | Persistent client-side task state |
| **Source Control** | Git, GitHub | Version control & branch management |
| **CI/CD Automation** | Jenkins, Jenkinsfile | Declarative automated pipeline |
| **Containerization** | Docker, Nginx Alpine | Lightweight container packaging |
| **Container Registry**| Docker Hub | Distributed container image registry |
| **Infrastructure as Code**| Terraform (AWS Provider) | Automated VPC & EKS cluster provisioning |
| **Config Management**| Ansible | Server software configuration & setup |
| **Orchestration** | Kubernetes (EKS / Minikube) | Container management, probes & scaling |

---

## 7. Architecture Diagram

```mermaid
graph TD
    Developer([Developer]) -->|Git Push| GitHub[GitHub Repository]
    GitHub -->|Webhook| Jenkins[Jenkins CI/CD Server]

    subgraph Jenkins Pipeline
        Checkout[Checkout] --> Validate[Validate Configs]
        Validate --> Test[Automated App Tests]
        Test --> Build[Build Docker Image]
        Build --> Push[Push to Docker Registry]
        Push --> TF[Terraform Validate/Plan]
        TF --> Ansible[Ansible Playbooks]
        Ansible --> K8sDeploy[kubectl Apply Manifests]
        K8sDeploy --> Verification[Rollout Status Check]
    end

    Push --> DockerHub[(Docker Hub)]

    subgraph Cloud Infrastructure - AWS EKS / Kubernetes
        EKS[Kubernetes Cluster]
        Ingress[Ingress Controller]
        Service[ClusterIP Service]
        Pod1[Kanban Pod 1]
        Pod2[Kanban Pod 2]
        HPA[Horizontal Pod Autoscaler]

        Ingress --> Service
        Service --> Pod1
        Service --> Pod2
        HPA -.->|Autoscale| Pod1
    end

    K8sDeploy -->|Apply| EKS
    DockerHub -->|Pull Image| Pod1
    DockerHub -->|Pull Image| Pod2
    User([End User]) -->|HTTP Traffic| Ingress
```

---

## 8. Repository Structure

```text
kanban-task-board/
│
├── app/                        # Application Source Code
│   ├── index.html              # HTML5 Kanban Interface
│   ├── style.css               # CSS3 Stylesheet
│   └── script.js               # ES6 Drag-and-Drop & LocalStorage Logic
│
├── tests/                      # Automated Test Suite
│   ├── test_app.py             # App structure & LocalStorage unit tests
│   └── test_configs.py         # DevOps configuration validator
│
├── docker/                     # Docker Server Configuration
│   └── nginx.conf              # Production Nginx server config
│
├── terraform/                  # Infrastructure as Code (AWS EKS)
│   ├── versions.tf             # Provider versions
│   ├── providers.tf            # AWS provider definition
│   ├── variables.tf            # Input variables
│   ├── main.tf                 # VPC, Subnets, SG, IAM & EKS definitions
│   ├── outputs.tf              # Output values
│   └── terraform.tfvars.example# Example input values
│
├── ansible/                    # Configuration Management
│   ├── ansible.cfg             # Ansible engine settings
│   ├── site.yml                # Master orchestration playbook
│   ├── inventory/hosts.ini     # Target server inventory
│   └── roles/                  # Reusable Ansible roles
│       ├── docker/             # Docker installation role
│       ├── kubernetes/         # Kubectl & AWS CLI role
│       └── application/        # Application deployment role
│
├── kubernetes/                 # Kubernetes Manifests
│   ├── namespace.yaml          # kanban-system namespace
│   ├── configmap.yaml          # Application configuration
│   ├── secret.yaml.example     # Docker registry pull secret template
│   ├── deployment.yaml         # Rolling update deployment (probes, security)
│   ├── service.yaml            # ClusterIP service
│   ├── ingress.yaml            # Ingress routing configuration
│   └── hpa.yaml                # HorizontalPodAutoscaler
│
├── scripts/                    # Helper Automation Scripts
│   ├── build.sh                # Local Docker build script
│   ├── test.sh                 # Test suite runner
│   └── deploy.sh               # Kubernetes deployment runner
│
├── Jenkinsfile                 # Declarative CI/CD Pipeline
├── Dockerfile                  # Production Nginx Dockerfile
├── .dockerignore               # Docker build context exclusions
├── .gitignore                  # Git exclusions
├── SECURITY.md                 # Security guidelines
├── README.md                   # Master project documentation
└── docs/                       # Detailed Documentation
    ├── architecture.md         # Pipeline architecture & Mermaid diagrams
    ├── deployment.md           # Step-by-step deployment guide
    ├── troubleshooting.md      # 18 failure scenarios with diagnostic commands
    └── viva.md                 # 35 academic viva Q&As
```

---

## 9. Local Application Setup

Run the application locally without external dependencies:

```bash
# Clone the repository
git clone https://github.com/USERNAME/kanban-task-board.git
cd kanban-task-board

# Start local HTTP server
python -m http.server 8080 --directory app
```
Open browser at `http://localhost:8080`.

---

## 10. Git Branching Strategy

The repository follows a standardized GitFlow branching model:

```text
main (Production)
  └── develop (Staging / Integration)
       ├── feature/kanban-drag-and-drop
       ├── feature/terraform-eks-module
       └── bugfix/nginx-cache-headers
```

- `main`: Production-ready code only. Tags correspond to releases.
- `develop`: Integration branch for testing.
- `feature/*`: Short-lived feature branches created from `develop`.

---

## 11. Docker Setup

Build and run the application inside a container:

```bash
# Build Docker image
docker build -t kanban-task-board:latest .

# Run container locally
docker run -d -p 8080:80 --name kanban-app kanban-task-board:latest

# Verify health endpoint
curl http://localhost:8080/healthz
```

---

## 12. Jenkins Setup

1. Install Jenkins plugins: **Git**, **Pipeline**, **Docker Pipeline**, **Credentials Binding**.
2. Configure credentials in Jenkins (`Manage Jenkins` -> `Credentials`):
   - `docker-hub-credentials`: Docker Hub Username & Password/Token.
   - `aws-credentials`: AWS Access Key ID & Secret Access Key.
   - `kubeconfig-credentials`: Kubeconfig secret file for Kubernetes access.
3. Create a new **Pipeline Job** pointing to repository SCM using script path `Jenkinsfile`.

---

## 13. Docker Registry Setup

Authenticating and pushing images to Docker Hub:

```bash
docker login -u <DOCKER_USERNAME>
docker build -t <DOCKER_USERNAME>/kanban-task-board:1.0.0 .
docker tag <DOCKER_USERNAME>/kanban-task-board:1.0.0 <DOCKER_USERNAME>/kanban-task-board:latest
docker push <DOCKER_USERNAME>/kanban-task-board:1.0.0
docker push <DOCKER_USERNAME>/kanban-task-board:latest
```

---

## 14. AWS / Terraform Setup

Provision VPC and EKS cluster on AWS:

```bash
cd terraform
terraform init
terraform validate
terraform plan
terraform apply -auto-approve
```

To configure `kubectl` after creation:
```bash
aws eks update-kubeconfig --name kanban-eks-cluster --region us-east-1
```

---

## 15. Ansible Setup

Configure provisioned servers:

```bash
cd ansible
ansible-playbook -i inventory/hosts.ini site.yml --syntax-check
ansible-playbook -i inventory/hosts.ini site.yml
```

---

## 16. Kubernetes Setup

Deploy application resources to Kubernetes cluster:

```bash
# Run deploy script
bash scripts/deploy.sh

# Or apply manually:
kubectl apply -f kubernetes/namespace.yaml
kubectl apply -f kubernetes/configmap.yaml
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/ingress.yaml
kubectl apply -f kubernetes/hpa.yaml
```

---

## 17. CI/CD Pipeline Stages

1. **Checkout**: Fetches source code from Git repository.
2. **Validate**: Runs syntax and configuration tests.
3. **Test**: Executes automated Python/HTML unit tests.
4. **Build**: Builds Nginx container image.
5. **Security Scan**: Inspects container metadata and layers.
6. **Push Registry**: Publishes image to Docker Hub with version tags.
7. **Terraform Plan**: Validates IaC specifications.
8. **Terraform Apply**: Provisions AWS infrastructure if triggered.
9. **Ansible Config**: Ensures server readiness.
10. **Kubernetes Deploy**: Applies manifests and updates container image tag.
11. **Rollout Verification**: Monitors rollout status until all pods report healthy.
12. **Smoke Test**: Sends HTTP check to verify application availability.

---

## 18. Testing

Run automated tests locally:

```bash
python -m unittest tests/test_app.py
python -m unittest tests/test_configs.py
```
Expected Output:
```text
test_application_files_exist (tests.test_app.TestKanbanApp) ... ok
test_css_rules_valid (tests.test_app.TestKanbanApp) ... ok
test_html_structure_and_columns (tests.test_app.TestKanbanApp) ... ok
test_js_features_and_localstorage (tests.test_app.TestKanbanApp) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.005s

OK
```

---

## 19. Rolling Update Demonstration

To update the application version with zero downtime:

```bash
# Update container image in deployment
kubectl set image deployment/kanban-task-board kanban-container=devopsdemo/kanban-task-board:2.0.0 -n kanban-system

# Monitor rolling update in real time
kubectl rollout status deployment/kanban-task-board -n kanban-system

# View rollout history
kubectl rollout history deployment/kanban-task-board -n kanban-system

# Undo rollout (Rollback to previous version)
kubectl rollout undo deployment/kanban-task-board -n kanban-system
```

---

## 20. Self-Healing Demonstration

Demonstrate Kubernetes automatic container recovery:

```bash
# Get running pod name
POD_NAME=$(kubectl get pods -n kanban-system -l app=kanban-task-board -o jsonpath='{.items[0].metadata.name}')

# Delete running pod
kubectl delete pod $POD_NAME -n kanban-system

# Watch Kubernetes recreate replacement pod immediately
kubectl get pods -n kanban-system -w
```
**Explanation**: The Deployment controller enforces the `replicas: 2` desired state. When a pod is deleted, Kubernetes detects a state mismatch and automatically schedules a new pod.

---

## 21. Scaling Demonstration

### Manual Scaling
```bash
# Scale deployment to 5 replicas
kubectl scale deployment kanban-task-board --replicas=5 -n kanban-system

# Verify running pods
kubectl get pods -n kanban-system
```

### Automatic Scaling (HPA)
```bash
# View HorizontalPodAutoscaler status
kubectl get hpa -n kanban-system
```
When CPU load exceeds 70%, HPA automatically scales replicas up to 10.

---

## 22. Troubleshooting

See [docs/troubleshooting.md](docs/troubleshooting.md) for 18 detailed failure scenarios and diagnostic commands.

Quick diagnostic commands:
```bash
kubectl get pods -n kanban-system
kubectl describe pod <POD_NAME> -n kanban-system
kubectl logs <POD_NAME> -n kanban-system
```

---

## 23. Security

- **Secrets Management**: No plain-text passwords or keys in code.
- **Least Privilege Containers**: Non-root container capabilities with dropped root privileges.
- **Kubernetes Security**: Readiness/Liveness probes and read-only filesystems.
- See [SECURITY.md](SECURITY.md) for detailed guidelines.

---

## 24. Cleanup

To destroy all cloud resources and avoid AWS charges:

```bash
# Remove Kubernetes resources
kubectl delete -f kubernetes/ -n kanban-system

# Destroy AWS infrastructure
cd terraform
terraform destroy -auto-approve
```

---

## 25. Future Enhancements
- Add OAuth2 Authentication (Google / GitHub login).
- Implement persistent backend API using Node.js / Python FastAPI.
- Configure Prometheus and Grafana monitoring dashboards.
- Introduce Service Mesh (Istio) for canary traffic splitting.

---

## 26. Academic Viva Quick Reference

Key questions and summary answers for faculty viva:

1. **What is DevOps?**
   - Combining development and operations via automation for rapid, high-quality releases.
2. **Why Kubernetes?**
   - Container orchestration offering self-healing, rolling updates, auto-scaling, and load balancing.
3. **What is Terraform?**
   - Infrastructure as Code tool to provision cloud resources declaratively.
4. **How does rolling update ensure zero downtime?**
   - It launches a new pod first, waits for readiness probe success, and only then terminates an old pod (`maxSurge: 1, maxUnavailable: 0`).
5. See [docs/viva.md](docs/viva.md) for all 35 viva questions and answers!
