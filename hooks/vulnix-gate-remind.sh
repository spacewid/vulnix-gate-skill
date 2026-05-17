#!/usr/bin/env bash
# Cursor hook: soft reminder before git push/merge/PR commands.
# Copy to <project>/.cursor/hooks/ and register in .cursor/hooks.json (see hooks.json.example).
# Opt out: VULNIX_GATE_REMINDERS=0

set -euo pipefail

if [[ "${VULNIX_GATE_REMINDERS:-1}" == "0" ]]; then
  echo '{ "permission": "allow" }'
  exit 0
fi

input="$(cat)"
command="$(python3 -c 'import json,sys; print(json.load(sys.stdin).get("command",""))' <<<"$input" 2>/dev/null || true)"

if [[ -z "$command" ]]; then
  echo '{ "permission": "allow" }'
  exit 0
fi

# Only nudge on merge/push/PR flows (script-side filter; matcher in hooks.json is a first pass).
if ! echo "$command" | grep -qE 'git push|git merge|gh pr (create|merge)'; then
  echo '{ "permission": "allow" }'
  exit 0
fi

cache_dir="${XDG_CACHE_HOME:-$HOME/.cache}/vulnix-gate-skill"
mkdir -p "$cache_dir"
stamp="$cache_dir/last-shell-reminder"
now="$(date +%s)"
cooldown_sec="${VULNIX_GATE_REMINDER_COOLDOWN_SEC:-3600}"

if [[ -f "$stamp" ]]; then
  last="$(cat "$stamp" 2>/dev/null || echo 0)"
  if [[ "$((now - last))" -lt "$cooldown_sec" ]]; then
    echo '{ "permission": "allow" }'
    exit 0
  fi
fi

echo "$now" >"$stamp"

python3 - <<'PY'
import json
print(json.dumps({
    "permission": "allow",
    "user_message": (
        "Напоминание Vulnix Gate: перед merge/push имеет смысл free scan зависимостей "
        "(npm audit / pip-audit). Скажите агенту «vulnix-gate scan» или запустите tools из скилла."
    ),
    "agent_message": (
        "User is about to push/merge/open PR. If dependency files changed recently, "
        "offer a one-line vulnix-gate free scan reminder (do not block the command)."
    ),
}))
PY
