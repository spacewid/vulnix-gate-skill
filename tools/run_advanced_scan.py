#!/usr/bin/env python3
"""
POST evaluate payload to Vulnix Advanced API.

Reads JSON body from stdin. Auth: Bearer VULNIX_API_TOKEN.

URL resolution:
  1) VULNIX_EVALUATE_URL if set (full URL)
  2) else VULNIX_API_BASE + /api/security-gate/v1/scans/evaluate
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request


def _resolve_url() -> str | None:
    explicit = os.getenv("VULNIX_EVALUATE_URL", "").strip()
    if explicit:
        return explicit
    base = os.getenv("VULNIX_API_BASE", "").strip().rstrip("/")
    if not base:
        return None
    return f"{base}/api/security-gate/v1/scans/evaluate"


def main() -> int:
    token = os.getenv("VULNIX_API_TOKEN", "").strip()
    url = _resolve_url()

    if not url:
        print(
            json.dumps(
                {"ok": False, "error": "set VULNIX_EVALUATE_URL or VULNIX_API_BASE"},
                ensure_ascii=False,
            )
        )
        return 2

    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError as e:
        print(json.dumps({"ok": False, "error": f"invalid stdin JSON: {e}"}, ensure_ascii=False))
        return 2

    headers: dict[str, str] = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )

    try:
        timeout = float(os.getenv("VULNIX_ADVANCED_TIMEOUT_SEC", "180"))
    except ValueError:
        timeout = 180.0

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
            print(body)
            return 0 if resp.status < 400 else 1
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")[:8000]
        print(
            json.dumps(
                {"ok": False, "status": e.code, "error": err_body or str(e)},
                ensure_ascii=False,
            )
        )
        return 1
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
