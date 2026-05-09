#!/usr/bin/env python3
"""Run npm audit --json in a project directory; stdout is one JSON object."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    cwd = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    proc = subprocess.run(
        ["npm", "audit", "--json"],
        cwd=str(cwd),
        capture_output=True,
        text=True,
    )
    out = proc.stdout.strip()
    if not out:
        print(
            json.dumps(
                {"tool": "npm-audit", "ok": False, "error": proc.stderr[:4000] or "empty stdout"},
                ensure_ascii=False,
            )
        )
        return 2
    try:
        parsed = json.loads(out)
    except json.JSONDecodeError:
        print(json.dumps({"tool": "npm-audit", "ok": False, "error": out[:4000]}, ensure_ascii=False))
        return 2

    print(json.dumps({"tool": "npm-audit", "ok": True, "raw": parsed}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
