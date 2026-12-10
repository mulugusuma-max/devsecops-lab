# Test Case 05: SBOM Generation & Dependency Vulnerability Scanning (SCA)

## Objective
Generate a **CycloneDX Software Bill of Materials (SBOM)** for Python application dependencies (`requirements.txt`) using **Trivy**, scan the SBOM for known CVEs, and remediate all vulnerable packages by upgrading to patched versions.

## Tool Used
- **Trivy** (`trivy fs --format cyclonedx --output sbom.json .` & `trivy sbom sbom.json`)

## Execution & Findings

| Stage | Target File | High | Medium | Low | Total Vulnerabilities |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1. Vulnerable (Before)** | `requirements.txt` | 11 | 10 | 1 | **22** |
| **2. Remediated (After)** | `requirements.txt` | 0 | 0 | 0 | **0** |

## Remediation
Upgraded all vulnerable Python dependencies in `requirements.txt` to their patched releases and regenerated the CycloneDX SBOM:
- **Flask:** `0.12.2` → `3.1.3`
- **requests:** `2.19.1` → `2.33.0`
- **urllib3:** `1.24.1` → `2.8.0`

## Result
Eliminated **100% of third-party dependency vulnerabilities** (22 CVEs → 0) and produced a clean, auditable CycloneDX SBOM (`sbom.json`).
