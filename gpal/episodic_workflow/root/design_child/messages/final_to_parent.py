"""What the Episode that designs a child Episode folder reports to its parent, once, when its own stop rule ends it.

The parent responds by what it commissions next: a run of the folder as it
stands, or a new run of this designing Episode that revises the folder, with
what is to change in its message. So the report says which folder was written
and what each check saw of it, and its needs name what a revision would have to
be told: the checks the folder did not pass, and, when a sitting changed the
folder after its last check or no check was made, that its latest state is
unchecked.
"""

from __future__ import annotations

from typing import Any

OFFERS = {
    "episode": "the name of the Episode folder that was written or revised",
    "checks": (
        "what each check saw when the folder was last checked, by name, as {passed, seen, reason}: whether it "
        "passed, what it saw and why. These are facts for you to weigh, not a verdict"
    ),
}


def _revision(name: str, went_wrong: str) -> str:
    return f'a new run of this designing Episode with "{name}" in "revise", a new name in "name", and in "went_wrong": {went_wrong}'


def _needs(name: str, checks: dict[str, Any], changed_since_check: bool) -> list[dict[str, str]]:
    needs = []
    failed = {check: found for check, found in checks.items() if not found.get("passed")}
    if failed:
        needs.append(
            {
                "what": _revision(name, "what these checks saw"),
                "why": "the design ended with checks not passed: "
                + "; ".join(f"{check}: {found.get('reason') or 'no reason was recorded'}" for check, found in failed.items()),
            }
        )
    if not checks:
        needs.append(
            {
                "what": _revision(name, "that the folder was never checked"),
                "why": "no check was made of the folder, so nothing is known of whether it loads or how its parts behave",
            }
        )
    elif changed_since_check:
        needs.append(
            {
                "what": _revision(name, "that its latest changes are unchecked"),
                "why": "a sitting changed the folder after its last check, so the checks reported are of the folder as it stood before",
            }
        )
    return needs


def final_to_parent(summary: dict[str, Any], asked: list[str]) -> dict[str, Any]:
    name = summary["given"]["name"]
    checks = summary["checks"]
    found: dict[str, Any] = {}
    not_settled: dict[str, str] = {}
    if "episode" in asked:
        found["episode"] = name
    if "checks" in asked:
        if checks:
            found["checks"] = checks
        else:
            not_settled["checks"] = "no check was made of the folder before this Episode ended"
    return {"found": found, "not_settled": not_settled, "needs": _needs(name, checks, summary["changed_since_check"])}
