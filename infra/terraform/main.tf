# AWS EKS & RDS PostgreSQL Metrics Database Infrastructure Module for AI Evaluation Platform
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_db_instance" "ai_eval_db" {
  allocated_storage    = 50
  engine               = "postgres"
  engine_version       = "15.4"
  instance_class       = "db.t4g.medium"
  db_name              = "aievaldb"
  username             = "aievaluser"
  password             = "SuperSecretEvalPass2026!"
  skip_final_snapshot  = true
}
