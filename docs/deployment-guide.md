# Deployment Guide: AI Evaluation Platform

This guide covers local development setup, Docker deployment, Helm installation, and Terraform provisioning for the AI Evaluation Platform.

## 1. Local Development Setup

```bash
# Clone repository
git clone https://github.com/Devopstrio/-AI-Evaluation-Platform.git
cd -AI-Evaluation-Platform

# Create Python virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run pytest test suite
python -m pytest -v tests/

# Launch API Gateway Server
uvicorn eval_platform.api.server:app --reload --host 0.0.0.0 --port 8000
```

## 2. Docker Container Deployment

```bash
# Build and run API server stack
docker-compose up -d --build

# Verify server health status
curl http://localhost:8000/healthz
```

## 3. Deployment via Helm & Terraform

```bash
# Deploy to Kubernetes Cluster via Helm
helm upgrade --install ai-eval-platform infra/helm/ai-eval-platform \
  --namespace eval-mesh \
  --create-namespace

# Provision PostgreSQL Database via Terraform
cd infra/terraform
terraform init && terraform apply -auto-approve
```
