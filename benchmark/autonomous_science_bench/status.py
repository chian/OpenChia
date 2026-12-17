"""Where each trial of the Autonomous Science Bench stands, read from its record, its gateway log and the room's own
files; and its grade once grade.sh has graded it.

    python benchmark/autonomous_science_bench/status.py [--json]

Trials made before setup and grading were two steps kept their times and the runner's output beside the trial
(TRIAL.started, TRIAL.ended, TRIAL.exit, TRIAL.out, the grade at the end of TRIAL.out); those are read when the
room's files are not there.
"""

from __future__ import annotations

import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

def _places() -> dict[str, str]:
    """places.sh, where the suite's outside things are said once, read as its NAME=VALUE lines."""

    lines = (Path(__file__).resolve().parent / "places.sh").read_text().splitlines()
    return dict(line.split("=", 1) for line in lines if "=" in line and not line.startswith("#"))


TRIALS = Path(_places()["RUNS"]) / "trials"
QUIET_MINUTES = 15
SEGMENT = re.compile(r"\n|;|&&|\|\||\|")


def parse_lines(text: str) -> list[dict]:
    """The JSON objects of a JSON-lines text; a line that does not parse (a half-written last line of a live file) is skipped."""

    out = []
    for line in text.splitlines():
        try:
            value = json.loads(line)
        except ValueError:
            continue
        if isinstance(value, dict):
            out.append(value)
    return out


def read_lines(path: Path) -> list[dict]:
    return parse_lines(path.read_text(errors="replace")) if path.is_file() else []


def grade(trial: Path) -> dict | None:
    """The reward and metrics grade.sh wrote; for an older trial, those the benchmark's runner printed last."""

    graded = trial / "grade" / "grade.json"
    if graded.is_file():
        try:
            return json.loads(graded.read_text())
        except ValueError:
            return None
    out = Path(f"{trial}.out")
    text = out.read_text(errors="replace") if out.is_file() else ""
    start = text.rfind('{\n  "reward"')
    if start < 0:
        return None
    try:
        return json.loads(text[start:])
    except ValueError:
        return None


def ran_commands(rows: list[dict]) -> list[dict]:
    """Every command a tool actually ran and returned: run_command's, and each entry a sitting reports in its "commands"."""

    ran = []
    for r in rows:
        if r.get("event") != "tool_return" or not isinstance(r.get("returned"), dict):
            continue
        base = {"episode": r.get("episode"), "go": r.get("go")}
        returned = r["returned"]
        if r.get("tool") == "run_command" and isinstance(returned.get("command"), str):
            ran.append({**base, "command": returned["command"], "exit_code": returned.get("exit_code"), "output": str(returned.get("output", ""))})
        elif r.get("tool") == "sitting":
            for entry in returned.get("commands") or []:
                if isinstance(entry, dict) and isinstance(entry.get("command"), str):
                    ran.append({**base, "command": entry["command"], "exit_code": entry.get("exit_code"), "output": str(entry.get("output", ""))})
    return ran


def _segments(command: str, verb: str) -> list[str]:
    """The pieces of a shell command that begin with `asb <verb>`."""

    return [s.strip() for s in SEGMENT.split(command) if re.match(rf"\s*asb\s+{verb}\b", s)]


def accepted_round(c: dict) -> bool:
    return any(not re.search(r"(--help|\s-h\b)", s) for s in _segments(c["command"], "run")) and "accepted" in c["output"].lower()


def delivered_at(c: dict) -> bool:
    return c["exit_code"] == 0 and any("--validate-only" not in s and not re.search(r"(--help|\s-h\b)", s) for s in _segments(c["command"], "deliver"))


def gateway_counts(gateway: list[dict]) -> dict:
    """Model requests are the POSTs to .../responses the gateway did not refuse; a retry-attempt line is not a request."""

    asked = [g for g in gateway if str(g.get("path", "")).endswith("/responses") and not g.get("refused")
             and "attempt" not in g and g.get("method", "POST") == "POST"]
    return {"model_calls": len(asked), "model_failures": sum(1 for g in asked if g.get("status") != 200)}


