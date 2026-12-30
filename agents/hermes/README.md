# Hermes setup

Hermes Agent runs on my Mac and talks to me on Discord as "Coach".

| File | What it is |
|---|---|
| `skills/fitness/workout-coach/SKILL.md` | Coaching rules |
| `skills/fitness/workout-coach/scripts/sheet.py` | Reads and adds rows in the workout log |
| `cron/midday-coach.json` | 12:30 pm job that plans the next day |
| `config.example.yaml` | The parts of my config that matter |
| `SOUL.md` | Hermes persona (default) |

## Set up again
1. Install Hermes and connect the Discord gateway (the bot token goes in Hermes' own `.env`, never here).
2. Copy `skills/` into `~/.hermes/skills/`.
3. Set `SHEET_URL` and `SHEET_KEY` for `sheet.py`, or edit the two lines on your own machine.
4. Create the midday job from `cron/midday-coach.json`.

Not in this repo: the Google Apps Script behind the sheet and the iPhone Shortcuts.
