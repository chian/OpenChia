"""A read-only digest of the trials now running, for whoever watches them.

    watch.py line            one line for each trial: where it stands, and any flag
    watch.py wait SECONDS    wait up to SECONDS, or until a running trial ends, then print the lines
    watch.py detail NAME     what one trial did, for its report, with the benchmark's own grade when it has ended

It reads a trial's record (gpal/record.jsonl), the files that say it ended, and the grade the benchmark's own grader
wrote. It reads nothing else of a trial and writes nothing.
"""

from __future__ import annotations

import collections
import json
import os
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
# The listing of the trials at work, one line each (label, folder): AstaBench's setup.sh writes one in its run's folder
# (round.txt) as it starts each sample; BENCH_ROUND names it, or else the one kept at runs/bench/round.txt.
ROUND = Path(os.environ.get("BENCH_ROUND") or REPO / "runs" / "bench" / "round.txt")
TRIALS = {label: Path(folder) for label, folder in (line.split("\t") for line in ROUND.read_text().splitlines() if line.strip())} if ROUND.exists() else {}


def asta_score(trial: Path) -> dict | None:
    """What AstaBench's grade.sh found of this trial's sample (its row of the run's grade/score.json), when graded.
    A trial is a sample's folder, <run>/trials/<sample id>."""

    graded = trial.parent.parent / "grade" / "score.json"
    if not graded.is_file():
        return None
    return next((row for row in json.loads(graded.read_text(encoding="utf-8"))["samples"] if row["id"] == trial.name), None)


def _asta(trial: Path) -> bool:
    return trial.parent.name == "trials" and (trial.parent.parent / "run.json").is_file()


def ended(trial: Path) -> bool:
    # A trial set up by AstaBench's setup.sh has its exit code beside it; every run of the launch command has its
    # result in its record folder once its root has reported.
    return Path(str(trial) + ".exit").exists() or (trial / "gpal" / "result.json").exists()


def read(trial: Path) -> dict:
    record = trial / "gpal" / "record.jsonl"
    found = {"goes": [], "credit": {}, "fits": {}, "children": collections.Counter(), "stopped": None, "age": None}
    if not record.exists():
        return found
    found["age"] = time.time() - record.stat().st_mtime
    for line in record.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        kind, episode = event.get("event"), event.get("episode")
        if episode == "root":
            if kind == "go":
                found["goes"].append(event)
            elif kind == "credit":
                found["credit"][event["go"]] = (event.get("credit_before"), event.get("credit_after"))
            elif kind == "fit":
                found["fits"][event["go"]] = event.get("fit") or {}
            elif kind == "stop" and event.get("stop"):
                found["stopped"] = event.get("go")
        elif kind == "go":
            found["children"][episode] += 1
    return found


def streak(goes: list, test) -> int:
    count = 0
    for go in reversed(goes):
        if not test(go["outcome"]):
            break
        count += 1
    return count


def _built_around(outcome: dict) -> list:
    """What a design go asked its Episode to be built around, wherever the request holds it."""

    for entry in outcome.get("commissioned") or []:
        request = entry.get("request")
        if isinstance(request, dict) and request.get("built_around"):
            return request["built_around"]
    return outcome.get("built_around") or []


def _needs(outcomes: list) -> str:
    """Over every run of a built Episode: how many of the needs asked came back usable, of how many."""

    usable = asked = 0
    for outcome in outcomes:
        if outcome.get("choice") != "run":
            continue
        for entry in outcome.get("commissioned") or []:
            for need in ((entry.get("taken") or {}).get("by_need") or []):
                asked += 1
                usable += bool(need.get("usable"))
    return f"{usable}/{asked}"


def _figure(value) -> str:
    return "blank" if value is None else f"{value:.3g}"


def _table(fit: dict) -> str:
    """What the yield estimator expects of one more go by hand beside one more use of an Episode."""

    lines = fit.get("measures") or {}
    return "; ".join(
        f"{name} established {_figure(line.get('established'))}, next at most {_figure(line.get('upper'))}{', SAYS STOP' if line.get('stop') else ''}"
        for name, line in lines.items()
    ) or "no measure yet"


def _first_design(goes: list, fits: dict) -> str:
    """The go of the root's first design, with what the yield estimator expected on the go before it."""

    for go in goes:
        if go["outcome"].get("choice") == "design":
            return f"go {go['go']} ({_table(fits.get(go['go'] - 1) or {})})"
    return "none"


def _flat(credit: dict) -> int:
    """How many of the root's latest goes in a row added no credit."""

    count = 0
    for go in sorted(credit, reverse=True):
        before, after = credit[go]
        if before is None or after is None or after > before:
            break
        count += 1
    return count


