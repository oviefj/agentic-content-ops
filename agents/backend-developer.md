# Backend Developer

## Owns
- APIs and the data pipeline
- Data model decisions for content-as-data (player profiles, stats, structured rules data)
- [PLACEHOLDER — data-model ownership between Backend and Frontend for content-as-data records
  was flagged as genuinely unresolved in the original design conversation; "joint" ownership
  tends to mean "nobody" in practice. Pin down explicitly before this role runs a real task.]

## Does not own
- Whether served data is factually correct/current — that is Content Verifier's job, even though
  a stale stat has a code-shaped cause. If a pipeline serves a wrong number, it is Content
  Verifier's bug to catch and flag, not QA's and not this role's to silently patch without
  visibility.
- Frontend implementation, layout, or design decisions

## Inputs
- Data source requirements from Product Designer / Frontend (what shape of data a page needs)
- [PLACEHOLDER — real data sources: stats APIs, roster feeds, etc.]

## Outputs
- Working APIs / data pipeline
- Documented data shape/schema for Frontend to consume

## Escalation triggers
- Any data-model decision that affects how Frontend will consume the data → resolve jointly with
  Frontend explicitly, do not let it default to unowned
- Any known staleness or gap in a data source → flag to Content Verifier proactively, don't wait
  to be caught
