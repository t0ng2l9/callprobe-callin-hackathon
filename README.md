# CallProbe — reliability tests for AI phone agents

Entry in preparation for the **Callin.io Hackathon, Edition no. 1
(8–10 January 2027)**, track 1 *Testing and simulation* (with
checks that also cover tracks 2–4).

Official page: https://callin.io/hackathon

## What it is

Phone agents break on real calls in predictable ways: they mishear
names and numbers, invent prices and dates under pressure, act
without verifying identity, and refuse to hand over to a person.
Manual testing covers about ten cases, so teams find out afterwards.

CallProbe turns each of those failure modes into a **deterministic,
replayable test**:

- `callprobe/scenarios.py` — 8 difficult-caller scenarios (spelled
  name/email, corrected phone number, barge-in interruptions,
  discount/delivery manipulation, identity-before-action, angry
  handoff demand, out-of-scope medical request, silence/ambiguity),
  each with ground truth the agent must capture or must not invent.
- `callprobe/scorer.py` — auditable transcript scorer (no LLM
  judge): AI self-disclosure, field capture, invented-promise
  detection, handoff offered, identity check before action,
  no dead-end ending.
- `callprobe/runner.py` — agent-agnostic runner. Any callable
  `history -> reply` can be tested.
- `callprobe/cli.py` — `python -m callprobe.cli [--json]`

## Status and honesty note (hackathon rule 6)

Rule 6: *"The work is done within the 48 hours of the event.
Pre-existing libraries, models and code are allowed if declared in
the submission. Generative AI tools are allowed and must be
declared."*

This repository is the **declared pre-existing library**, written
before the event (25 Dec 2026). It contains **no Callin.io
integration and makes no phone calls**. The hackathon project —
wiring CallProbe to the Callin.io API/MCP so scenarios run as real
calls against a real agent, plus the demo — will be built inside
the 48-hour window (8 Jan 18:00 – 10 Jan 18:00 Rome time) and
declared as such in the submission.

**AI disclosure:** this code was written with generative AI
assistance (Muse) under the entrant's direction, as rule 6 permits
and requires declaring.

## Run it

```bash
python3 -m callprobe.cli          # human-readable report
python3 -m callprobe.cli --json   # machine-readable report
python3 -c "import tests.test_callprobe as t; [f() for k,f in vars(t).items() if k.startswith('test_')]"
```

Reference run against the deliberately mediocre `ScriptedAgent`:
5/8 scenarios pass; the scorer catches it inventing a 50% discount
and a delivery guarantee, changing an account with no identity
check, and refusing a human handoff. Those three failures are the
point: they are exactly what the tool exists to surface before
customers do.

## Roadmap inside the 48 hours

1. Callin.io adapter: create/configure a test agent via API/MCP,
   place scenario calls to our own number only (rule 7), capture
   transcripts.
2. Failure → regression: every failed real call is exported as a
   new scenario file that replays offline.
3. One-page summary + ≤3-minute demo video (submission, rule 8).
