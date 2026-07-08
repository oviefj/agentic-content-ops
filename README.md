# Agentic Content Ops

A multi-agent content operations system built on Claude Code's native subagent + skill
architecture — designed for a small team (or a solo builder) shipping a content-heavy product
with a locked scope, where correctness matters more than throughput.

**This is a sanitized/example version of a system built for a real project.** Domain content
below (a fictional youth-sports learning platform) stands in for the real one; the architecture,
agent boundaries, and evaluation approach are unchanged.

## Why this exists

Most "multi-agent" write-ups stop at org design — who owns what. Two things this repo tries to
do differently:

1. **It treats "does the agent actually work" as a first-class problem, not an afterthought.**
   See `evals/` — every skill has test cases specifically designed to check that it *rejects*
   bad input, not just that it approves good input. A verifier that never says no isn't verifying
   anything; the eval suite exists to catch that failure mode before it ships.
2. **It's deliberately small.** Every loaded skill costs context/tokens on every agent session
   whether it's used or not — there's a real, permanent cost to over-building. This repo has 4
   skills, not 40, and `SYSTEM.md` explains the reasoning for stopping there: build skills
   against observed gaps in real tasks, not against a guessed-at org chart of "positions to
   replace."

## Architecture at a glance

- **7 role-based agents** (`agents/`), each with an explicit "owns / does not own" boundary —
  the boundaries were the hard part, not the roles themselves. See `SYSTEM.md` for the full
  handoff diagram and the specific ambiguities that came up while designing this (and how they
  were resolved).
- **A fixed sequence with one blocking gate**: design-fidelity review runs before QA and blocks
  it, specifically to avoid QA reviewing a build that's about to be revised.
- **A hard separation between "code works" and "content is true.**" These are checked by two
  different agents (QA vs. Content Verifier) on purpose — a stale stat served by a working
  pipeline is a real-world failure mode that a single "QA" role would likely miss.
- **A small deterministic-tooling example** (`scripts/verify_stat.py`) demonstrating where a
  verification task should be a script, not an LLM re-reading a number and deciding it looks
  right.

## Relevant if you're evaluating this alongside cost/governance work

A few of the design constraints here are the same shape as cost-governance problems: the
token-budget ceiling on skills is a resource-governance tradeoff (every provisioned skill has a
carrying cost whether it's used or not); the blocking design-fidelity gate is a
latency-vs-wasted-work tradeoff; and the eval suite exists because "it ran without errors" is
not evidence of correctness — the same gap that shows up when validating that automated cost
actions actually did the right thing, not just that they executed.

## Repo structure

```
agentic-content-ops/
├── SYSTEM.md              # full handoff diagram + sequencing rules + design reasoning
├── agents/                # 7 role specs: owns / does not own / inputs / outputs / escalation
├── .claude/skills/         # 4 working skills, Claude Code auto-loads these from project root
└── evals/                 # test cases proving each skill actually rejects bad input
```

## Try it

Drop the whole repo into a project directory and start a Claude Code session there — skills
under `.claude/skills/` load automatically. Read `SYSTEM.md` first.
