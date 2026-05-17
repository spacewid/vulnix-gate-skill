#!/usr/bin/env bash
# Optional classic git hook (no Cursor required).
# Install: cp hooks/git-pre-push.sample.sh .git/hooks/pre-push && chmod +x .git/hooks/pre-push
# Opt out: VULNIX_GATE_REMINDERS=0

if [[ "${VULNIX_GATE_REMINDERS:-1}" == "0" ]]; then
  exit 0
fi

echo ""
echo "── Vulnix Gate ─────────────────────────────────────────────"
echo "  Перед push: проверьте зависимости (free scan)."
echo "  В Cursor: попросите агента «vulnix-gate scan»"
echo "  Или: python3 .cursor/skills/<skill>/tools/run_npm_audit.py ."
echo "────────────────────────────────────────────────────────────"
echo ""

exit 0
