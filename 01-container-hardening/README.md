# Test Case 01: Container Image Vulnerability Scanning & Hardening

## Objective
Identify OS-level vulnerabilities (CVEs) in an outdated Docker container image using **Trivy**, and remediate them by migrating to a minimal base image and applying package-level hardening.

## Tools Used
- **Docker** (Containerization)
- **Trivy** (Vulnerability Scanner)

## Execution & Findings

| Stage | Target Image | Base OS | High | Critical | Total |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **1. Vulnerable (Before)** | `nginx:1.14` | Debian 9.8 (EOL) | 82 | 31 | **113** |
| **2. Base Migration** | `nginx:alpine` | Alpine 3.24.4 | 13 | 0 | **13** |
| **3. Hardened (After)** | `nginx-hardened:v1` | Alpine 3.24.4 (Patched) | 0 | 0 | **0** |

## Remediation (Dockerfile)
Migrated from EOL Debian to lightweight Alpine Linux and patched all OS packages (`busybox`, `libcrypto3`, `libssl3`, `libxml2`) during image build:

```dockerfile
FROM nginx:alpine
RUN apk update && apk upgrade --no-cache
```

## Result
Achieved a **100% reduction** in High and Critical OS-level vulnerabilities (113 → 0).
