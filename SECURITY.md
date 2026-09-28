# DevOps Security Standard Operating Procedures

## 1. Credentials & Secrets Management
- **Zero Secrets in Code**: No passwords, API keys, AWS credentials, SSH private keys, or Docker Hub tokens are committed to source control.
- **Jenkins Credentials Store**: Sensitive tokens are injected into pipeline environment variables dynamically using `withCredentials()`.
- **Kubernetes Secrets**: Image pull credentials and TLS certificates are managed using native Kubernetes `Secret` resources (`regcred`).

## 2. Container Security
- **Base Image**: Uses official alpine-based image (`nginx:1.25-alpine`) to minimize attack surface.
- **Non-Root / Minimal Privileges**: Dropped Linux kernel capabilities (`ALL`), allowed only `NET_BIND_SERVICE`.
- **Read-Only Root Filesystem Readiness**: Application code mounted read-only.

## 3. Network & Infrastructure Security
- **Security Groups**: Least-privilege inbound rule access (HTTP 80, HTTPS 443).
- **Subnet Isolation**: EKS control plane isolated within private/public subnets.
- **HTTP Security Headers**: Nginx configured with `X-Frame-Options`, `X-Content-Type-Options`, `Content-Security-Policy`, and `Referrer-Policy`.

## 4. Git Hygiene
- Strict `.gitignore` policy excluding local secrets, environment files, `.tfstate`, and SSH keys.
