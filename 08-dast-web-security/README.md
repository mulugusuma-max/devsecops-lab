# Test Case 08: DAST & Web Server Security Hardening (Nikto + Nginx)

## Objective
Perform Dynamic Application Security Testing (**DAST**) against a live Nginx web server using **Nikto** to identify HTTP security header gaps and information disclosures, then harden the configuration and verify remediation.

## Tool Used
- **Nikto v2.1.5** (`nikto -h http://localhost:8080`)

## Execution & Findings

| Stage | Server Banner | Security Vulnerabilities Found | Security Headers Present |
| :--- | :--- | :--- | :--- |
| **1. Default (Before)** | `nginx/1.31.10` (Version Leak) | **2** (ETag Inode Leak, Missing `X-Frame-Options`) | None |
| **2. Hardened (After)** | `nginx` (Hidden) | **0** (All findings resolved) | `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Content-Security-Policy` |

## Remediation Applied (`default.conf`)
1. **Information Disclosure:** Disabled version exposure (`server_tokens off;`) and ETag inode leakage (`etag off;`).
2. **HTTP Security Headers:** Enforced `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, and `Content-Security-Policy: default-src 'self';`.

## Result
Eliminated **100% of DAST web server misconfigurations** and verified active HTTP security headers against a live container target.
