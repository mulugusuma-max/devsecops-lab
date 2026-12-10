# Test Case 04: Infrastructure as Code (IaC) Security Scanning with Trivy

## Objective
Detect and remediate AWS cloud misconfigurations in Terraform (`main.tf`) before deployment using **Trivy IaC Misconfiguration Scanning** (`trivy config .`).

## Tool Used
- **Trivy** (`trivy config .`)

## Execution & Findings

| Stage | Target File | High | Medium | Low | Total Misconfigurations |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1. Vulnerable (Before)** | `main.tf` | 7 | 1 | 3 | **11** |
| **2. Remediated (After)** | `main.tf` | 0 | 0 | 0 | **0** |

## Remediation
1. **S3 Bucket Hardening:**
   - Changed ACL from `public-read` to `private`.
   - Added `aws_s3_bucket_public_access_block` with all 4 block flags set to `true`.
   - Enabled S3 Versioning, Server Access Logging, and KMS Encryption (`aws:kms`) with key rotation.
2. **Security Group Hardening:**
   - Restricted SSH (port 22) ingress from `0.0.0.0/0` to a single admin IP (`10.0.0.10/32`).
   - Added a descriptive audit label to the ingress rule.

## Result
Achieved a **100% reduction** in Terraform cloud misconfigurations (11 → 0) prior to infrastructure provisioning.
