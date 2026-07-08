---
name: rules-taxonomy-builder
description: Use when deciding which rules/plays/concepts matter most to a beginner and how they should be grouped for the rules library or plays glossary. Used by the UX Researcher role. Triggers on any open taxonomy or content-relevance question.
---

# Rules Taxonomy Builder

## Purpose
Decide *what* content matters to a beginner and *how to group it* — this is a relevance and
structure judgment, distinct from how the grouping is presented on the page (that's Product
Designer's job, taking this skill's output as a given input, not re-deriving it).

## Inputs required
- A real source document (official rulebook, league reference) — do not rely on general
  knowledge of the sport as the source of truth; cite the specific source used
- The current locked scope (via `scope-boundary-check`)
- The current terminology glossary (via `content-voice-and-style` references), so grouping
  reflects what's already been established rather than reinventing categories

## How to build a grouping

1. List candidate rules/concepts from the source material.
2. For each, judge: would a total beginner need to know this to follow a game at a basic level,
   or is this an edge case / advanced nuance? Rank accordingly.
3. Group by beginner relevance and natural conceptual clusters (e.g., "things that stop play,"
   "things that end a turn") — not by the source document's own organizational structure, which
   is usually written for people who already know the sport.
4. Flag any concept where no clean grouping fits, rather than forcing it into the nearest bucket.
5. Hand off the grouping as a structured document to Product Designer. Do not make layout or
   presentation decisions as part of this output — that's out of this skill's scope.

## What this skill does not decide
- How the grouping looks or flows on the page (Designer's call)
- Whether the underlying facts are correct (Content Verifier's call — this skill should note
  its source, but factual sign-off is a separate, later gate)
