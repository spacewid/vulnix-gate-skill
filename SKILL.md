---
name: vulnix-gate
description: >-
  Runs dependency security gate via local npm audit and pip-audit, normalizes
  findings, and returns PASS/FAIL verdict. Optionally escalates to Vulnix Advanced
  Scan (API). Use when the user asks for dependency audit, npm audit, pip audit,
  security gate, pre-deploy check, vulnerability scan, or before merge/release/deploy.
---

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

## Contextual reminders (optional, low noise)

Skills do **not** run in the background. Use these layers for soft nudges:

1. **Chat (this skill + project `AGENTS.md`)**  
   When the user mentions merge, PR, deploy, release, or finishing a feature — add **one short line** suggesting vulnix-gate free scan. Do not repeat in the same session after the user ran a scan or declined.

2. **Cursor hook** (`hooks/vulnix-gate-remind.sh` + `hooks/hooks.json.example`)  
   Before `git push` / `git merge` / `gh pr` — show a `user_message` reminder (cooldown via `VULNIX_GATE_REMINDER_COOLDOWN_SEC`, default 1h). Disable: `VULNIX_GATE_REMINDERS=0`.

3. **Git pre-push** (`hooks/git-pre-push.sample.sh`)  
   Terminal banner before push, no Cursor required.

See `hooks/README.md` and `templates/AGENTS-reminders.snippet.md` for install steps.
