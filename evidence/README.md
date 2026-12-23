# Historical evidence

The three summary files preserve the original local automation results from the user’s laboratory. The assessment report records the corresponding scanner-level finding details extracted from the original reports and the manually observed HTTP results. Raw logs are not included because they contain local machine paths and terminal formatting artifacts. No live credentials or session cookies are included.

- Baseline: 20261222-232728
- Static remediation: 20261222-233340
- Final: 20261222-234436

These historical summaries refer to the original five-check runner and two API tests. The portable package additionally checks invalid credentials and authorized access; new runs may differ as scanner databases and rules change. The package itself does not contain a deployment integration or a vulnerable live service.

Package verification: all three expanded API test methods passed against a temporary local instance of the corrected application (including missing and invalid token subtests). The full scanner runner was not rerun during packaging.
