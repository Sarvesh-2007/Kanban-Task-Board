# DevOps Academic Viva Q&A Guide

This guide contains clear, concise, beginner-friendly answers for all 35 essential viva questions for faculty evaluation.

---

### Q1: What is DevOps?
**Answer**: DevOps is a set of practices combining Software Development (Dev) and IT Operations (Ops). It aims to shorten the software development lifecycle and provide continuous delivery with high software quality through automation.

### Q2: Why did you use GitHub?
**Answer**: GitHub is a web-based Git repository hosting service used for source code version control, team collaboration, code reviews, and triggering CI/CD pipelines via webhooks.

### Q3: Why Git branching?
**Answer**: Branching allows developers to work on new features or bug fixes in isolation (`feature/*`, `develop`) without breaking stable production code on the `main` branch.

### Q4: What is Jenkins?
**Answer**: Jenkins is an open-source automation server used to automate the software build, testing, and deployment stages of the CI/CD pipeline using a `Jenkinsfile`.

### Q5: What is CI (Continuous Integration)?
**Answer**: CI is the practice of automatically building and running automated tests whenever developers commit code changes to a shared repository to catch bugs early.

### Q6: What is CD (Continuous Delivery / Deployment)?
**Answer**: CD automatically packages and releases tested code changes to staging or production environments, enabling frequent and reliable application releases.

### Q7: Why Docker?
**Answer**: Docker packages an application and its dependencies into lightweight containers, ensuring the application runs consistently across development, testing, and production environments without "works on my machine" issues.

### Q8: What is a Docker image?
**Answer**: A Docker image is an immutable, read-only template containing application source code, libraries, dependencies, and configuration required to run a container.

### Q9: What is a container?
**Answer**: A container is a runnable instance of a Docker image. It runs isolated on the host operating system kernel, using minimal system resources compared to virtual machines.

### Q10: Why Nginx?
**Answer**: Nginx is a high-performance, lightweight web server optimized for serving static HTML/CSS/JS files, handling reverse proxying, and providing SSL termination with low resource usage.

### Q11: What is Docker Hub?
**Answer**: Docker Hub is a cloud-based container registry service where developers and CI/CD pipelines can push, store, share, and pull Docker container images.

### Q12: What is Terraform?
**Answer**: Terraform is an open-source Infrastructure as Code (IaC) tool created by HashiCorp that allows engineers to safely provision cloud infrastructure using declarative configuration files.

### Q13: Why Infrastructure as Code (IaC)?
**Answer**: IaC allows infrastructure to be defined as code files, making cloud setups reproducible, version-controlled, auditable, and automated while eliminating manual human error in cloud consoles.

### Q14: What is Ansible?
**Answer**: Ansible is an agentless configuration management tool that uses YAML playbooks over SSH to install software packages, configure system settings, and manage servers automatically.

### Q15: Terraform vs Ansible?
**Answer**: 
- **Terraform**: Primarily an *infrastructure provisioning* tool (creates VPCs, subnets, EC2 instances, EKS clusters).
- **Ansible**: Primarily a *configuration management* tool (configures software inside provisioned servers, installs Docker/Kubectl).

### Q16: What is Kubernetes?
**Answer**: Kubernetes (K8s) is an open-source container orchestration platform that automates container deployment, scaling, load balancing, health monitoring, and self-healing.

### Q17: What is a Pod?
**Answer**: A Pod is the smallest deployable execution unit in Kubernetes. It encapsulates one or more co-located containers that share network storage and IP addresses.

### Q18: What is a Deployment in Kubernetes?
**Answer**: A Deployment provides declarative updates for Pods and ReplicaSets. It manages container scaling, self-healing, and zero-downtime rolling updates.

### Q19: What is a Service in Kubernetes?
**Answer**: A Service is an abstract way to expose an application running on a set of Pods as a network service with a stable IP address and DNS name inside or outside the cluster.

### Q20: What is Ingress?
**Answer**: Ingress manages external HTTP/HTTPS access to services within a Kubernetes cluster, providing host-based and path-based routing (`http://kanban.local`).

### Q21: What is HPA (Horizontal Pod Autoscaler)?
**Answer**: HPA automatically scales the number of Pod replicas in a Deployment based on observed CPU utilization or memory metrics.

### Q22: What is a Rolling Update?
**Answer**: A rolling update updates an application with zero downtime by incrementally replacing old container pods with new container pods without taking down the entire service.

### Q23: What is Self-Healing?
**Answer**: Self-healing is Kubernetes' ability to automatically restart containers that fail health checks, kill unresponsive pods, and reschedule pods if a cluster node fails.

### Q24: Why use LocalStorage?
**Answer**: LocalStorage stores data locally within the user's web browser across sessions without requiring a database server or network overhead.

### Q25: Why doesn't the application need a backend database?
**Answer**: The Kanban board is a lightweight client-side SPA (Single Page Application) that manages task state directly in the browser's persistent LocalStorage API.

### Q26: What happens when a pod crashes?
**Answer**: The Kubernetes kubelet detects container exit or liveness probe failure and automatically restarts the container according to the Deployment's restart policy.

### Q27: What happens when Jenkins receives a GitHub webhook?
**Answer**: Jenkins automatically triggers the pipeline specified in `Jenkinsfile`, checking out the latest commit, running unit tests, building Docker images, and deploying to Kubernetes.

### Q28: How does Jenkins build the Docker image?
**Answer**: Jenkins executes `docker build -t <IMAGE>:<TAG> .` using the host's Docker daemon during Stage 4 of the pipeline.

### Q29: How does Kubernetes get the Docker image?
**Answer**: The Kubernetes node's container runtime pulls the published image tag from Docker Hub when launching new pods defined in `deployment.yaml`.

### Q30: How does Terraform create infrastructure?
**Answer**: Terraform parses `.tf` files, checks existing state (`terraform.tfstate`), calculates a diff plan, and executes calls to AWS APIs to provision resources.

### Q31: How does Ansible configure servers?
**Answer**: Ansible connects to target hosts over SSH, copies compiled Python modules, executes tasks specified in playbooks/roles, and reports idempotent state changes.

### Q32: What happens during a new application release?
**Answer**: 
1. Developer pushes new code.
2. Jenkins builds tag `v2` image and pushes to registry.
3. Jenkins updates `deployment.yaml` with tag `v2` and runs `kubectl apply`.
4. Kubernetes performs a rolling update, spinning up `v2` pods and terminating `v1` pods once ready.

### Q33: How can you rollback a deployment in Kubernetes?
**Answer**: By running `kubectl rollout undo deployment/kanban-task-board -n kanban-system`, Kubernetes instantly reverts to the previous ReplicaSet revision.

### Q34: How can you scale the application manually and automatically?
**Answer**: 
- **Manual**: `kubectl scale deployment kanban-task-board --replicas=5 -n kanban-system`.
- **Automatic**: HPA increases replicas up to 10 when CPU utilization exceeds 70%.

### Q35: How are secrets and credentials protected in this project?
**Answer**: Credentials are never hard-coded in source files. Jenkins uses encrypted Credentials Store (`withCredentials`), Kubernetes uses `Secrets`, Terraform uses environment variables, and `.gitignore` prevents secret leaks.
