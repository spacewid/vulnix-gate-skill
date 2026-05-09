# Vulnix Gate Skill (Base)

## Purpose

Run a security gate in two levels:

1. Free local scan (no auth required)
2. Optional Advanced Scan (requires auth/API)

## Inputs

- Project directory
- Ecosystem hints (optional)
- Policy profile (optional)

## Steps

1. Detect ecosystem:
   - npm: `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`
   - python: `requirements.txt`, `pyproject.toml`, `poetry.lock`
2. Run free scan tools:
   - npm -> `tools/run_npm_audit.py`
   - python -> `tools/run_pip_audit.py`
3. Normalize outputs:
   - `tools/normalize_findings.py`
4. Compute gate verdict:
   - `tools/gate_decision.py`
5. If user requests Advanced Scan OR blocking findings exist:
   - delegate to sub-skill `skills/advanced-scan/SKILL.md`
6. If remediation allowed:
   - run bounded loop via `tools/remediate_loop.py`

## Output

Always return one JSON object using `schemas/scan_result.schema.json`.
