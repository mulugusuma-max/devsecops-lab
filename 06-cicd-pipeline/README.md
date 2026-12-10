# Test Case 06: Automated DevSecOps CI/CD Security Pipeline (GitHub Actions)

## Objective
Automate Shift-Left security scanning by integrating **Trivy** (Secrets, Dependencies, IaC) and **Semgrep** (SAST) into a **GitHub Actions CI/CD pipeline** that acts as an automated security gate on every push and pull request.

## Workflow File
- `.github/workflows/devsecops-pipeline.yml`

## Automated Security Gates Configured

| Stage | Tool | Scope | Failure Policy (Gate) |
| :--- | :--- | :--- | :--- |
| **1. Secret & SCA Scan** | Trivy (`fs`) | Full repository (`vuln,secret`) | Fails build on `CRITICAL,HIGH` (`exit-code: 1`) |
| **2. IaC Misconfig Scan** | Trivy (`config`) | `./04-iac-security` (Terraform) | Fails build on `CRITICAL,HIGH` (`exit-code: 1`) |
| **3. SAST Code Scan** | Semgrep | Full repository (`p/security-audit`) | Flags blocking insecure coding patterns |

## Result
Transitioned manual terminal security checks into a **continuous, automated DevSecOps pipeline**, ensuring vulnerable code, leaked secrets, or misconfigured cloud infrastructure cannot be merged into the `main` branch.
