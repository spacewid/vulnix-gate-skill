# Vulnix Gate — напоминания (hooks)

Мягкие напоминания, не фоновый мониторинг: срабатывают на **merge/push/PR** или когда агент видит те же темы в чате (см. `AGENTS.md`).

## Cursor hook (рекомендуется)

1. В корне **вашего приложения** (не репо скилла):

```bash
mkdir -p .cursor/hooks
cp /path/to/vulnix-gate-skill/hooks/vulnix-gate-remind.sh .cursor/hooks/
chmod +x .cursor/hooks/vulnix-gate-remind.sh
```

2. Создайте `.cursor/hooks.json` по образцу `hooks.json.example` (пути относительно корня проекта).

3. Перезагрузите Cursor или сохраните `hooks.json`.

При `git push`, `git merge`, `gh pr create/merge` в чате появится короткое **user_message** (не чаще раза в час по умолчанию).

### Env

| Переменная | По умолчанию | Назначение |
|------------|--------------|------------|
| `VULNIX_GATE_REMINDERS` | `1` | `0` — отключить напоминания |
| `VULNIX_GATE_REMINDER_COOLDOWN_SEC` | `3600` | Минимальный интервал между напоминаниями |

## Git pre-push (без Cursor)

```bash
cp hooks/git-pre-push.sample.sh .git/hooks/pre-push
chmod +x .git/hooks/pre-push
```

Текст в терминале перед каждым `git push`.

## Сниппет для AGENTS.md проекта

Скопируйте блок из `templates/AGENTS-reminders.snippet.md` в корневой `AGENTS.md` вашего приложения.
