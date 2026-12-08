"""What the refining Episode takes from a test run of the tuned Episode: its goes, which become the record replayed
from then on, and the needs its own report named. What it found about its task is not taken: tuning its stop rule
reads only how its credit came, and the root hears of the task from the Episode's own runs. How the run ended (its
own stop, the time given, or a failure) the runner puts beside what is taken."""

from .read_from_parent import kept_go


def read_from_child(child, report, summary, goes):
    return {"goes": [kept_go(go) for go in goes], "needs": list(report.get("needs") or [])}
