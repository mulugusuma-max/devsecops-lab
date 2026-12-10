# DevSecOps Shift-Left Security Lab

A hands-on DevSecOps & Cloud Security portfolio demonstrating automated vulnerability detection, remediation, host hardening, and CI/CD security gating across the Software Development Life Cycle (SDLC).

## Lab Test Cases Summary

| # | Test Case | Domain | Tools Used | Key Outcome |
| :-: | :--- | :--- | :--- | :--- |
| **01** | [Container Security Hardening](./01-container-hardening) | Container Security | Docker, Trivy | Reduced image vulnerabilities via minimal Alpine base & non-root user |
| **02** | [Secret Detection & Remediation](./02-secret-scanning) | Secret Management | Trivy (`fs`) | Detected & removed hardcoded credentials from source files |
| **03** | [Static Application Security Testing](./03-sast-semgrep) | AppSec (SAST) | Semgrep | Identified & fixed insecure Python coding patterns (Command Injection) |
| **04** | [IaC Security Scanning](./04-iac-security) | Cloud Security (IaC) | Terraform, Trivy (`config`) | Remediated AWS S3 public access & encryption misconfigurations |
| **05** | [SBOM Generation & SCA](./05-sbom-sca) | Supply Chain Security | Trivy (CycloneDX) | Eliminated **22 dependency CVEs → 0** in Python `requirements.txt` |
| **06** | [Automated CI/CD Security Pipeline](./06-cicd-pipeline) | DevSecOps Automation | GitHub Actions, Trivy, Semgrep | Built automated security gate failing builds on `CRITICAL/HIGH` findings |
| **07** | [Linux Host Hardening](./07-linux-hardening) | Host / CIS Benchmarks | Lynis, Fail2ban, Auditd | Improved Ubuntu 24.04 **Hardening Index from 58 → 67 (+9)** |
| **08** | [DAST & Web Server Hardening](./08-dast-web-security) | AppSec (DAST) | Nikto, Nginx, Docker | Resolved server version/ETag leaks & enforced HTTP security headers |

## Architecture
- **Environment:** Ubuntu 24.04 Linux VM (VMware)
- **CI/CD Automation:** `.github/workflows/devsecops-pipeline.yml` runs Trivy (Secrets, SCA, IaC) and Semgrep (SAST) automatically on every push and pull request to `main`.
