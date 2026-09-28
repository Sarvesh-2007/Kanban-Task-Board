# DevOps Troubleshooting Guide

This document contains step-by-step diagnostic workflows and exact resolution commands for 18 common failure scenarios across the entire DevOps pipeline.

---

## 1. GitHub Webhook Not Triggering Jenkins
- **Symptom**: Commits pushed to GitHub repository do not start Jenkins pipeline automatically.
- **Likely Cause**: Firewall blocking inbound GitHub POST request, incorrect Webhook URL, or missing secret token.
- **Diagnostic Command**:
  ```bash
  # Check Jenkins webhook listener status
  curl -i http://<JENKINS_HOST>:8080/github-webhook/
  ```
- **Solution**: In GitHub Repository Settings -> Webhooks, set Payload URL to `http://<JENKINS_PUBLIC_IP>:8080/github-webhook/`, Content Type to `application/json`, and verify event triggers.

---

## 2. Jenkins Pipeline Syntax Error
- **Symptom**: Jenkins build fails instantly at Stage 1 with `WorkflowScript: ... unexpected token`.
- **Likely Cause**: Missing closing brace or invalid syntax inside `Jenkinsfile`.
- **Diagnostic Command**:
  ```bash
  python -m unittest tests/test_configs.py
  ```
- **Solution**: Validate `Jenkinsfile` structure locally. Ensure all stage blocks and pipeline blocks are properly closed.

---

## 3. Docker Build Fails (File Not Found)
- **Symptom**: `docker build` fails with `COPY failed: file not found in build context`.
- **Likely Cause**: Command executed from wrong directory or path excluded in `.dockerignore`.
- **Diagnostic Command**:
  ```bash
  docker build --no-cache -t test-build .
  ```
- **Solution**: Run `docker build` strictly from project root directory. Verify file paths in `.dockerignore`.

---

## 4. Docker Registry Authentication Failure
- **Symptom**: `docker push` returns `denied: requested access to the resource is denied` or `unauthorized`.
- **Likely Cause**: Missing or invalid Jenkins credentials or wrong username variable.
- **Diagnostic Command**:
  ```bash
  docker login -u <DOCKER_USERNAME>
  ```
- **Solution**: In Jenkins, add credentials under ID `docker-hub-credentials`. Ensure user account has write permissions to target repository.

---

## 5. Terraform Authentication Failure
- **Symptom**: `terraform plan` returns `No valid credential sources found for AWS Provider`.
- **Likely Cause**: AWS credentials not exported in environment or IAM user lacks permissions.
- **Diagnostic Command**:
  ```bash
  aws sts get-caller-identity
  ```
- **Solution**: Export `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` or configure AWS CLI profile via `aws configure`.

---

## 6. Terraform State Lock Failure
- **Symptom**: `terraform apply` fails with `Error acquiring the state lock`.
- **Likely Cause**: Previous Terraform process was forcefully killed while holding lock.
- **Diagnostic Command**:
  ```bash
  terraform force-unlock <LOCK_ID>
  ```
- **Solution**: Identify Lock ID from error message and run `terraform force-unlock <LOCK_ID>` after verifying no active apply is running.

---

## 7. AWS Insufficient Quota / Subnet Error
- **Symptom**: Terraform EKS creation fails with `VpcPeering / Subnet limit exceeded`.
- **Likely Cause**: Account reached maximum default VPC limit in AWS region.
- **Diagnostic Command**:
  ```bash
  aws ec2 describe-vpcs --region us-east-1
  ```
- **Solution**: Switch `aws_region` in `terraform/variables.tf` or request quota increase in AWS Service Quotas.

---

## 8. Ansible SSH Connection Refused
- **Symptom**: `ansible-playbook` fails with `UNREACHABLE! => {"changed": false, "msg": "Failed to connect to the host via ssh"}`.
- **Likely Cause**: Incorrect host IP, wrong SSH private key path, or security group blocking port 22.
- **Diagnostic Command**:
  ```bash
  ssh -i ~/.ssh/id_rsa ubuntu@<HOST_IP> -v
  ```
- **Solution**: Verify target host IP in `ansible/inventory/hosts.ini` and update SSH key permissions (`chmod 400 ~/.ssh/id_rsa`).

---

## 9. kubectl Connection Refused
- **Symptom**: `kubectl get pods` returns `The connection to the server localhost:8080 was refused`.
- **Likely Cause**: `KUBECONFIG` file missing or invalid cluster context.
- **Diagnostic Command**:
  ```bash
  kubectl cluster-info
  ```
