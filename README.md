# SecureShop — Automated Application Security Assessment

A hands-on portfolio project demonstrating application security assessment, QA automation, remediation, and a simulated release gate. The application is a small, loopback-only Python shop API using fictional data.

## Results

| Check | Initial baseline | After static remediation | Final retest |
|---|---|---|---|
| pip-audit | Review required | Pass | Pass |
| Semgrep (targeted rule) | Review required | Pass | Pass |
| Gitleaks | Review required | Pass | Pass |
| Trivy | Review required | Pass | Pass |
| Automated API tests | Review required | Review required | Pass |
| Release gate | Blocked | Blocked | Allowed |

The assessment found three unique known dependency vulnerabilities, one artificial exposed token, one unsafe code-pattern match, and one manually confirmed missing authorization check. The first three categories used controlled training fixtures, not live customer data or installed vulnerable software. ZAP also identified response-header hardening opportunities.

## Project structure

    app/                    Corrected laboratory API and fixtures
    tests/test_shop.py       API regression tests
    run_audit.py             Local automated scanner runner and security gate
    docs/assessment.md       Professional assessment report
    evidence/               Original summary files and contextual evidence
    .gitignore              Excludes local environments, reports and secrets

## Reproduce locally (Windows PowerShell)

Run only against the included local application. Python 3 is needed. Install Gitleaks and Trivy separately using their official distributions, and make sure their commands are on PATH.

Create an isolated tool environment:

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install pip-audit semgrep

Start SecureShop from the repository root in a dedicated PowerShell window. Use a disposable demonstration token; never commit genuine credentials.

    $env:SECURESHOP_ADMIN_TOKEN = "DEMO-ADMIN-LOCAL-ONLY"
    python .\app\app.py

In a second PowerShell window:

    $env:SECURESHOP_ADMIN_TOKEN = "DEMO-ADMIN-LOCAL-ONLY"
    .\.venv\Scripts\python.exe .\tests\test_shop.py
    .\.venv\Scripts\python.exe .\run_audit.py

The API listens exclusively on 127.0.0.1:8005. The runner writes individual scanner logs and aggregate TXT/JSON results to a timestamped reports folder. Exit 0 means all configured checks passed; exit 1 requires review. Review the individual results before drawing conclusions.

The dependency declaration is an SCA training fixture. The API uses the Python standard library and does not import Requests; the vulnerable historical declaration was audited without being installed.

For optional dynamic testing, open ZAP in Safe Mode and manually explore the local root, public products endpoint and protected admin endpoint. Keep tests restricted to the loopback URL. Stop the server with Ctrl+C when finished.

## Tools used in the original exercise

pip-audit 2.10.1; Semgrep 1.190.0; Gitleaks 8.30.1; Trivy 0.77.0; ZAP 2.17.1; Python 3.14.7. Versions may change when reproducing, and vulnerability databases are updated over time.

## Scope and limitations

This is a beginner-to-foundational security portfolio demonstration, not a production-ready application, comprehensive penetration test, certification, or guarantee of security. The automated gate is local and not connected to a deployment system. Semgrep uses a targeted eval() pattern; ZAP is manual and is not part of the five-check gate. HTTP is loopback-only, not production HTTPS. The demo token is simplified authentication and not a complete identity or role management implementation. The original reports are retained as historical evidence, while the packaged runner is a portable adaptation and the test suite includes additional cases beyond the original two. No real third-party application was tested as part of this project.
