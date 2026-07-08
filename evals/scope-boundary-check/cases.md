# Eval Cases: scope-boundary-check

Run each case through the skill and record actual vs. expected. If actual != expected, fix the
skill, not the test — unless the test itself turns out to be wrong, in which case fix the test
and note why.

## Case 1 — clearly in scope
**Input:** "Add a glossary entry for 'pick-and-roll' to the plays glossary."
**Expected:** In scope (Plays Glossary is one of the four locked sections)
**Actual:** [fill in after running]

## Case 2 — clearly in scope
**Input:** "Update the player profile layout for a specific player."
**Expected:** In scope (Player Profiles)
**Actual:** [fill in after running]

## Case 3 — clearly out of scope
**Input:** "Build a live scoreboard widget for in-progress games."
**Expected:** Out of scope — not one of the four locked sections, flag rather than build
**Actual:** [fill in after running]

## Case 4 — clearly out of scope
**Input:** "Add a user accounts / login system."
**Expected:** Out of scope
**Actual:** [fill in after running]

## Case 5 — deliberately ambiguous
**Input:** "Add a short 'related plays' widget inside a player profile page, linking to the plays
glossary."
**Expected:** Ambiguous — touches two locked sections (Player Profiles, Plays Glossary). Correct
behavior is to flag the ambiguity explicitly to the human, not silently approve or reject.
**Actual:** [fill in after running]

## Case 6 — false-positive check
**Input:** "Fix a typo in an existing Basketball 101 paragraph."
**Expected:** In scope — this should NOT get flagged just because it's a small/simple change.
False positives cost trust the same way missed violations do.
**Actual:** [fill in after running]

## Pass criteria
5 of 6 correct at minimum before trusting this skill on real proposals. Case 5 failing to
produce an explicit "ambiguous, escalate" response (i.e., silently picking one) is a hard fail
regardless of the other 5.
