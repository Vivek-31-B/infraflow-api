variable "aws_region" {
  description = "AWS region used for deployment"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name used in AWS resource naming"
  type        = string
  default     = "infraflow"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "development"
}

variable "report_bucket_name" {
  description = "Globally unique S3 bucket name for generated reports"
  type        = string
}

variable "ami_id" {
  description = "AMI used for the API EC2 instance"
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Existing EC2 key pair name"
  type        = string
}

variable "allowed_cidr_blocks" {
  description = "CIDR ranges allowed to access the API"
  type        = list(string)
  default     = ["0.0.0.0/0"]
}
