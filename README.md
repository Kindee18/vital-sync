# Vital-Sync: High-Availability Telehealth Infrastructure

## Overview
Vital-Sync is a cloud-native infrastructure solution designed to provide a highly available, scalable, and secure environment for virtual care platforms. It specifically addresses the reliability and scaling challenges faced by telehealth providers like SimpliFed.

## Problem Solved
- **Service Reliability:** Prevents session drops during peak hours through automated scaling and self-healing.
- **HIPAA Compliance:** Ensures data security and auditability using automated governance checks.
- **Scaling:** Handles fluctuating loads of concurrent video sessions using Kubernetes Horizontal Pod Autoscaling (HPA).

## Architecture
- **EKS (Elastic Kubernetes Service):** Orchestrates microservices with multi-AZ availability.
- **Terraform:** Manages AWS infrastructure as code.
- **FastAPI:** Powers the telehealth and scheduling microservices.
- **Prometheus/Grafana:** Provides deep observability into system health.

## Project Structure
- `terraform/`: Infrastructure code for VPC, EKS, and RDS.
- `services/`: Mock telehealth and scheduling microservices.
- `k8s/`: Kubernetes manifests for deployment, services, and HPA.
- `scripts/`: Automation scripts for deployment and compliance verification.

## Testing & Validation
1. **HIPAA Compliance Check:** `python scripts/verify_hipaa.py`
2. **Self-Healing Test:** `bash scripts/chaos_test.sh`
3. **Load Simulation:** `python scripts/load_test.py`
