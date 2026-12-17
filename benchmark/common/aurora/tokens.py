"""What the gateway logs named add up to, as one JSON line: tokens.py GATEWAY_LOG..."""
import json, sys
names = ("input_tokens", "cached_tokens", "output_tokens", "reasoning_tokens", "total_tokens")
total = dict.fromkeys(("requests", "answered", "with_counts", *names), 0)
for path in sys.argv[1:]:
    try:
        lines = open(path, encoding="utf-8", errors="replace")
    except OSError:
        continue
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if not isinstance(entry, dict) or "attempt" in entry or entry.get("refused"):
            continue
        total["requests"] += 1
        total["answered"] += entry.get("status") == 200
        usage = entry.get("usage")
        if isinstance(usage, dict):
            total["with_counts"] += 1
            for name in names:
                if isinstance(usage.get(name), int):
                    total[name] += usage[name]
print(json.dumps(total))
