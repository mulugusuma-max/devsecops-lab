# Test Case 03: Static Application Security Testing (SAST) with Semgrep

## Objective
Perform Static Application Security Testing (SAST) on Python source code using **Semgrep** to identify insecure coding patterns (OS Command Injection and SQL Injection) and remediate them before deployment.

## Tool Used
- **Semgrep** (`semgrep scan --config p/security-audit vuln_app.py`)

## Execution & Findings

| Stage | Target File | Findings | Severity / Status |
| :--- | :--- | :---: | :---: |
| **1. Vulnerable (Before)** | `vuln_app.py` | 1 (`subprocess-shell-true`) | **Blocking** |
| **2. Remediated (After)** | `vuln_app.py` | 0 | **Clean** |

## Remediation
1. **OS Command Injection Fix:** Replaced `subprocess.call("ping -c 1 " + host, shell=True)` with a safe argument list and `shell=False`:
   ```python
   subprocess.call(["ping", "-c", "1", host], shell=False)
   ```
2. **SQL Injection Fix (Defense-in-Depth):** Replaced string concatenation in the SQLite query with a parameterized query (`?`):
   ```python
   cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
   ```

## Result
Eliminated **100% of blocking SAST findings** (1 Blocking → 0) across 79 security rules.
