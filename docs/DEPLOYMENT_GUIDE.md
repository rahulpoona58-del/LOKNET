# LOKNET Multi-Cloud Deployment Guide

This guide covers deployment procedures for LOKNET across major cloud providers and container runtimes.

## Render Deployment

1. Set up a Web Service on Render pointing to your repository.
2. Select Docker as the environment runtime.
3. Specify the Dockerfile path (e.g., `./services/api-gateway/Dockerfile`).
4. Set required variables (`DATABASE_URL`, `REDIS_URL`, etc.).

## Railway Deployment

1. Import your LOKNET github repository to Railway.
2. Railway automatically detects monorepos and allows you to set up multiple services.
3. Configure the start command or root path context for each portal/service.
4. Set env parameters in the Railway Settings tab.

## AWS ECS/EC2 Deployment

1. Build the production docker images and push them to AWS ECR:
   ```bash
   docker build -t loknet-api-gateway -f services/api-gateway/Dockerfile .
   ```
2. Configure AWS ECS Task Definitions mapping the exposed container ports (8000, 8001, etc.).
3. Spin up an ECS Cluster backed by Fargate or EC2 instances.
4. Set up an Application Load Balancer routing traffic to the API gateway (port 8000) and Next.js frontends.

## Azure & Google Cloud (GCP) VMs

1. Install Docker and Docker Compose on the VM instance:
   ```bash
   sudo apt-get update && sudo apt-get install docker-compose -y
   ```
2. Git clone the LOKNET repository onto the VM.
3. Create a `.env` file from the env template.
4. Start the stack:
   ```bash
   docker-compose -f docker-compose.yml up -d
   ```

## DigitalOcean & Hetzner Deployments

1. Spin up a Droplet/Cloud Server running Ubuntu + Docker.
2. Secure the server by configuring standard firewalls (UFW) to only expose ports 80, 443, and 3000-3002.
3. Set up Nginx as a reverse proxy forwarding requests to Next.js portals and API Gateways.
