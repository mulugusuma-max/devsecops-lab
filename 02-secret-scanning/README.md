# Test Case 02: Shift-Left Secret Detection in Source Code

## Objective
Detect accidentally hardcoded credentials (AWS Access Keys and GitHub Personal Access Tokens) in source code using **Trivy Filesystem Secret Scanning**, and remediate them by migrating to environment variables.

## Tool Used
- **Trivy** (`trivy fs --scanners secret .`)

## Execution & Findings

| Stage | Target File | Findings | Severity |
| :--- | :--- | :---: | :---: |
| **1. Vulnerable (Before)** | `app.py` | 2 (AWS Access Key ID, GitHub PAT) | **CRITICAL** |
| **2. Remediated (After)** | `app.py` | 0 (No issues detected) | **Clean** |

## Remediation
Removed hardcoded secrets from `app.py` and replaced them with secure runtime lookups using `os.getenv()`:

```python
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
```

## Result
Eliminated **100% of hardcoded secret exposures** (2 CRITICAL → 0) before code commit.
