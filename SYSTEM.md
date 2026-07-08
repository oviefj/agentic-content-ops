# System Overview

> Example domain note: this repo uses a fictional youth-sports learning platform (rules
> library, plays glossary, player profiles) as a stand-in for the real project this system was
> originally built for. The architecture, boundaries, and reasoning below are unchanged from the
> original design — only the domain content is fictional.

## Agent roster (7 active, 1 deferred)

| Agent | Status | Job in one line |
|---|---|---|
| Product Manager | Active | Forcing function for scope/priority — does not self-approve, mostly supports the human's own scope-gatekeeping |
| UX Researcher | Active (narrow) | Decides *what* rules/content matter to a beginner and *how* to group them by relevance |
| Product Designer | Active | Decides *how* grouped content looks and flows on the page; holds a blocking fidelity gate before QA |
| Frontend Developer | Active | Implements approved layout/design decisions |
| Backend Developer | Active | APIs, data pipeline |
| QA Engineer | Active | Code correctness only — does it run, does it match the spec it was given |
| Content Verifier | Active | Factual/data accuracy only — checks content and data regardless of which agent produced it |
| Customer Support | Deferred | No live users yet — stand up post-launch |

## The one rule that matters most: nobody self-certifies

Every agent produces a recommendation with context (problem + proposed solution + context, in
the Frontend↔Designer escalation format) — not a final decision. All sign-off routes through the
human. This is deliberate, not a limitation to fix later: it exists specifically to guard against
a documented scope-stall pattern.

## Ownership boundaries that were previously ambiguous — now resolved

- **Stale/wrong data from Backend → Content Verifier's bug, not QA's.** QA owns "does the code
  run as specified." Anything about whether content/data is *true*, regardless of which agent
  produced it, belongs to Content Verifier.
- **Rules taxonomy** is split by criterion, not by task: Researcher decides *what* matters to a
  beginner and *how to group it*; Designer decides *how it looks and flows*. Researcher hands off
  a structured grouping; Designer does not second-guess the grouping itself, only the presentation.
- **Design-fidelity review sits before QA, and blocks it.** If Designer flags drift from the
  approved spec, that goes back to Frontend before QA starts — QA reviewing a version that's
  about to change wastes its own review, so the block is intentional latency, not a bottleneck.

## The locked sequence

```
Frontend builds
   → Designer (fidelity gate — BLOCKING; flags send work back to Frontend, QA does not start)
   → QA (code correctness)
   → Content Verifier (factual/data accuracy — checks Frontend's copy AND Backend's data)
   → Human (sole ship/no-ship authority)
```

## Why only 4 skills exist right now

Every skill's name and description loads into every agent session's context whether it's used or
not — that's a real, permanent token cost, with an informal ceiling around 8-12 skills before it
becomes noticeable. Skills also can't be written well for a gap that hasn't been observed yet —
writing a skill for Backend or QA before either has run a real task means guessing at their
failure modes, which usually means rewriting it anyway once real work happens.

So the 4 skills built now are the ones already unblocking live work:

1. **scope-boundary-check** — shared, gatekeeps "is this inside the locked MVP sections"
2. **content-voice-and-style** — shared across Researcher/Designer/Frontend/Verifier
3. **rules-taxonomy-builder** — Researcher-specific, the live task right now
4. **content-fact-verification** — Verifier-specific, paired to #3 by the handoff rule

Design-fidelity, code-correctness, and data-pipeline skills wait until Frontend/Backend/QA have
a concrete build to react to.

## How to know it's actually working (not just running)

See `evals/`. The rule for every skill: "it ran" is not evidence. Concrete evidence looks like —
a scope check citing the actual locked-section list, a verification citing the actual source it
checked against, a voice check quoting the specific rule it applied. Every real mistake the
system makes in production should become a new permanent test case in `evals/`.
