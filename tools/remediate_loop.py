#!/usr/bin/env python3
"""
Remediation loop contract (skeleton).

Agents should: apply fixes -> run tests -> re-run free/advanced scan.
Max attempts should match product policy (default 2).
"""

from __future__ import annotations

import json
import os


def main() -> int:
    max_attempts = int(os.getenv("VULNIX_REMEDIATE_MAX_ATTEMPTS", "2"))
    print(
        json.dumps(
            {
                "status": "schema_only",
                "message": "Implement fix/test/re-scan in agent or CI; bounded by max_attempts.",
                "max_attempts": max_attempts,
                "steps": [
                    "parse blocking findings",
                    "apply dependency upgrades or patches",
                    "run project tests / build",
                    "re-run tools/run_* and gate_decision",
                ],
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
