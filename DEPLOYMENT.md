# Vital-Sync Deployment Guide

## Prerequisites
- AWS CLI configured
- Terraform >= 1.0
- Docker
- kubectl

## Step 1: Provision Infrastructure
```bash
cd terraform
terraform init
terraform apply -auto-approve
```

## Step 2: Build & Push Microservices
```bash
docker build -t telehealth-service ./services/telehealth
# Push to ECR (Elastic Container Registry)
```

## Step 3: Deploy to Kubernetes
```bash
kubectl apply -f k8s/
```

## Step 4: Verify Compliance
```bash
python scripts/verify_hipaa.py
```

## Step 5: Run Chaos Test
```bash
bash scripts/chaos_test.sh
```
