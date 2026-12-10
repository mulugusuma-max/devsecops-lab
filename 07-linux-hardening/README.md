# Test Case 07: Linux Host Security Auditing & Hardening (CIS Benchmarks)

## Objective
Perform a baseline security audit of an Ubuntu 24.04 Linux host using **Lynis**, remediate high-impact CIS Benchmark gaps, and verify measurable security posture improvement.

## Tool Used
- **Lynis 3.0.9** (`sudo lynis audit system --quick`)

## Execution & Findings

| Stage | Hardening Index | Tests Performed | Proof File |
| :--- | :---: | :---: | :--- |
| **1. Baseline (Before)** | **58 / 100** | 269 | `before-audit.txt` |
| **2. Hardened (After)** | **67 / 100** (+9) | 273 | `after-audit.txt` |

## Remediation Applied
1. **SSH Hardening (`SSH-7408`):** Added `/etc/ssh/sshd_config.d/99-hardening.conf` setting `MaxAuthTries 3`, `MaxSessions 2`, `LogLevel VERBOSE`, `X11Forwarding no`, `AllowTcpForwarding no`, `AllowAgentForwarding no`, `ClientAliveCountMax 2`, and `TCPKeepAlive no`.
2. **Intrusion Prevention & Auditing (`DEB-0880`, `ACCT-9628`, `DEB-0280`, `PKGS-7370`):** Installed and enabled `fail2ban`, `auditd`, `libpam-tmpdir`, and `debsums`.
3. **File & Directory Permissions (`FILE-7524`):** Restricted `/etc/crontab` and `/etc/ssh/sshd_config` to `600`, and `/etc/cron.*` directories to `700`.
4. **Access Control Defaults (`AUTH-9328`):** Tightened default `UMASK` in `/etc/login.defs` to `027`.
5. **Legal Warning Banners (`BANN-7126/7130`):** Configured unauthorized access notices in `/etc/issue` and `/etc/issue.net`.

## Result
Improved the Linux host **Lynis Hardening Index from 58 to 67 (+9 points)** while maintaining full service and SSH availability.
