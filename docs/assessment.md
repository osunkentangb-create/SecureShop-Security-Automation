# SecureShop Security Assessment Report

**Assessment date:** 22 December 2026 (Brazil local time)  
**Scope:** local SecureShop training API, 127.0.0.1:8005, and its controlled static source fixtures.  
**Assessment type:** automated SCA, targeted SAST, secret scanning, passive DAST and manual/API regression testing.  
**Final gate:** allowed for the documented local test configuration.

## Executive summary

The initial scan deliberately exercised dependency, source code, and secret-detection rules against synthetic fixtures and revealed missing access enforcement on the administrative API. Five of five checks required review and the simulated release was blocked. Following static corrections, the API remained blocked until access enforcement was implemented. The final run passed all five configured checks. Manual testing confirmed both permitted administrative access with the disposable demo credential and denied access without it.

## Findings and remediation

| ID | Finding / observed location | Original evidence | Correction and verification |
|---|---|---|---|
| SS-01 | Outdated dependency declaration, requirements.txt | Requests 2.31.0; Trivy detected three unique medium-rated CVEs; pip-audit reported six rows with three repeated IDs | Declared 2.34.2; both dependency scans passed in the final run. Not installed or invoked in the lab API. |
| SS-02 | Unsafe code pattern, legacy.py | One targeted Semgrep match for eval(expression) | Replaced with numeric addition; targeted scan passed. Helper was not executed by API. |
| SS-03 | Synthetic exposed key, config.py | Gitleaks detected one github-pat pattern; Trivy rated it Critical by token pattern | Replaced static value with environment variable lookup; both scans passed. Token was fictional, not a real compromise. |
| SS-04 | Broken access control, GET /api/admin | Returned HTTP 200 and fictional admin data without credentials; original automated authorization test failed | Server-side demo bearer token check; unauthenticated request returned 401 and authorized request returned 200. Final original API regression tests passed. |
| SS-05 | HTTP response hardening | ZAP baseline showed server version disclosure and missing X-Content-Type-Options; initial list also showed HSTS missing | Server banner made generic; nosniff, anti-framing and CSP added. Corrected headers independently observed. HSTS not enforced on loopback HTTP; use appropriately configured HTTPS and HSTS for deployment. |

The three CVEs in SS-01 were CVE-2024-35195, CVE-2024-47081, and CVE-2026-25645. The historical Trivy report identifies fixed versions 2.32.0, 2.32.4, and 2.33.0 respectively. They relate to certificate verification, possible credential disclosure, and insecure temporary-file reuse under specific usage conditions. Source-level reachability and exploitation were not established. Scanner badges are not equivalent to application-specific CVSS scoring.

## Verification matrix

| Verification | Baseline | Static remediation | Final |
|---|---|---|---|
| pip-audit | Review required | Pass | Pass |
| Semgrep | Review required | Pass | Pass |
| Gitleaks | Review required | Pass | Pass |
| Trivy | Review required | Pass | Pass |
| API tests | Review required | Review required | Pass |
| Gate | Blocked | Blocked | Allowed |

Original run IDs (local timestamps): 20261222-232728, 20261222-233340, and 20261222-234436. The original final API run recorded two passing tests. A separate curl request verified authorization with a lab token and returned HTTP 200 plus security headers. The final ZAP History screenshot showed local GET requests to root and products returning 200 and the admin endpoint returning 401, with no highest alert displayed on these rows. An independent final Alerts-tab screenshot was not supplied, so zero total ZAP alerts is not claimed.

## Recommendations

Use an actual maintained framework, well-established authentication and authorization, short-lived credentials, HTTPS, monitoring, rate limits, comprehensive secure configuration and expanded integration tests before real deployment. Establish a risk-based release policy, validate findings manually, and track exceptions and unresolved issues. Re-scan on relevant dependency or code changes.

## Boundaries

Historical evidence describes this deliberately simplified local laboratory only. No real customer records, passwords, payments or live third-party authorization were used. The automated gate does not certify security; static analysis was targeted and manual DAST coverage was limited. Trivy skipped license detection when Python site-packages was not found. The corrected source and portable automation are included for reproducibility.

## References

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP ZAP: https://www.zaproxy.org/
- Trivy finding reference CVE-2024-35195: https://avd.aquasec.com/nvd/cve-2024-35195
- Trivy finding reference CVE-2024-47081: https://avd.aquasec.com/nvd/cve-2024-47081
- Trivy finding reference CVE-2026-25645: https://avd.aquasec.com/nvd/cve-2026-25645
