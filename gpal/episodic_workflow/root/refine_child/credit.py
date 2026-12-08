"""What the refining Episode's work is worth: the share of what there was to gain that the settings it took gained.

Three stops are scored on the record held, all with the same weights and
counted as ``replay_settings`` counts them (the record looked ahead over goes
that gain nothing, the time saved counted up to where the settings the Episode
began from would end the run): where those settings stop it, where the best
settings taken stop it, and a stop right after the last go that gained. The
first is the score there was, the last what there was to gain.

The settings the Episode began from are those its first record ran under (the
run the parent pointed to, or else the first test run). A test run made later runs
under the best taken, so measuring each record against its own settings would
read a run under the best as nothing gained and take back what was earned; it
is measured against the same settings as the first, so the credit is always
the improvement over the Episode as this Episode found it.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.settings_replay import last_gain, looked_ahead, measure, score

MEANING = (
    "The share, from 0 to 1, of what there was to gain on the record held that the best settings taken gained. Three "
    "stops are scored on that record with the weights the parent gave, each score combining the credit a stop keeps "
    "with the time it saves: where the settings the tuned Episode began from end the run, where the best taken end "
    "it, and right after the last go that gained. The credit is (best taken - began from) / (after the last gain - "
    "began from). 0 means nothing has been taken yet, there is no record to replay, the best taken scores no better "
    "than the settings it began from, or there was nothing to gain (the settings it began from already stop right "
    "after the last gain); 1 means the settings taken stop as well as a stop right after the last gain, or better."
)


def scores_of(goes: list, began_from_stops_at: int | None, weigh: dict) -> dict:
    """On the record ``goes``, the score of a stop where the settings the Episode began from end it, and of a stop
    right after the last go that gained (the first go when none did)."""

    line = looked_ahead(goes)
    after = last_gain(goes) or goes[0]["go"]
    return {
        "began_from": score(measure(line, began_from_stops_at, began_from_stops_at), weigh),
        "after_last_gain": score(measure(line, after, began_from_stops_at), weigh),
    }


def share(began_from: float, after_last_gain: float, best: float) -> float:
    """What the best taken gained, out of what a stop right after the last gain gains, from 0 to 1."""

    room = after_last_gain - began_from
    if room <= 0.0:
        return 0.0
    return min(1.0, max(0.0, (best - began_from) / room))


def credit(summary: dict) -> float:
    standing = summary["standing"]
    if standing is None or not summary["taken"]:
        return 0.0
    return float(standing["share"])