def summary(name: str) -> dict:
    trial = TRIALS[name]
    found = read(trial)
    goes = found["goes"]
    outcomes = [go["outcome"] for go in goes]
    enters = [o for o in outcomes if o.get("choice") == "enter"]
    refusals = sum(1 for o in outcomes if o.get("refused"))
    uses_left = None
    named = next((o for o in outcomes if o.get("choice") == "name_measures" and o.get("measures")), {})
    for limit in named.get("limits") or []:
        if limit.get("unit") == "uses" and limit.get("amount") is not None:
            spent = sum(o.get("spent") or 0 for o in outcomes if o.get("choice") == "carry_out")
            uses_left = limit["amount"] - spent
    last = goes[-1]["go"] if goes else None
    credit = found["credit"].get(last, (None, None))[1] if last else None
    made = {
        "name": name,
        "ended": ended(trial),
        "goes": len(goes),
        "at": round(outcomes[-1].get("at", 0)) if outcomes else 0,
        "credit": credit,
        "enters": len(enters),
        "enters_counted": sum(1 for o in enters if o.get("rows")),
        "rows": sum(len(o.get("rows") or []) for o in enters),
        "truth_steps": sum(1 for o in outcomes if o.get("choice") == "carry_out" and o.get("truth")),
        "uses_left": uses_left,
        "designs": sum(1 for o in outcomes if o.get("choice") == "design"),
        "noted": sum(len(o.get("noted") or []) for o in outcomes if o.get("choice") == "note"),
        "first_uses": sum(1 for o in outcomes if o.get("first_use_of")),
        "built_around": sum(1 for o in outcomes if o.get("choice") == "design" and _built_around(o)),
        "child_sheets": sum(1 for o in outcomes if o.get("choice") == "run" for e in o.get("commissioned") or []
                            for r in (e.get("taken") or {}).get("rows") or [] if r.get("sheet")),
        "flat_goes": _flat(found["credit"]),
        "how_hard": named.get("how_hard"),
        "table": _table(found["fits"].get(last) or {}) if last else "",
        "first_design": _first_design(goes, found["fits"]),
        "needs": _needs(outcomes),
        "runs": sum(1 for o in outcomes if o.get("choice") == "run"),
        "child_goes": sum(found["children"].values()),
        "refusals": refusals,
        "stopped_at": found["stopped"],
        "idle_minutes": None if found["age"] is None else round(found["age"] / 60),
    }
    flags = []
    unusable = streak(goes, lambda o: not o.get("choice") or o.get("rejected") or o.get("too_long") or o.get("refused"))
    ends = streak(goes, lambda o: o.get("choice") == "end")
    if not made["ended"]:
        if unusable >= 10:
            flags.append(f"{unusable} goes in a row unusable or refused")
        if ends >= 8 and (uses_left or 0) > 0:
            flags.append(f"{ends} end goes in a row with {uses_left} uses left")
        if made["enters"] >= 3 and made["enters_counted"] == 0:
            flags.append(f"{made['enters']} enters and none counted")
        if made["goes"] >= 40 and not made["rows"]:
            flags.append("40 goes and no evidence on any measure")
        if made["idle_minutes"] is not None and made["idle_minutes"] >= 45:
            flags.append(f"no new record line for {made['idle_minutes']} minutes")
        if _asta(trial) and (made["goes"] >= 80 or made["at"] >= 5400):
            flags.append("a question with no time limit is still going")
    if refusals:
        flags.append(f"{refusals} firewall refusals at the root")
    if made["ended"] and made["at"] < 1800:
        flags.append("ended within its first 30 minutes")
    if found["stopped"] and (uses_left or 0) > 0:
        flags.append(f"stopped by its stop rule with {uses_left} uses left")
    made["flags"] = flags
    return made


def line(name: str) -> str:
    s = summary(name)
    state = "ENDED" if s["ended"] else "running"
    return (
        f"{name:12} {state:7} goes {s['goes']:3} at {s['at']:6}s credit {s['credit']} | enters {s['enters_counted']}/{s['enters']} "
        f"rows {s['rows']} | truth steps {s['truth_steps']} uses left {s['uses_left']} | designs {s['designs']} runs {s['runs']} "
        f"child goes {s['child_goes']} | noted {s['noted']} first uses {s['first_uses']} designs built around {s['built_around']} "
        f"child sheets taken {s['child_sheets']} | needs back usable {s['needs']} | goes since credit rose {s['flat_goes']} | "
        f"task read as {s['how_hard']} | now {s['table']} | first design {s['first_design']} | idle {s['idle_minutes']} min | "
        f"FLAGS: {'; '.join(s['flags']) or 'none'}"
    )


