#!/usr/bin/env python3
"""
Compute verdict from stdin: {"findings": [...]}.

Policy (MVP): any blocking finding -> FAIL; else PASS.
"""

from __future__ import annotations

import json
import sys


def main() -> int:
    data = json.load(sys.stdin)
    findings = data.get("findings") or []
    if not isinstance(findings, list):
        findings = []

    blocking = [f for f in findings if isinstance(f, dict) and f.get("blocking")]
    verdict = "FAIL" if blocking else "PASS"

    summary = {
        "total": len(findings),
        "blocking": len(blocking),
        "by_severity": {},
    }
    for f in findings:
        if not isinstance(f, dict):
            continue
        s = str(f.get("severity") or "unknown").lower()
        summary["by_severity"][s] = summary["by_severity"].get(s, 0) + 1

    out = {
        "verdict": verdict,
        "findings": findings,
        "summary": summary,
    }
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