def episodes_report(rows: list[dict]) -> dict:
    designed = [{"episode": r["outcome"].get("episode"), "go": r.get("go")} for r in rows
                if r.get("event") == "go" and r.get("episode") == "root" and isinstance(r.get("outcome"), dict) and r["outcome"].get("choice") == "design"]
    runs: dict[tuple, dict] = {}
    for r in rows:
        ep = str(r.get("episode", "root"))
        if ep.startswith("root/") and ep != "root/design_child":
            run = runs.setdefault((ep.split("/", 1)[1], r.get("run")), {"episode": ep.split("/", 1)[1], "goes": 0, "credit": None, "ended_by": None, "stopped": False})
            if r.get("event") == "go":
                run["goes"] += 1
            if r.get("event") == "credit":
                run["credit"] = r.get("credit_after")
            if r.get("event") == "stop" and r.get("stop"):
                run["stopped"] = True
            if r.get("event") == "end":
                run["ended_by"], run["credit"] = r.get("ended_by"), r.get("credit", run["credit"])
    for run in runs.values():
        run["ended_by"] = run["ended_by"] or ("yield_stop" if run["stopped"] else "no end seen")
        del run["stopped"]
    built = []
    for d in designed:
        its = [v for (name, _), v in runs.items() if name == d["episode"]]
        built.append({**d, "ran": bool(its), "runs": its})
    return {"designed": built}


def one(trial: Path, now: float | None = None) -> dict:
    now = time.time() if now is None else now
    record = trial / "gpal" / "record.jsonl"
    rows = read_lines(record)
    root = [r for r in rows if r.get("episode") == "root"]
    outcomes = [r for r in root if r.get("event") == "go" and isinstance(r.get("outcome"), dict)]
    choices = Counter(str(r["outcome"].get("choice")) for r in outcomes)
    ran = ran_commands(rows)
    room = trial / "wall"
    started, ended, exit_file = ((room / s) if (room / "started").is_file() else Path(f"{trial}.{s}") for s in ("started", "ended", "exit"))
    until = int(ended.read_text()) if ended.is_file() else now
    last_line_at = record.stat().st_mtime if record.is_file() else (trial.stat().st_mtime if trial.is_dir() else now)
    quiet = round((now - last_line_at) / 60)
    result_file = trial / "gpal" / "result.json"
    try:
        result = json.loads(result_file.read_text()) if result_file.is_file() else None
    except ValueError:
        result = None
    end = next((r for r in reversed(root) if r.get("event") == "end"), None)
    stop = next((r for r in reversed(root) if r.get("event") == "stop" and r.get("stop")), None)
    ended_by = (end or result or {}).get("ended_by") or ("yield_stop" if stop else None)
    gpal_goes = (end or result or {}).get("goes") or (stop or {}).get("go") or (max((r["go"] for r in outcomes), default=None))
    g = grade(trial)
    campaign = ((g or {}).get("metrics") or {}).get("campaign") or {}
    accepted = [c["go"] for c in ran if accepted_round(c)]
    deliveries = [c["go"] for c in ran if delivered_at(c)]
    measures = ((result or {}).get("report") or {}).get("found", {}).get("measures", [])
    enters = [{"go": r["go"], "from_go": r["outcome"].get("from_go"),
               "rows": [{k: x.get(k) for k in ("measure", "test", "value", "lower", "upper") if k in x} for x in r["outcome"].get("rows") or []],
               "written": [{k: x.get(k) for k in ("measure", "value", "why") if k in x} for x in r["outcome"].get("written") or []]}
              for r in outcomes if r["outcome"].get("choice") == "enter"]
    credits = [{"go": r["go"], "before": r.get("credit_before"), "after": r.get("credit_after")} for r in root
               if r.get("event") == "credit" and r.get("credit_before") != r.get("credit_after")]
    return {
        "trial": trial.name, "over": ended.is_file(),
        "minutes": round((until - int(started.read_text())) / 60) if started.is_file() else None,
        "exit_code": exit_file.read_text().strip() if exit_file.is_file() else None,
        "minutes_since_last_record_line": quiet,
        "no_sign_of_life": (not ended.is_file()) and quiet > QUIET_MINUTES,
        "gpal": {"ended_by": ended_by, "at_go": gpal_goes, "credit": (end or result or {}).get("credit"), "result_json": result is not None},
        "root_goes": len(outcomes), "choices": dict(choices),
        "rounds": {"accepted_at_go": accepted, "count_from_record": len(accepted),
                   "stages_completed": campaign.get("stages_completed") if g else None},
        "delivery": {"delivered_at_go": deliveries, "delivered_from_record": bool(deliveries),
                     "deliverables_submitted": campaign.get("deliverables_submitted") if g else None},
        **gateway_counts(read_lines(trial / "wall" / "gateway.log")),
        "enters": enters, "root_credit_changes": credits,
        **episodes_report(rows),
        "measures": [{"name": m.get("name"), "root_last_value": (m.get("stands") or {}).get("stands_at"), "stands": m.get("stands")} for m in measures],
        "grade": g,
    }


