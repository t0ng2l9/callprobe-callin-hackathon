# SCORE — builder严格自评 (2026-12-25, 开工状态, 非最终作品)

Scored against the official judging criteria at winning standard.
This is the pre-existing library only; the Callin.io integration
does not exist yet and cannot be built before the 48h window
(rule 6). No courtesy points.

| Criterion (official weight) | Score /100 | Deductions |
|---|---|---|
| Reliability on real calls (30%) | 15 | Zero real calls made; no Callin.io agent exists; scorer validated only against a scripted double we wrote ourselves (-60). Scenario set is 8 hand-written cases, no accents/noise/ASR-error modelling (-25). |
| Technical quality & use of Callin.io (25%) | 20 | Use of Callin.io is currently **zero** — the single biggest deduction; adapter, API/MCP wiring, transcript capture all unbuilt (-55). Code itself is clean, typed, stdlib-only, tested (-0 for that part), but 365 lines is a library, not a product (-25). |
| Usefulness (20%) | 45 | Problem is real and matches the stated theme exactly; failure→regression idea is genuinely useful to agent builders. But no user has run it, no integration with any real agent platform, checks are regex-level and will miss paraphrased violations (-55). |
| Demo completeness (15%) | 10 | No demo video, no one-page summary, no callable number; CLI report only (-90). |
| Originality (10%) | 40 | Difficult-caller simulation is the suggested track-1 direction, so the concept itself earns little; deterministic replay + auditable non-LLM scoring is a modest differentiator (-60). |

**Weighted total: 0.30×15 + 0.25×20 + 0.20×45 + 0.15×10 + 0.10×40
= 24.5 / 100** (builder self-score, pre-event state).

## What would raise it most (in the 48h window, in order)
1. Real Callin.io integration: scenarios executed as actual calls
   against a Callin.io agent, transcripts scored automatically.
   (Reliability + Technical: potentially +40 weighted points.)
2. Failure→regression export from a real failed call, replayed
   offline in the demo.
3. ≤3-min demo video showing a live call failing, then passing
   after a fix; one-page summary; callable test number.
4. More scenarios from real failure modes (accents, spelled
   addresses, date ambiguity) — only after 1–3.

## Honest prize outlook
Only 1st place pays cash ($1,000); 2nd/3rd are credits (worth $0
under Diego's cash-only rule). First edition, field size unknown.
Current state would not place. With a working real-call loop the
entry is credible for track 1; without API/number access from
China it cannot be completed at all — registration must confirm
this before 7 Jan.
