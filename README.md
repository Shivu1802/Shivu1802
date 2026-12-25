<img src="./assets/terminal.svg" width="100%" alt="Terminal: Shivam, DevOps and Cloud Engineer. A release log runs from tests to a healthy production, next to a destroy drill where containers come back in 14 seconds.">

I'm the sole DevOps engineer at **Altiusoft** in Gurugram, India, for an AI meeting-intelligence SaaS on Azure. I look after how it is built, released, secured and paid for.

## The pipeline I run

<img src="./assets/release.svg" width="100%" alt="Release pipeline: test, build and smoke test, Trivy scan report, publish by digest with OIDC, install on preprod, promote the same digest and lock it, then install on production. If a check fails, the previous release goes back.">

A person starts each stage. The workflows sign in to Azure with OIDC, so they need no stored cloud password.

## What I've built

<img src="./assets/promote.svg" width="100%" alt="Build once, promote the same image. Production gets the image that passed preprod. Nothing is rebuilt on the way. If a check fails, the previous release is restored.">

<img src="./assets/drill.svg" width="100%" alt="A server that can be thrown away. App data lives in managed PostgreSQL and Blob Storage. In a destroy drill, containers were back in 14 seconds. Rebuilding the whole VM takes under 30 minutes.">

<img src="./assets/cost.svg" width="100%" alt="Azure spend, read in 30 seconds. A daily email compares yesterday with the usual day and flags any resource whose cost jumps. It signs in with a managed identity, so there is no password to store.">

My work code is private. In public, I have [my-shared-library](https://github.com/Shivu1802/my-shared-library), a Jenkins shared library for Maven builds and tests, static analysis, and Docker image build, Trivy scan and push.

## Tools

| Area | What I use |
|---|---|
| Azure | VMs, Container Registry, PostgreSQL, Blob Storage, Key Vault, Managed Identity, Entra ID, Automation |
| AWS | EC2, RDS, VPC, ALB, IAM, CloudWatch, Route 53 |
| CI/CD and containers | GitHub Actions, Docker, Docker Compose, Jenkins, Trivy |
| Systems | Linux, Nginx, Bash, Python, PowerShell, TLS, DNS |

## Background

- **Now learning:** Kubernetes, preparing for the CKA exam (target: February 2027)
- **Before Altiusoft:** DevOps intern at Poetistic, on AWS staging and production
- **Certified:** Azure Fundamentals (AZ-900), Azure AI Fundamentals (AI-900)

Find me on [LinkedIn](https://linkedin.com/in/shivam-saini1802).
