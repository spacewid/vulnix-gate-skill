# vulnix-gate-skill

Skill-first security gate for coding agents.

## Goal

- Run free local checks first (`npm audit`, `pip-audit`)
- Normalize findings to one schema
- Optionally upgrade to Advanced Scan via API auth
- Support remediation loop (fix -> test -> re-scan)

## Structure

- `SKILL.md` - base orchestration skill
- `skills/advanced-scan/SKILL.md` - advanced flow
- `tools/` - helper scripts
- `schemas/` - unified JSON contracts
- `examples/` - sample payloads
- `hooks/` - Cursor + git reminder templates (optional)
- `templates/AGENTS-reminders.snippet.md` - paste into project AGENTS.md

## Tools (quick pipe)

Free scan (npm):

```bash
python3 tools/run_npm_audit.py /path/to/project | python3 tools/normalize_findings.py | python3 tools/gate_decision.py
```

Free scan (Python):

```bash
python3 tools/run_pip_audit.py /path/to/project | python3 tools/normalize_findings.py | python3 tools/gate_decision.py
```

If `pip-audit` is not installed globally, the script creates `~/.cache/vulnix-gate-skill/pip-audit-venv` (or `$XDG_CACHE_HOME/vulnix-gate-skill/`) and installs `pip-audit` there once. Offline bootstrap will fail until network is available. Opt out: `VULNIX_SKIP_PIP_BOOTSTRAP=1`.

Advanced scan (needs env):

- `VULNIX_EVALUATE_URL` — full POST URL **or** `VULNIX_API_BASE` + default path `/api/security-gate/v1/scans/evaluate`
- `VULNIX_API_TOKEN` — optional Bearer token if your gateway requires auth

```bash
python3 tools/auth_login.py
echo '{"project":{"name":"x","stage":"verify"},"inventory":{"ecosystems":["npm"],"packages":[]},"policy":{}}' | python3 tools/run_advanced_scan.py
```
