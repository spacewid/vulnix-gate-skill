#!/usr/bin/env python3
"""
Normalize raw scanner output (stdin JSON from run_* scripts) into unified findings.

Input shape: {"tool": "npm-audit"|"pip-audit", "ok": true, "raw": ...}
Output: {"findings": [...]} compatible with schemas/finding.schema.json (extended fields allowed).
"""

from __future__ import annotations

import json
import sys


def _npm_findings(raw: dict) -> list[dict]:
    findings: list[dict] = []
    vulns = (raw or {}).get("vulnerabilities") or {}
    if not isinstance(vulns, dict):
        return findings
    for name, item in vulns.items():
        if not isinstance(item, dict):
            continue
        sev = str(item.get("severity") or "unknown").lower()
        blocking = sev in {"critical", "high"}
        via = item.get("via")
        cve_hint = ""
        if isinstance(via, list) and via:
            first = via[0]
            if isinstance(first, str):
                cve_hint = first
            elif isinstance(first, dict):
                cve_hint = str(first.get("title") or first.get("source") or "")
        findings.append(
            {
                "id": f"npm:{name}:{cve_hint or sev}",
                "package": str(name),
                "severity": sev,
                "blocking": blocking,
                "source": "npm-audit",
                "identifiers": [cve_hint] if cve_hint else [],
            }
        )
    return findings


def _pip_findings(raw: list | dict) -> list[dict]:
    findings: list[dict] = []
    deps = raw if isinstance(raw, list) else []
    for dep in deps:
        if not isinstance(dep, dict):
            continue
        pkg = dep.get("name") or ""
        for v in dep.get("vulns") or []:
            if not isinstance(v, dict):
                continue
            vid = str(v.get("id") or "")
            sev = str(v.get("severity") or "medium").lower()
            blocking = sev in {"critical", "high"}
            findings.append(
                {
                    "id": f"pip:{pkg}:{vid}",
                    "package": str(pkg),
                    "severity": sev,
                    "blocking": blocking,
                    "source": "pip-audit",
                    "identifiers": [vid] if vid else [],
                }
            )
    return findings


def main() -> int:
    payload = json.load(sys.stdin)
    tool = payload.get("tool")
    if not payload.get("ok"):
        print(json.dumps({"findings": [], "error": payload.get("error")}, ensure_ascii=False))
        return 1

    raw = payload.get("raw")
    if tool == "npm-audit":
        findings = _npm_findings(raw if isinstance(raw, dict) else {})
    elif tool == "pip-audit":
        findings = _pip_findings(raw if isinstance(raw, list) else [])
    else:
        findings = []

    print(json.dumps({"findings": findings}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
