#!/usr/bin/env python3
"""
Run pip-audit --format json; stdout is one JSON object.

If `pip-audit` is not on PATH, bootstrap a dedicated venv under the user cache
(XDG_CACHE_HOME or ~/.cache) and install pip-audit there (lazy, first run only).

Disable bootstrap: VULNIX_SKIP_PIP_BOOTSTRAP=1
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def _cache_root() -> Path:
    base = os.getenv("XDG_CACHE_HOME", "").strip()
    if base:
        return Path(base) / "vulnix-gate-skill"
    return Path.home() / ".cache" / "vulnix-gate-skill"


def _venv_python(venv: Path) -> Path:
    if sys.platform == "win32":
        return venv / "Scripts" / "python.exe"
    return venv / "bin" / "python"


def _venv_has_pip_audit(py: Path) -> bool:
    proc = subprocess.run(
        [str(py), "-m", "pip_audit", "--version"],
        capture_output=True,
        text=True,
    )
    return proc.returncode == 0


def _create_venv_and_install(py: Path, venv_dir: Path) -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "venv", str(venv_dir)],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"venv creation failed: {proc.stderr or proc.stdout}"[:4000]
        )

    proc = subprocess.run(
        [str(py), "-m", "pip", "install", "-q", "--upgrade", "pip-audit"],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"pip install pip-audit failed: {proc.stderr or proc.stdout}"[:4000]
        )


def _ensure_bootstrap_runner() -> tuple[list[str], str]:
    """Use cached venv under XDG cache; install pip-audit only once."""
    root = _cache_root()
    root.mkdir(parents=True, exist_ok=True)
    venv_dir = root / "pip-audit-venv"
    py = _venv_python(venv_dir)

    if py.is_file() and _venv_has_pip_audit(py):
        return [str(py), "-m", "pip_audit"], "bootstrap-cache"

    if not py.is_file():
        _create_venv_and_install(py, venv_dir)
    elif not _venv_has_pip_audit(py):
        proc = subprocess.run(
            [str(py), "-m", "pip", "install", "-q", "--upgrade", "pip-audit"],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"pip install pip-audit failed: {proc.stderr or proc.stdout}"[:4000]
            )

    if not _venv_has_pip_audit(py):
        raise RuntimeError("pip-audit module missing after bootstrap")

    return [str(py), "-m", "pip_audit"], "bootstrap-cache"


def _resolve_runner() -> tuple[list[str], str]:
    """Return argv prefix for pip-audit and label for JSON meta."""
    direct = shutil.which("pip-audit")
    if direct:
        return [direct], "system-path"

    if os.getenv("VULNIX_SKIP_PIP_BOOTSTRAP", "").strip().lower() in (
        "1",
        "true",
        "yes",
    ):
        raise RuntimeError(
            "pip-audit not on PATH and VULNIX_SKIP_PIP_BOOTSTRAP is set"
        )

    return _ensure_bootstrap_runner()


def main() -> int:
    cwd = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()

    try:
        runner, executor = _resolve_runner()
    except RuntimeError as e:
        print(
            json.dumps(
                {
                    "tool": "pip-audit",
                    "ok": False,
                    "error": str(e),
                    "hint": "Install pip-audit (pip install pip-audit) or allow bootstrap "
                    "(unset VULNIX_SKIP_PIP_BOOTSTRAP)",
                },
                ensure_ascii=False,
            )
        )
        return 127

    proc = subprocess.run(
        [*runner, "--format", "json"],
        cwd=str(cwd),
        capture_output=True,
        text=True,
    )
    out = proc.stdout.strip()
    if not out:
        print(
            json.dumps(
                {
                    "tool": "pip-audit",
                    "ok": False,
                    "executor": executor,
                    "error": proc.stderr[:4000] or "empty stdout",
                },
                ensure_ascii=False,
            )
        )
        return 2
    try:
        parsed = json.loads(out)
    except json.JSONDecodeError:
        print(
            json.dumps(
                {
                    "tool": "pip-audit",
                    "ok": False,
                    "executor": executor,
                    "error": out[:4000],
                },
                ensure_ascii=False,
            )
        )
        return 2

    print(
        json.dumps(
            {
                "tool": "pip-audit",
                "ok": True,
                "executor": executor,
                "raw": parsed,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
