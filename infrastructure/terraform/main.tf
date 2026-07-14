# Terraform Multi-Cloud Infrastructure Definition

# ==========================================
# 1. AWS PROVIDER & EKS PROVISIONING
# ==========================================
provider "aws" {
  region = "ap-south-1" # Mumbai region
}

resource "aws_vpc" "loknet_vpc" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  tags = {
    Name = "loknet-vpc"
  }
}

resource "aws_eks_cluster" "loknet_eks" {
  name     = "loknet-eks-cluster"
  role_arn = "arn:aws:iam::123456789012:role/EKSClusterRole"

  vpc_config {
    subnet_ids = ["subnet-123456", "subnet-789012"]
  }
}

# ==========================================
# 2. GCP PROVIDER & GKE PROVISIONING
# ==========================================
provider "google" {
  project = "loknet-project"
  region  = "asia-south1"
}

resource "google_container_cluster" "loknet_gke" {
  name     = "loknet-gke-cluster"
  location = "asia-south1-a"

  initial_node_count = 3

  node_config {
    machine_type = "e2-standard-4"
    oauth_scopes = [
      "https://www.googleapis.com/auth/cloud-platform"
    ]
  }
}

# ==========================================
# 3. AZURE PROVIDER & AKS PROVISIONING
# ==========================================
provider "azurerm" {
  features {}
}

resource "azurerm_resource_group" "loknet_rg" {
  name     = "loknet-rg"
  location = "Central India"
}

resource "azurerm_kubernetes_cluster" "loknet_aks" {
  name                = "loknet-aks-cluster"
  location            = azurerm_resource_group.loknet_rg.location
  resource_group_name = azurerm_resource_group.loknet_rg.name
  dns_prefix          = "loknetaks"

  default_node_pool {
    name       = "default"
    node_count = 3
    vm_size    = "Standard_D4s_v5"
  }

  identity {
    type = "SystemAssigned"
  }
}