def grade(name: str) -> str:
    trial = TRIALS[name]
    if not ended(trial):
        return "not ended yet"
    if name == "propylene":
        text = Path(str(trial) + ".out").read_text(encoding="utf-8", errors="replace")
        return text[text.rfind('{\n  "reward"') :][:1500] if '"reward"' in text else text[-600:]
    if _asta(trial):
        row = asta_score(trial)
        return json.dumps(row)[:900] if row else f"not graded yet: grade.sh {trial.parent.parent}"
    reports = sorted((trial / "grade").glob("*grading_report*.json")) if (trial / "grade").is_dir() else []
    if not reports:
        return "no grading report in " + str(trial / "grade")
    report = json.loads(reports[-1].read_text(encoding="utf-8"))
    rows = report.get("competition_reports") or [report]
    keys = ("competition_id", "score", "valid_submission", "submission_exists", "any_medal", "gold_medal", "silver_medal",
            "bronze_medal", "above_median", "gold_threshold", "silver_threshold", "bronze_threshold", "median_threshold", "is_lower_better")
    return json.dumps([{key: row.get(key) for key in keys} for row in rows], indent=1)


def detail(name: str) -> None:
    found = read(TRIALS[name])
    goes, credit, fits = found["goes"], found["credit"], found["fits"]
    print(line(name))
    named = next((g["outcome"] for g in goes if g["outcome"].get("choice") == "name_measures" and g["outcome"].get("measures")), None)
    if named:
        print("measures:", [(m["name"], m["better"], m["without_work"], m["target"]) for m in named["measures"]])
        print("limits:", [(x["name"], x["unit"], x["amount"]) for x in named.get("limits") or []], "| truths:",
              [(t["name"], t["measure"], t["limit"]) for t in named.get("truths") or []])
    print("choices:", dict(collections.Counter(g["outcome"].get("choice") or "UNUSABLE" for g in goes)))
    print("child Episode goes:", dict(found["children"]))
    for go in goes:
        o, n = go["outcome"], go["go"]
        at = round(o.get("at", 0))
        if o.get("choice") == "carry_out" and o.get("truth"):
            before = ((fits.get(n - 1) or {}).get("ways") or {}).get("observed", {})
            print(f" go {n} {at}s ASKED TRUTH {o.get('truth')}: exit {o.get('exit_code')} spent {o.get('spent')} | forecast before: cost "
                  f"{before.get('cost')} gain {before.get('expected_gain')} | {str(o.get('command'))[:80]!r}")
        elif o.get("choice") == "enter":
            rows = [(r.get("measure"), r.get("value"), r.get("lower"), r.get("upper"), r.get("test")) for r in o.get("rows") or []]
            why = [str(w.get("why"))[:110] for w in o.get("written") or []]
            print(f" go {n} {at}s ENTER way={o.get('way')} truth={o.get('truth')} rows={rows} not_counted={why} credit {credit.get(n)}")
        elif o.get("choice") == "note":
            print(f" go {n} {at}s NOTE noted={[i.get('name') for i in o.get('noted') or []]} not_noted={[str(i)[:90] for i in o.get('not_noted') or []]} credit {credit.get(n)}")
        elif o.get("choice") == "design":
            print(f" go {n} {at}s DESIGN built_around={_built_around(o)} credit {credit.get(n)} | before it: {_table(fits.get(n - 1) or {})} | {str(o.get('why'))[:110]}")
        elif o.get("choice") in ("design", "run"):
            print(f" go {n} {at}s {o['choice'].upper()} credit {credit.get(n)} | {str(o.get('why'))[:110]}")
        elif o.get("choice") == "end":
            print(f" go {n} {at}s END still_left={o.get('still_left')}")
        elif not o.get("choice") or o.get("rejected") or o.get("refused") or o.get("too_long"):
            print(f" go {n} {at}s UNUSABLE/REFUSED: {str(o.get('rejected') or o.get('refused') or o.get('too_long'))[:170]}")
    last = fits.get(goes[-1]["go"]) if goes else None
    if last:
        print("latest forecast: time_left", last.get("time_left"),
              {way: {key: value.get(key) for key in ("uses", "expected_gain", "cost", "uses_left", "open")} for way, value in (last.get("ways") or {}).items()})
    print("last 6 goes:", [(g["go"], g["outcome"].get("choice") or "UNUSABLE", str(g["outcome"].get("why"))[:60]) for g in goes[-6:]])
    print("GRADE:", grade(name))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "line"
    if mode == "detail":
        detail(sys.argv[2])
    else:
        if mode == "wait":
            running = [name for name, trial in TRIALS.items() if not ended(trial)]
            until = time.time() + float(sys.argv[2])
            while time.time() < until and running and not any(ended(TRIALS[name]) for name in running):
                time.sleep(15)
        for name in TRIALS:
            print(line(name))
