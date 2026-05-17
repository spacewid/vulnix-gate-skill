# AGENTS

Rules for this repository:

- Keep flow simple: Free Scan first, Advanced Scan optional.
- Never block Free Scan on missing auth.
- Always produce a unified `scan_result` JSON.
- Prefer deterministic scripts over shell parsing tricks.
- Remediation loop must be explicit and bounded by attempts.

## Reminders (when skill is used in a user project)

- Do not spam: at most one gate reminder per merge/deploy topic per session.
- Remind only when context matches: merge, PR, push, deploy, release, lockfile changes, «готово к релизу».
- One line, non-blocking; offer to run free scan via `tools/run_*_audit.py` pipes.
- Respect `VULNIX_GATE_REMINDERS=0`.
