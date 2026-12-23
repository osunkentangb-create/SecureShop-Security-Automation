import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "app"
PYTHON = Path(sys.executable)
SEMGREP = PYTHON.parent / ("semgrep.exe" if os.name == "nt" else "semgrep")
REPORTS = ROOT / "reports" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
REPORTS.mkdir(parents=True)

checks = {
    "pip-audit": [PYTHON, "-m", "pip_audit", "-r", PROJECT / "requirements.txt"],
    "semgrep": [SEMGREP, "scan", "--lang", "python", "--pattern", "eval(...)", "--metrics=off", "--error", PROJECT],
    "gitleaks": ["gitleaks", "dir", PROJECT, "--verbose", "--redact", "--no-color"],
    "trivy": ["trivy", "fs", "--scanners", "vuln,secret", "--exit-code", "1", PROJECT],
    "api-tests": [PYTHON, ROOT / "tests" / "test_shop.py"],
}

results = {}
for name, command in checks.items():
    print(f"Running {name}...", flush=True)
    try:
        result = subprocess.run([str(part) for part in command], capture_output=True,
                                text=True, encoding="utf-8", errors="replace", timeout=300)
        output = result.stdout + "\n" + result.stderr
        status = "PASS" if result.returncode == 0 else "REVIEW REQUIRED"
        results[name] = {"status": status, "returncode": result.returncode}
    except (OSError, subprocess.TimeoutExpired) as exc:
        output = str(exc)
        results[name] = {"status": "ERROR", "returncode": None}
    (REPORTS / f"{name}.txt").write_text(output, encoding="utf-8")
    print(f"{name}: {results[name]['status']}")

allowed = all(result["status"] == "PASS" for result in results.values())
decision = "RELEASE ALLOWED" if allowed else "RELEASE BLOCKED"
summary = [f"{name}: {result['status']}" for name, result in results.items()]
summary.append(f"SECURITY GATE: {decision}")
(REPORTS / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
(REPORTS / "summary.json").write_text(json.dumps({"checks": results, "decision": decision}, indent=2), encoding="utf-8")
print(f"SECURITY GATE: {decision}\nReports saved in: {REPORTS}")
raise SystemExit(0 if allowed else 1)
