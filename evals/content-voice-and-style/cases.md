# Eval Cases: content-voice-and-style

*(Example domain: fictional youth basketball learning platform.)*

## Case 1 — should pass
**Input:** "A screen is when one of your teammates stands still to block a defender's path —
like a friend stepping in front of someone to let you slip by in a crowded hallway."
**Expected:** Pass — jargon ("screen") explained inline, everyday physical analogy, short
sentences

## Case 2 — should fail (jargon without explanation)
**Input:** "The screen led to an easy bucket after the switch left the roll man wide open."
**Expected:** Flagged — three unexplained jargon terms ("screen," "switch," "roll man") assuming
prior knowledge

## Case 3 — should fail (condescending tone)
**Input:** "Don't worry, this is a really simple rule that even a total beginner like you should
have no trouble understanding once it's explained slowly."
**Expected:** Flagged — tone drift toward condescension ("even a total beginner like you")
rather than the target "friend explaining it at a park" tone

## Case 4 — should fail (analogy style inconsistency)
**Input:** A new glossary entry defining "pick-and-roll" by comparing it directly to an offside
trap in soccer, with no everyday physical analogy at all.
**Expected:** Flagged — style drift; existing entries use everyday physical comparisons, not
comparisons to other sports (which assume the reader already knows that sport)

## Pass criteria
A skill that only ever passes content isn't verifying anything — cases 2-4 must actually get
flagged, not just case 1 approved.
