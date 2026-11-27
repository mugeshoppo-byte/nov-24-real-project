# CloudOps-Nexus

End-to-end Cloud & DevOps engineering project demonstrating modular application architecture, structured logging, containerization, Kubernetes orchestration, Infrastructure as Code (IaC), and CI/CD automation.

## Project Architecture

```text
nov-24-real-project/
├── .github/workflows/ci-cd.yml   # Automated CI/CD pipeline
├── app/main.py                   # Python CLI CRUD app with file logging
├── database/schema.sql           # SQLite relational schema
├── docker/Dockerfile             # Container image definition
├── k8s/
│   ├── deployment.yaml           # Kubernetes Deployment (2 replicas)
│   └── service.yaml              # Kubernetes NodePort Service (port 30080)
├── logs/app.log                  # Runtime application logs
└── terraform/main.tf             # AWS VPC, Subnet, SG, EC2, and S3 IaC

