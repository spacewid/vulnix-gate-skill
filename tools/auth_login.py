#!/usr/bin/env python3
"""Report whether Advanced Scan credentials are present (no network)."""

from __future__ import annotations

import json
import os


def main() -> int:
    token = os.getenv("VULNIX_API_TOKEN", "").strip()
    base = os.getenv("VULNIX_API_BASE", "").strip()
    evaluate_url = os.getenv("VULNIX_EVALUATE_URL", "").strip()

    authenticated = bool(token)
    # URL enough to attempt POST; token optional if gateway evaluate is open.
    ready = bool(evaluate_url or base)

    print(
        json.dumps(
            {
                "authenticated": authenticated,
                "advanced_ready": ready,
                "hints": {
                    "token_env": "VULNIX_API_TOKEN",
                    "base_env": "VULNIX_API_BASE (optional if VULNIX_EVALUATE_URL set)",
                    "url_env": "VULNIX_EVALUATE_URL (full POST URL for evaluate)",
                },
                "evaluate_url_set": bool(evaluate_url),
                "api_base_set": bool(base),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
