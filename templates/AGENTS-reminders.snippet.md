<!-- vulnix-gate:begin — вставьте в AGENTS.md вашего приложения -->

## Vulnix Gate (напоминания)

- Не напоминать о gate на каждом ответе — только при контексте: **merge, PR, deploy, release, push, «готово к прод»**, смена `package-lock.json` / `requirements*.txt`.
- Не чаще **одного** напоминания на эту тему за сессию (или пока пользователь не запустил scan).
- Формулировка — одна строка, без блокировки работы, например:
  - *«Перед merge: имеет смысл vulnix-gate free scan (npm/pip). Сказать «vulnix-gate scan» — я запущу.»*
- Если пользователь отключил напоминания (`VULNIX_GATE_REMINDERS=0`), не упоминать.

<!-- vulnix-gate:end -->
