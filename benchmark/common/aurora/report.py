"""The scores and the token use of a job of many problems: report.py RESULTS_FOLDER
One table over the benchmarks, then report.json beside the results with every problem. Standard library only."""
import collections
import json
import sys
from pathlib import Path

NAMES = ("input_tokens", "output_tokens", "reasoning_tokens", "total_tokens")
root = Path(sys.argv[1])


def gateway(path):
    total = collections.Counter()
    if path.is_file():
        for line in path.open(encoding="utf-8", errors="replace"):
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict) and "attempt" not in entry and not entry.get("refused"):
                total["requests"] += 1
                for name in NAMES:
                    total[name] += (entry.get("usage") or {}).get(name) or 0
    return total


def number(value):
    """A score as one number: what a scorer calls C or I, a number, or the mean of a scorer's several numbers."""
    if isinstance(value, dict):
        parts = [number(v) for v in value.values()]
        parts = [p for p in parts if p is not None]
        return sum(parts) / len(parts) if parts else None
    if isinstance(value, bool) or isinstance(value, (int, float)):
        return float(value)
    return {"C": 1.0, "I": 0.0, "P": 0.5, "N": 0.0}.get(value)


problems = []
for line in (root / "problems.tsv").read_text().splitlines():
    task, problem = line.split("\t")
    bench = task.split("@")[1]
    name = "".join(c if c.isalnum() or c in "_.-" else "_" for c in f"{bench}.{problem}")
    folder = root / "asta" / name
    own = {"benchmark": bench, "problem": problem, "score": None, "detail": None, "judge": {}, "seconds": None, "tokens": sum((gateway(g) for g in folder.glob("trials/*/gateway.log")), collections.Counter())}
    if (folder / "outcome.json").is_file():
        out = json.loads((folder / "outcome.json").read_text())
        own["judge"] = {m: u for m, u in out["usage"].items() if "inkling" not in m}
        for s in out["samples"]:
            own["detail"], own["seconds"] = s["scores"], (s.get("run") or {}).get("seconds")
            own["score"] = number(next(iter(s["scores"].values()))) if s["scores"] else None
            own["error"] = s["error"]
    problems.append(own)
for line in (root / "mle.txt").read_text().split():
    name = f"{line.rpartition('.')[0]}-{line.rpartition('.')[2]}"
    folder = root / "mle" / name
    own = {"benchmark": "mle_bench (training problems)", "problem": name, "score": None, "detail": None, "judge": {}, "seconds": None, "tokens": gateway(folder / "gateway.log")}
    # The seconds the run has run are what its setup kept (used); the grade is the benchmark's report alone.
    if (folder / "used").is_file():
        own["seconds"], own["detail"] = int((folder / "used").read_text() or 0), "to be continued"
    if (folder / "grade.json").is_file():
        g = json.loads((folder / "grade.json").read_text())
        own.update(score=float(bool(g["any_medal"])), detail=g)
    problems.append(own)

print("| benchmark | problems | scored | mean score | model requests | input tokens | output tokens | judge tokens |")
print("|---|---|---|---|---|---|---|---|")
everything = collections.Counter()
for bench in dict.fromkeys(p["benchmark"] for p in problems):
    these = [p for p in problems if p["benchmark"] == bench]
    scored = [p["score"] for p in these if p["score"] is not None]
    used = sum((p["tokens"] for p in these), collections.Counter())
    judge = sum(u.get("total_tokens", 0) for p in these for u in p["judge"].values())
    everything.update(used); everything["judge"] += judge
    mean = f"{sum(scored) / len(scored):.3f}" if scored else "-"
    print(f"| {bench} | {len(these)} | {len(scored)} | {mean} | {used['requests']:,} | {used['input_tokens']:,} | {used['output_tokens']:,} | {judge:,} |")
print(f"| all | {len(problems)} | {sum(p['score'] is not None for p in problems)} | | {everything['requests']:,} | {everything['input_tokens']:,} | {everything['output_tokens']:,} | {everything['judge']:,} |")
print("\nThe MLE-bench score is the share of graded problems whose score would have earned a medal on the competition's leaderboard.")
(root / "report.json").write_text(json.dumps(problems, indent=1, default=str))
