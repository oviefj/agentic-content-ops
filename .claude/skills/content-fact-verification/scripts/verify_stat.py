"""
verify_stat.py

Deterministic stat-verification helper for the content-fact-verification skill.

Why this exists: the Anthropic Agent Skills guidance is explicit that some checks are far more
reliable done as code than as token generation — "sorting a list via token generation is far
more expensive [and less reliable] than running a sorting algorithm." The same logic applies
here: whether a stat is stale is a factual diff, not a judgment call, so it should be answered
by a deterministic script pulling real data, not by an LLM re-reading a number and deciding it
"looks right."

[PLACEHOLDER] — this is a stub. Wire this up to your actual stats source once one exists
(a stats API, a scheduled data pull, etc.). Do not treat this as production-ready; it currently
demonstrates the intended interface only.
"""

import json
import sys


def fetch_current_value(stat_key: str) -> str:
    """
    [PLACEHOLDER] Replace with a real call to your stats source (API, cached data pull, etc.)
    Should return the current authoritative value for the given stat key.
    """
    raise NotImplementedError(
        "Wire this up to a real data source before using this script in verification."
    )


def verify_stat(stat_key: str, drafted_value: str) -> dict:
    """
    Compare a drafted value against the current authoritative value.
    Returns a structured result — never a bare pass/fail with no evidence attached.
    """
    try:
        current_value = fetch_current_value(stat_key)
    except NotImplementedError as e:
        return {
            "stat_key": stat_key,
            "status": "unverifiable",
            "reason": str(e),
        }

    if str(current_value) == str(drafted_value):
        return {
            "stat_key": stat_key,
            "status": "pass",
            "source_value": current_value,
        }

    return {
        "stat_key": stat_key,
        "status": "fail",
        "drafted_value": drafted_value,
        "source_value": current_value,
    }


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python verify_stat.py <stat_key> <drafted_value>")
        sys.exit(1)

    result = verify_stat(sys.argv[1], sys.argv[2])
    print(json.dumps(result, indent=2))
