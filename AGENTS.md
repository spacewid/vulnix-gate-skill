# AGENTS

Rules for this repository:

- Keep flow simple: Free Scan first, Advanced Scan optional.
- Never block Free Scan on missing auth.
- Always produce a unified `scan_result` JSON.
- Prefer deterministic scripts over shell parsing tricks.
- Remediation loop must be explicit and bounded by attempts.