def how_it_stands(row: dict) -> str:
    if row["over"]:
        return "over"
    if row["no_sign_of_life"]:
        return f"killed or crashed? no sign of life for {row['minutes_since_last_record_line']} minutes"
    return "running"


def text_block(row: dict) -> str:
    g, gp = row["grade"], row["gpal"]
    r, d = row["rounds"], row["delivery"]
    lines = [f"{row['trial']}: {how_it_stands(row)}; minutes {row['minutes']}; exit code {row['exit_code']}"]
    lines.append(f"  GPAL ended_by {gp['ended_by']} at go {gp['at_go']}, credit {gp['credit']}" if gp["ended_by"] else "  GPAL: no end in the record yet")
    lines.append(f"  root goes {row['root_goes']} {row['choices']}; model requests {row['model_calls']} ({row['model_failures']} failed)")
    rounds = f"rounds accepted: {r['count_from_record']} at go {r['accepted_at_go']}"
    deliv = f"delivered: {d['delivered_from_record']}" + (f" at go {d['delivered_at_go']}" if d["delivered_at_go"] else "")
    if g:
        rounds += f" (grade: stages_completed {r['stages_completed']})"
        deliv += f" (grade: deliverables_submitted {d['deliverables_submitted']})"
    lines.append(f"  {rounds}; {deliv}")
    for e in row["designed"]:
        runs = "; ".join(f"run: credit {x['credit']}, goes {x['goes']}, ended_by {x['ended_by']}" for x in e["runs"])
        lines.append(f"  Episode designed at go {e['go']}: {e['episode']} - " + (runs if e["ran"] else "never run"))
    for e in row["enters"]:
        rows = "; ".join(json.dumps(x) for x in e["rows"]) or "no rows"
        lines.append(f"  enter at go {e['go']} (from go {e['from_go']}): rows {rows}")
        for w in e["written"]:
            lines.append(f"    only written: {w.get('measure')} = {w.get('value')} because {w.get('why')}")
    lines.append("  root credit after each change: " + (", ".join(f"go {c['go']}: {c['after']}" for c in row["root_credit_changes"]) or "no change yet"))
    for m in row["measures"]:
        lines.append(f"  measure {m['name']}: root's last value {m['root_last_value']}")
    if g:
        lines.append(f"  grade reward {g.get('reward')} metrics " + json.dumps(g.get("metrics"))[:600])
    return "\n".join(lines)


def all_trials() -> list[dict]:
    rows = []
    for trial in sorted(p for p in TRIALS.iterdir() if p.is_dir()) if TRIALS.is_dir() else []:
        try:
            rows.append(one(trial))
        except Exception as fault:  # one trial's fault must not stop the others
            rows.append({"trial": trial.name, "fault": f"{type(fault).__name__}: {fault}"})
    return rows


if __name__ == "__main__":
    found = all_trials()
    if "--json" in sys.argv[1:]:
        print(json.dumps(found, indent=2))
    else:
        print("\n\n".join(text_block(r) if "fault" not in r else f"{r['trial']}: could not be read ({r['fault']})" for r in found))
