# System Architecture & DevOps Pipeline

## Architectural Overview

The **Kanban Task Board** DevOps project automates the full software delivery lifecycle from source control to cloud production infrastructure.

```mermaid
graph TD
    Developer([Developer]) -->|Git Push / Pull Request| GitHub[GitHub Repository]
    GitHub -->|Webhook Trigger| Jenkins[Jenkins CI/CD Server]
    
    subgraph Jenkins Pipeline
        Checkout[1. Checkout SCM] --> Validate[2. Validate Configs]
        Validate --> Test[3. Automated App Tests]
        Test --> Build[4. Docker Build Image]
        Build --> Push[5. Docker Push to Registry]
        Push --> TF[6. Terraform Validate/Plan]
        TF --> Ansible[7. Ansible Server Config]
        Ansible --> Deploy[8. K8s Manifest Rollout]
        Deploy --> Smoke[9. Rollout Verification & Smoke Test]
    end

    Push --> DockerHub[(Docker Registry / Hub)]
    
    subgraph Cloud Infrastructure - AWS / Kubernetes
        EKS[AWS EKS Cluster / Kubernetes]
        Ingress[Kubernetes Ingress Controller]
        Service[ClusterIP Service]
        Pod1[Kanban Pod 1 - Nginx]
        Pod2[Kanban Pod 2 - Nginx]
        HPA[Horizontal Pod Autoscaler]
        
        Ingress --> Service
        Service --> Pod1
        Service --> Pod2
        HPA -.->|Monitor CPU| Pod1
        HPA -.->|Monitor CPU| Pod2
    end

    Deploy -->|kubectl apply| EKS
    DockerHub -->|Pull Image| Pod1
    DockerHub -->|Pull Image| Pod2
    User([End User / Browser]) -->|HTTP Traffic| Ingress
```

---

## Detailed Pipeline Component Breakdown

### 1. Source Control Management (GitHub)
- **Repository Strategy**: Multi-branch workflow (`main`, `develop`, `feature/*`, `bugfix/*`).
- **Webhook Integration**: Automates instant pipeline triggers upon code commits or PR merges into targeted branches.

### 2. Continuous Integration & Delivery (Jenkins)
- **Jenkinsfile**: Fully declarative pipeline using modular stages.
- **Security & Secret Protection**: Uses `withCredentials` binding for Docker Hub tokens, AWS IAM keys, and Kubernetes kubeconfig files. No plain-text credentials exist in code.

### 3. Containerization & Registry (Docker & Docker Hub)
- **Base Image**: High-performance `nginx:1.25-alpine` web server container.
- **Custom Configuration**: Integrated Gzip compression, static asset caching headers, security headers (X-Frame-Options, CSP, etc.), and `/healthz` healthcheck route.
- **Tagging Strategy**: `${BUILD_NUMBER}-${GIT_COMMIT_SHORT}` alongside `latest` tags.

### 4. Infrastructure as Code (Terraform)
- **Cloud Provider**: Amazon Web Services (AWS).
- **Resources Provisioned**:
  - Virtual Private Cloud (VPC) across multiple Availability Zones.
  - Public Subnets with Internet Gateway and Route Tables.
  - IAM Roles for Cluster and Worker Nodes.
  - Managed Amazon Elastic Kubernetes Service (EKS) Cluster & EKS Node Group.

### 5. Configuration Management (Ansible)
- **Role Architecture**: Reusable playbooks structured into `docker`, `kubernetes`, and `application` roles.
- **Idempotent Operations**: Configures Docker daemon, installs `kubectl`, sets up directory boundaries, and verifies cluster readiness.

### 6. Container Orchestration (Kubernetes)
- **Deployment**: Zero-downtime rolling update configuration (`maxUnavailable: 0`, `maxSurge: 1`).
- **High Availability**: 2+ active pod replicas with anti-affinity awareness.
- **Self-Healing**: Integrated `startupProbe`, `readinessProbe`, and `livenessProbe` monitoring container health on `/healthz`.
- **Ingress & Networking**: ClusterIP Service mapped through Nginx Ingress Controller for domain routing (`kanban.local`).
- **Autoscaling**: `HorizontalPodAutoscaler` (HPA) automatically scales pods based on metric thresholds.
