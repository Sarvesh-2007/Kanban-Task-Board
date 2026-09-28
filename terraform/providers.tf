provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "Kanban-Task-Board"
      ManagedBy   = "Terraform"
      Environment = var.environment
    }
  }
}
