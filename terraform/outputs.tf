output "vpc_id" {
  description = "The ID of the VPC"
  value       = aws_vpc.kanban_vpc.id
}

output "subnet_ids" {
  description = "IDs of the public subnets"
  value       = [aws_subnet.public_1.id, aws_subnet.public_2.id]
}

output "cluster_name" {
  description = "Kubernetes Cluster Name"
  value       = aws_eks_cluster.kanban_eks.name
}

output "cluster_endpoint" {
  description = "Endpoint for EKS Kubernetes API server"
  value       = aws_eks_cluster.kanban_eks.endpoint
}

output "configure_kubectl_command" {
  description = "Command to update kubeconfig for local access"
  value       = "aws eks update-kubeconfig --name ${aws_eks_cluster.kanban_eks.name} --region ${var.aws_region}"
}
