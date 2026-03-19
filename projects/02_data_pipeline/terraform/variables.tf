# Terraform Variables
#
# TODO: Define variables for your infrastructure
# These make your Terraform code reusable across environments

variable "project_id" {
  description = "GCP Project ID"
  type        = string
  # default   = "your-project-id"  # TODO: Set your project ID
}

variable "region" {
  description = "GCP Region"
  type        = string
  default     = "us-central1"
}

variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  default     = "dev"
}

# TODO: Add more variables as needed
# - Machine types
# - Bucket names
# - Database sizes
# - etc.
