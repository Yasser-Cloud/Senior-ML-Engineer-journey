# Terraform Infrastructure

# TODO: Define your cloud infrastructure
# 
# Learning objectives:
# 1. Create GCP/AWS resources
# 2. Use variables for configuration
# 3. Set up remote state
# 4. Follow infrastructure as code best practices
#
# Reference: DE Zoomcamp Module 1

# TODO: Configure your provider
# Example for GCP:
# provider "google" {
#   project = var.project_id
#   region  = var.region
# }

# TODO: Create storage bucket for data
# resource "google_storage_bucket" "data_bucket" {
#   name          = "${var.project_id}-data"
#   location      = var.region
#   force_destroy = true
# }

# TODO: Create BigQuery dataset
# resource "google_bigquery_dataset" "dataset" {
#   dataset_id  = "ml_pipeline"
#   location    = var.region
# }

# TODO: Create service account
# resource "google_service_account" "sa" {
#   account_id   = "ml-pipeline-sa"
#   display_name = "ML Pipeline Service Account"
# }
