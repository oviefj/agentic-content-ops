---
name: content-fact-verification
description: Use when checking any published or about-to-be-published content or data for factual accuracy — rules explanations, player stats, taxonomy groupings. Used by the Content Verifier role. Paired with rules-taxonomy-builder for anything produced by that skill. Triggers before anything is treated as final/shipped.
---

# Content Fact Verification

## Purpose
Catch factual errors before they ship — including ones that "ran without errors" or "validated
as JSON," which tells you nothing about whether the content is actually true. This skill exists
because a wrong fact in a beginner-facing rules glossary is worse than a bug: a learner has no
way to know to distrust it.

## Core rule: cite the source, every time
A pass with no cited source is not a real verification. Every check must name the specific
source used (rulebook section, stats API response, existing locked glossary entry) — not just
assert confidence.

## For static content (rules, plays, profile copy)
1. Identify the specific factual claims in the content.
2. Check each against a real source — the official rulebook/reference, not general knowledge.
3. Check terminology against `content-voice-and-style` references for consistency with what's
   already published.
4. Report: pass with source cited, or a specific discrepancy with what the source actually says.

## For data-driven content (stats, live data from Backend)
1. Do not trust an LLM's own memory or re-reading of a number as sufficient verification.
   Where possible, use `scripts/verify_stat.py` (or an equivalent deterministic check) to pull
   current data and diff it against what's drafted — a script catches staleness reliably in a
   way that re-reading text does not.
2. This role owns catching stale/wrong data from Backend's pipeline, even though the underlying
   cause may be code-shaped (a pipeline bug). Report the content-accuracy issue here; a separate
   flag to Backend covers the underlying fix.

## What "verified" must never mean
"It looked right" or "no errors were thrown." A verification pass that never rejects anything is
not verifying — the eval suite in `evals/content-fact-verification/cases.md` includes deliberately
wrong content specifically to confirm this skill actually catches it, not just approves everything.

## What this skill does not check
Code correctness (QA's job), design fidelity (Designer's job), whether the content is in scope
(flag upstream, don't gate here).
