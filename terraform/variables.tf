variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "cluster_name" {
  description = "EKS cluster name"
  type        = string
  default     = "netflix-eks-cluster"
}

variable "cluster_version" {
  description = "EKS Kubernetes version"
  type        = string
  default     = "1.35"
}

variable "instance_type" {
  description = "Worker node EC2 instance type"
  type        = string
  default     = "t3.medium"
}

variable "ecr_repository_name" {
  description = "ECR repository"
  type        = string
  default     = "netflix-clone"
}