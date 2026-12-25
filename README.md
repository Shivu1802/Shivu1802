# Hi, I'm Shivam Saini 👋

**DevOps & Cloud Engineer at Altiusoft** · Gurugram, India

I'm the sole DevOps engineer for an AI meeting-intelligence SaaS on Azure. I look after how it is built, released, secured and paid for.

## What I work on

- **CI/CD:** GitHub Actions pipelines that run Python, PostgreSQL and TypeScript checks, smoke-test the release images, and deploy with health checks. Images are tagged by commit SHA, so a rollback is a redeploy of the previous SHA, not a rebuild.
- **Recoverable infrastructure:** application state lives in managed PostgreSQL and Blob Storage, so the VM is disposable. In a destroy drill the containers recovered in 14 seconds; a full VM rebuild takes under 30 minutes.
- **Pipeline security:** OIDC sign-in to Azure from the image pipeline, pinned SSH host keys for deploys, actions pinned by commit, and Trivy image scan reports.
- **Cloud cost:** a daily Azure cost email, built on an Automation runbook with managed identity, that flags unusual spend.

Before this I was a DevOps intern at Poetistic, working on AWS staging and production (EC2, RDS, VPC, ALB, IAM).

## Tools

| Area | What I use |
|---|---|
| Azure | VMs, Container Registry, PostgreSQL, Blob Storage, Key Vault, Managed Identity, Entra ID, Automation |
| AWS | EC2, RDS, VPC, ALB, IAM, CloudWatch, Route 53 |
| CI/CD and containers | GitHub Actions, Docker, Docker Compose, Jenkins, Trivy |
| Systems | Linux, Nginx, Bash, Python, PowerShell, TLS, DNS |

## Currently learning

Kubernetes, preparing for the **CKA** exam (target: February 2027).

## Public work

My work code is private. Here is a personal project:

- [my-shared-library](https://github.com/Shivu1802/my-shared-library): Jenkins shared library with reusable steps for Maven builds and tests, static code analysis, and Docker image build, Trivy scan and push.

## Certifications

Microsoft Certified: Azure Fundamentals (AZ-900) · Azure AI Fundamentals (AI-900)

## Contact

[LinkedIn](https://linkedin.com/in/shivam-saini1802)
