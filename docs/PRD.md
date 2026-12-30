# Personal agent PRD

Dec 30, 2026 · @Tj · Status: beta

## Why we started

I wanted to turn one real task of mine into an agent that runs on its own: my daily workout. My goal is to lose fat. Knowing what to do was never the problem; sticking to it after a break was.

I work in marketing and am experimenting with AI to build tools for my own interests: sleep, focus and productivity.

## Vision

One personal agent that I talk to on Discord. It manages my workouts first, then my to-dos, notes, plans and other jobs, and improves from my corrections. It will later connect to my second brain.

## Thought process

The agent is a model working in a loop with a goal, a check and a stop. The model can be swapped; the rules and the log are what I keep.

- **Ask before planning:** sleep, soreness, illness and whether the last session happened.
- **Never invent data:** no made-up weights, and no “saved” unless the save worked.
- **Check before sending:** right session, right rules, at most 3 attempts.
- **Learn from gaps:** every complaint is saved and followed next time.
- **Progress slowly:** weight goes up in small steps, only after I confirm.
- **After a miss:** one clear action, no guilt, no make-up work.
- **Spend when needed:** start free, pay once the free version proves useful or breaks.

## What is built (beta)

The beta works end to end: Coach messages me on Discord, reads the workout log and writes to it.

| Part | What it does | Where it runs |
| --- | --- | --- |
| Claude morning agent | Sends a workout message at 6:30 am. Stays unchanged | Claude cloud |
| Workout log | One shared record of sessions, plans and gaps | Google Sheet (private) |
| Log connector | Lets agents read and add rows | Google Apps Script |
| Watch logging | Adds a row when an Apple Watch workout ends | iPhone Shortcuts |
| Hermes agent, “Coach” | Chats on Discord and runs scheduled jobs | My Mac |
| Workout skill | Coaching rules and the log script | `~/.hermes/skills/fitness/workout-coach/` |
| Midday job | At 12:30 pm, asks how I am and plans the next day | Hermes |
| Model | Free model through Nous (`upstage/solar-mini-4-5:free`) | Nous cloud |

**The daily loop:** at 12:30 pm Coach asks, I answer, and it saves tomorrow’s plan as `Plan` rows. Next day I train, report what I did and what was wrong, and it logs both.

**Fixed on day one:** the sheet failed to load from the Mac (certificate error), and Coach once picked push right after push. Both have fixes in place.

## Beta test week

The test runs for one week from 31 December 2026. I follow Coach’s plan and log only through Coach.

Proposed pass criteria, to confirm or change:

- [ ] The 12:30 message arrives on at least 6 of 7 days, with the Mac on.
- [ ] The session type is right every day.
- [ ] No invented weights.
- [ ] Every row it says it saved is in the sheet.
- [ ] I would follow the plan as it is on at least 5 of 7 days.

## What’s next

The order is beta, then minimum viable, then production, then more jobs.

| Stage | What gets done | Move on when |
| --- | --- | --- |
| Beta (now) | Test the workout job and record gaps | The pass criteria are met |
| Minimum viable | After the test week, if ready: get the $20 ChatGPT Plus plan and connect Codex as the brain. Rent a low-cost server and move Hermes to it. Load the workout skill automatically in the Discord thread | A week with no rule breaks and the Mac off |
| Production | Add failure alerts and backups. Secure the log connector. Sync gaps automatically | Alerts, backups and gap sync all work |
| More jobs | Add one job at a time, each with its own skill, schedule and pass test | Each job passes its own test week |

### Choosing the brain

| Option | How it connects | Note |
| --- | --- | --- |
| Claude | API key from the Anthropic Console | Billed separately from the $20 Claude plan |
| Codex | ChatGPT or Codex sign-in, which Hermes supports | Chosen. $20 ChatGPT Plus qualifies, no API key; usage limits are shared with Codex |

### Server

Rent it after the test week: Hetzner or a similar low-cost host. Budget is about $4–5 a month. Check live prices before buying: some cheap plans are sold out or are short intro offers.

### Agents to build

These run inside one Hermes agent, mostly as separate skills.

| Group | Agent | What it does |
| --- | --- | --- |
| Health | Workout | Plans and logs training |
| Health | Diet | Logs food and totals protein |
| Distribution | Visibility | SEO for client acquisition: offers, on-page, off-page |
| Distribution | X | Keeps posting consistent |
| Distribution | LinkedIn repurposing | Reuses LinkedIn content |
| Distribution | Outreach | Reaches out for jobs and clients |
| Building | Baby photoshoot build | Builds it when I command |
| Ops | To-dos | Manages my to-do list |
| Ops | Decisions | Manages my decisions |
| Ops | Orders | Orders things I keep putting off |
| Ops | Numbers | Analyses my numbers and reports back |
| Memory | Listener | Picks out the important things from my conversations |
| Memory | Second brain | Holds what I know and decide |
| Updates | AI news | Sends relevant new AI news |
| Updates | Marketing news | Keeps me current in marketing |
| Life | Relationship | Helps me manage my relationship |
| Manager | Personal life manager | Manages the personal life agents |
| Manager | Distribution manager | Manages the distribution agents |
| Manager | Building manager | Manages the building agents |
| Manager | Orchestrator | Coordinates all agents |

### Proposed build order

1. Workout.
2. Diet.
3. To-dos, including things to order.
4. Outreach for jobs and clients.
5. LinkedIn to X repurposing.

The rest come later. Manager agents wait until there are enough agents to manage.

- Start the next agent only when the current one passes its test.
- For outreach, posts and orders, the agent drafts and I send or pay.
- Listening to conversations needs the other person’s consent.

## Risks and open questions

| Risk | What to do |
| --- | --- |
| Mac asleep, so no message | Keep it on at 12:30; move to a server later |
| Free model breaks rules or is slow (one reply took 96 seconds) | Record gaps; switch model |
| Anyone with the log link and key can read and add rows | Keep it private; change the key before production |
| Messages and log rows go to the model provider | Check its data terms; send no passwords or keys |
| Two coaches give two plans | Follow and log through Coach only during beta |
| Gaps do not reach the Claude Project by themselves | Ask Claude to “sync gaps” weekly |

Open questions:

- [ ] Which server provider?
- [ ] What should the agent be called once it does more than coaching?
- [ ] Does the Claude 6:30 agent stay after beta?
