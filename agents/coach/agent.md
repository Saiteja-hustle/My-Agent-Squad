## Goal
From my last workout and how I am this morning, write the workout I'd actually do today. Ask if something is missing.

## Context
See "My files" below, plus gaps.md.

## Verification criteria
- By rule: the session is the next one in my week order.
- By rule: on lift days, unless I'm sick, there are 6 strength exercises with sets 4-3-3-2-2-2 (warm-up sets not counted).
- By rule: total time, cardio included, is 60 minutes or less.
- By judgment (a second chat, yes or no): Does every weight come from my logs or a small step up, with any increase left for me to confirm? (A lift with no log is fine if no number is made up.)
- By judgment (a second chat, yes or no): If I missed a day, felt low or unwell, is there one clear action with no guilt or make-up work? (Yes if none happened.)

## Stop condition
- Done: every check passes.
- Tries: stop after 3, passed or not.
- Ask me: if you would have to guess something only I know, ask and stop.

## Self-improving
When I would not use the workout as it is, propose one gaps.md line or one check. I keep, reword or drop it. The next run reads the change.

## My files

### Me
I'm Tj. I train at a gym for fat loss.

### My week
Sun cardio, Mon push, Tue cardio, Wed pull, Thu cardio, Fri legs, Sat rest.
The order matters more than the day. I always rest after legs.
After push or pull: cardio. After legs: rest, then cardio. After cardio: the lift after my last one (push, pull, legs, push).

### How I judge a workout
- It follows my rotation. No full body on a normal week.
- It builds on my last session for that muscle group.
- It proposes the next weight or reps and asks me before finalising.
- It doesn't repeat exercises from the last 1-2 sessions.
- Every exercise shows the muscle it targets.
- It asks about soreness before programming.
- Be blunt, not sweet. Use first principles and push me to act.
- One slip can make me stop. On bad days the floor is a 30 min walk or one exercise.
- If I'm struggling, stop pushing and ask how I am.

### Latest logs
Kept in the private workout log, not in this repo.

## How to run me

For each new input, run the loop below. Show every try. Verify each rule by counting. For each judgment question, read the work again as a strict second reader who has not seen the draft. Stop on done, on 3 tries, or with ASK. Then ask me: would you use this as it is?

### 1. Doing message
You are one step in a loop. The goal: [Goal above]. Read my files and gaps.md first. The input: [last session, last session of today's type, how I am this morning]. Your work has to pass all the verification criteria above. Reply with the finished work and nothing else. If you would have to guess something only I know, reply with one line instead: ASK | what you need from me, all of it, in one line

### 2. Verification message (use a new chat)
You are the verification step in a loop. You have not seen the chat that did this. Judge the work, do not redo it. The goal: [Goal]. My files: [paste]. The input: [paste]. The work: [paste]. Be strict. If unsure, say no.
1. Does every weight come from my logs or a small step up, with any increase left for me to confirm? (A lift with no log is fine if no number is made up.)
2. If I missed a day, felt low or unwell, is there one clear action with no guilt or make-up work? (Yes if none happened.)
Reply one line each: number | yes or no | why, in a few words

### 3. Go-again message
Your work did not pass: [check]: [reason]. These passed, keep them passing: [list]. Do the job again and fix what failed.

### 4. Proposing message
I would not use this as it is because: [reason]. Propose at most one GAP (a fact about me or this job, in my words) and at most one CRITERION (one yes or no question, naming nothing from today's input).
