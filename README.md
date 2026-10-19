# DevSecOps Pipeline
By Abdul Hameed Ansari Mohammed — Site Reliability Engineer | Cloud DevOps Engineer, Atlanta, GA.
## Stack
SonarQube, Trivy, Checkov
## How it flows
Code Scan -> Image Scan -> IaC Scan -> Deploy. Failed gate stops deploy.
## Run / validate
```bash
checkov -d terraform/ ; trivy image demo-api:latest
```
## Notes
Production patterns: least-privilege IAM, pinned versions, health checks, rollback by reverting Git.
