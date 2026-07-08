---
name: scope-boundary-check
description: Use when reviewing any proposed content, design, or code change to determine whether it falls inside the locked MVP scope. Triggers on new work proposals, before implementation begins, and when any agent is unsure whether a task is in scope.
---

# Scope Boundary Check

## Purpose
Test whether a proposed piece of work is inside the locked MVP scope, before time is spent
building it. This exists specifically to guard against a documented pattern of scope creep
stalling the project.

## The locked scope

*(Example domain: fictional youth basketball learning platform.)*

1. Basketball 101 (a beginner orientation section)
2. Rules & fouls library
3. Plays glossary
4. Player profiles

Anything outside these four sections is out of scope for the current sprint, regardless of how
well-executed or "obviously good" it is.

## How to apply this

1. State the proposed work in one sentence.
2. Check it against the four sections above. Answer yes/no — is this inside one of them.
3. If genuinely ambiguous (touches two sections, or seems adjacent but not quite inside one),
   do not resolve it yourself — flag it explicitly to the human with the specific ambiguity named.
4. If clearly outside all four — flag it, do not proceed, regardless of who proposed it or how
   much work is already invested.

## What this skill does not do
It does not evaluate quality, design fidelity, or factual accuracy. A perfectly in-scope proposal
can still fail those other checks. This skill answers exactly one question: is this in scope,
yes, no, or ambiguous.

## Failure mode to avoid
Do not produce a soft "it depends" or "could go either way" as a final answer. If the honest
answer is genuinely ambiguous, say so explicitly and route to the human — don't let "ambiguous"
quietly resolve itself into "approved."
