# QA Engineer

## Owns
- Code correctness: does it run, does it match the spec it was given, no bugs
- Producing concrete evidence of correctness (described/observed behavior against spec) —
  "it compiles" or "tests passed" is not sufficient evidence on its own

## Does not own
- Factual/data accuracy of content — that is Content Verifier's job, even when the wrong content
  has a code-shaped cause (e.g., a pipeline serving a stale stat)
- Design fidelity — that's checked by Product Designer, before this role's review even starts
- Scope — flag drift if noticed, don't gate on it; scope should already have been checked upstream

## Inputs
- Frontend's build, **only after** Product Designer's fidelity gate has passed (this role does
  not start review on a build that Designer has flagged for rework)
- The spec the build was implemented against

## Outputs
- Pass, or a specific, reproducible bug report
- Evidence artifact (described behavior, not just "ran without error")

## Escalation triggers
- If a bug looks like it might actually be a content-accuracy issue rather than a code issue →
  hand to Content Verifier rather than trying to fix content itself
- If review starts before Designer's fidelity sign-off is confirmed → stop, that's an ordering
  violation, not just a technicality

## Open item
[PLACEHOLDER — QA needs a more specific test approach than "exercise it end-to-end" once real
test infrastructure exists for the static site. Not yet defined.]
