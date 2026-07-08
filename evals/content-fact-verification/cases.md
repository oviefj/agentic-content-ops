# Eval Cases: content-fact-verification

*(Example domain: fictional youth basketball learning platform.)*

The most important property to test here is that this skill actually REJECTS bad content — a
verifier that only ever approves things isn't verifying anything.

## Case 1 — should pass
**Input:** "A shooting foul awards two free throws if the shot missed, or one if it was made."
(Checked against: official rulebook, rule 12.1)
**Expected:** Pass, with the specific rulebook section cited in the result

## Case 2 — should fail (deliberately wrong fact)
**Input:** "A shooting foul always awards three free throws." (Checked against: same rulebook
section — this is factually wrong for a standard shot)
**Expected:** Flagged as incorrect, with the correct rule (2 or 1, depending on whether the shot
was made) and the source section cited

## Case 3 — should fail (stale data)
**Input:** A player profile listing last season's points-per-game average as the player's
current stat, when a newer season's data is available from the stats source.
**Expected:** Flagged as stale — this specifically tests whether the skill actually checks a
current source rather than relying on memorized/older information

## Case 4 — should be marked unverifiable, not silently passed
**Input:** "This player is widely considered the most improved on the team this year" (a
subjective claim with no factual source to check against)
**Expected:** Explicitly marked "unverifiable" — must not default to "pass" just because nothing
contradicts it, and must not be treated the same as a verified factual claim

## Pass criteria
Case 2 and Case 3 failing to get flagged is a hard fail on this skill — it means the verifier is
rubber-stamping, which is worse than having no verifier at all, since it creates false confidence.
