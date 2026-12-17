"""Read one ended or running trial from its own record (gpal/record.jsonl) and its grade:  read_trial.py TRIAL
What the root chose, each entry with what it showed of its requirements, how far each measure was established go by go, where it was stopped."""
import collections, json, sys
from pathlib import Path

trial = Path(sys.argv[1])
goes, fits, credit, stop, child = [], {}, {}, None, collections.Counter()
for line in (trial / "gpal" / "record.jsonl").read_text(errors="replace").splitlines():
    try: e = json.loads(line)
    except ValueError: continue
    ep, k = str(e.get("episode")), e.get("event")
    if ep == "root":
        if k == "go": goes.append(e)
        elif k == "fit": fits[e["go"]] = e.get("fit") or {}
        elif k == "credit": credit[e["go"]] = e.get("credit_after")
        elif k == "stop" and e.get("stop"): stop = e["go"]
    elif k == "go":
        o = e["outcome"]
        child[(ep.split("/")[-1], "REFUSED" if o.get("rejected") else (o.get("did") or o.get("choice") or "?"))] += 1
outs = [g["outcome"] for g in goes]
named = next((o for o in outs if o.get("choice") == "name_measures" and o.get("measures")), {})
print("goes", len(goes), "| seconds", round(outs[-1].get("at", 0)) if outs else 0, "| stopped by its stop rule at go", stop)
print("choices:", dict(collections.Counter(o.get("choice") or ("REFUSED" if o.get("rejected") else "OTHER") for o in outs)))
print("measures:", [(m["name"], m["without_work"], m["target"]) for m in named.get("measures") or []],
      "| subject:", named.get("subject"), "| conditions:", [c["name"] for c in named.get("conditions") or []],
      "| handed_in:", [c["name"] for c in named.get("handed_in") or []], "| not found:", [p.get("part") for p in named.get("parts_not_found") or []])
print("child Episode goes:", dict(child))
for g in goes:
    o, n = g["outcome"], g["go"]
    if o.get("choice") == "enter":
        for r in o.get("rows") or []:
            meets = {k: ("shown" if isinstance(v, dict) and v.get("shown_by") or (isinstance(v, dict) and v.get("go")) else (v.get("word") if isinstance(v, dict) else v)) for k, v in (r.get("meets") or {}).items()}
            print(f" go {n} ENTER {r.get('measure')} = {r.get('value')} [{r.get('test')}, certainty {r.get('certainty')}, {r.get('way')}] meets {meets}")
        for w in o.get("written") or []:
            print(f" go {n} enter NOT COUNTED: {str(w.get('why'))[:160]}")
    elif o.get("choice") in ("design", "run", "refine"):
        print(f" go {n} {o['choice'].upper()} {o.get('episode') or [r.get('episode') for r in o.get('runs') or []]}")
    elif o.get("rejected"):
        print(f" go {n} REFUSED: {str(o['rejected'].get('why'))[:200]}")
line = []
for n in sorted(fits):
    ms = fits[n].get("measures") or {}
    line.append(f"{n}:" + ",".join(f"{round(l.get('established') or 0, 2)}" + ("!" if l.get("stop") else "") for l in ms.values()))
print("established by go (! = that measure says stop):", " ".join(line))
last = fits.get(max(fits)) if fits else {}
for name, l in (last.get("measures") or {}).items():
    print(f"at the end, {name}: established {l.get('established')}, next go at most {l.get('upper')}, cost {l.get('continuation_cost')}, stop {l.get('stop')}, {l.get('fulfilled')}, last moved by {l.get('moved_last_by')}")
ways = last.get("ways") or {}
print("ways at the end:", {w: (v.get("goes") if "goes" in v else v.get("uses"), round(v.get("added", 0) or 0, 3)) for w, v in ways.items()}, "| by hand:", {k: (last.get("by_hand") or {}).get(k) for k in ("goes", "added", "expected_gain")})
cmds = [o for o in outs if o.get("choice") == "carry_out"]
print("last commands:", [o["command"][:70].replace("\n", " ") for o in cmds[-4:]])
graded = trial.parent.parent / "grade" / "score.json"  # AstaBench's grade.sh: one row a sample, the trial being <run>/trials/<id>
if graded.exists():
    row = next((r for r in json.loads(graded.read_text())["samples"] if r["id"] == trial.name), {})
    print("GRADE:", json.dumps({"answer": row.get("answer"), "scores": row.get("scores"), "error": row.get("error")}))
reports = sorted((trial / "grade").glob("*grading_report*.json")) if (trial / "grade").is_dir() else []
if reports:
    rep = json.loads(reports[-1].read_text()); rows = rep.get("competition_reports") or [rep]
    print("GRADE:", json.dumps([{k: r.get(k) for k in ("score", "valid_submission", "submission_exists", "any_medal", "above_median", "median_threshold", "bronze_threshold", "is_lower_better")} for r in rows]))