- **Solution**: Regenerate kubeconfig: `aws eks update-kubeconfig --name kanban-eks-cluster --region us-east-1`.

---

## 10. ImagePullBackOff / ErrImagePull
- **Symptom**: Kubernetes pod status remains `ImagePullBackOff`.
- **Likely Cause**: Image tag does not exist on Docker Hub or image is private without secret.
- **Diagnostic Command**:
  ```bash
  kubectl describe pod <POD_NAME> -n kanban-system
  ```
- **Solution**: Verify image name in `kubernetes/deployment.yaml`. Create registry secret if private:
  ```bash
  kubectl create secret docker-registry regcred --docker-username=<USER> --docker-password=<PASS> -n kanban-system
  ```

---

## 11. CrashLoopBackOff
- **Symptom**: Kubernetes pod enters continuous restart loop.
- **Likely Cause**: Application process crashing on start, missing configuration files, or invalid Nginx config.
- **Diagnostic Command**:
  ```bash
  kubectl logs <POD_NAME> -n kanban-system --previous
  ```
- **Solution**: Check Nginx configuration syntax. Ensure `docker/nginx.conf` is correctly copied during image build.

---

## 12. Pending Pods (Insufficient Resources)
- **Symptom**: Pods remain in `Pending` state indefinitely.
- **Likely Cause**: Cluster node memory/CPU exhausted or no nodes match nodeSelector/resources.
- **Diagnostic Command**:
  ```bash
  kubectl describe pod <POD_NAME> -n kanban-system
  ```
- **Solution**: Lower `resources.requests` in `kubernetes/deployment.yaml` or increase node pool size in Terraform (`desired_nodes = 3`).

---

## 13. Readiness Probe Failure
- **Symptom**: Pod status shows `0/1 READY` with event `Readiness probe failed`.
- **Likely Cause**: Application health check endpoint `/healthz` returning 404 or taking too long.
- **Diagnostic Command**:
  ```bash
  kubectl exec -it <POD_NAME> -n kanban-system -- wget -qO- http://localhost/healthz
  ```
- **Solution**: Verify Nginx location block for `/healthz` in `docker/nginx.conf`.

---

## 14. Liveness Probe Failure
- **Symptom**: Kubernetes continuously kills and restarts healthy pods.
- **Likely Cause**: `initialDelaySeconds` too aggressive before Nginx finishes startup.
- **Diagnostic Command**:
  ```bash
  kubectl get events -n kanban-system --sort-by='.metadata.creationTimestamp'
  ```
- **Solution**: Increase `initialDelaySeconds` to `15` and `periodSeconds` to `10` in `kubernetes/deployment.yaml`.

---

## 15. Ingress Host Routing Not Working
- **Symptom**: Browsing `http://kanban.local` returns 404 or host not found.
- **Likely Cause**: Nginx Ingress controller not installed in cluster or DNS/hosts entry missing.
- **Diagnostic Command**:
  ```bash
  kubectl get ingress -n kanban-system
  ```
- **Solution**: Add host mapping to local `/etc/hosts` or `C:\Windows\System32\drivers\etc\hosts`:
  ```text
  <INGRESS_CONTROLLER_IP> kanban.local
  ```

---

## 16. Service Not Reachable (No Endpoints)
- **Symptom**: `kubectl get endpoints kanban-service` returns `<none>`.
- **Likely Cause**: Service label selector does not match deployment template labels.
- **Diagnostic Command**:
  ```bash
  kubectl get endpoints kanban-service -n kanban-system
  ```
- **Solution**: Ensure `spec.selector.app: kanban-task-board` in `service.yaml` exactly matches `spec.template.metadata.labels.app` in `deployment.yaml`.

---

## 17. HorizontalPodAutoscaler (HPA) Metrics Missing
- **Symptom**: `kubectl get hpa` shows `<unknown>/70%` under TARGETS.
- **Likely Cause**: Kubernetes Metrics Server not deployed in cluster.
- **Diagnostic Command**:
  ```bash
  kubectl top pods -n kanban-system
  ```
- **Solution**: Install metrics-server addon:
  ```bash
  kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
  ```

---

## 18. DNS Resolution Failures inside Cluster
- **Symptom**: Pods cannot resolve external endpoints or internal service names.
- **Likely Cause**: CoreDNS pod crash or network plugin issue.
- **Diagnostic Command**:
  ```bash
  kubectl get pods -n kube-system -l k8s-app=kube-dns
  ```
- **Solution**: Restart CoreDNS deployment: `kubectl rollout restart deployment coredns -n kube-system`.
