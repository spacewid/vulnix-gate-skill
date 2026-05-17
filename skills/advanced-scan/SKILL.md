---
name: vulnix-gate-advanced-scan
description: >-
  Runs authenticated Vulnix Advanced Scan through the evaluate API after free
  local audit, or when the user requests deep/policy scan. Use when blocking
  findings need backend verification, Vulnix API is configured, or user says
  advanced scan, vulnix evaluate, or security-gate API.
---

# Vulnix Gate Skill (Advanced Scan)

## Purpose

Run authenticated deep scan through Vulnix API, while staying compatible with base skill outputs.

## Preconditions

- Base free scan is already done, OR user explicitly asked for advanced only.
- Auth is available via token/env/config, or can be requested interactively.

## Steps

1. Validate auth with `tools/auth_login.py`.
2. Run API scan using `tools/run_advanced_scan.py`.
3. Normalize/merge with free scan format (`tools/normalize_findings.py`).
4. Recompute verdict via `tools/gate_decision.py`.
5. Return unified `scan_result` JSON.

## Failure policy

- If auth/API fails, return graceful downgrade marker:
  - `advanced.status = "unavailable"`
  - keep free scan verdict and findings.
