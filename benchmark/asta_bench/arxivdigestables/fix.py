"""A fix of the benchmark's own ArxivDIGESTables code, made on our side: the solver (solver.py) calls apply() with each
sample's tools, and says in the trial's fixes.txt and the sample's metadata (run.fixes) when it applied.

The benchmark's wrapper (astabench/evals/arxivdigestables/task.py, inner_snippet_search) sends paper_ids to the Asta
service as a list, and the service takes paper_ids as one comma-separated string, so it refused every call.
"""

from __future__ import annotations

import functools

SAID = (
    "Fixed on our side (benchmark/asta_bench/arxivdigestables/fix.py), not in the benchmark: the ArxivDIGESTables "
    "snippet_search bug. The benchmark's wrapper (astabench/evals/arxivdigestables/task.py, inner_snippet_search) "
    "sends paper_ids to the Asta service as a list, and the service takes paper_ids as one comma-separated string, "
    "so it refused every call. The one change: in the wrapper's call to the Asta snippet_search tool, a list given as "
    "paper_ids is joined into one comma-separated string. The wrapper's id filtering, its limit to the task's own "
    "papers, every other argument and every other tool are unchanged."
)


def _paper_ids_joined(search):
    # Every later sample's wrapper is made from the tool this wraps (ToolDef(snippet_tool) in the benchmark's own
    # setup), so it carries the original's name, description, signature and registry entry.
    @functools.wraps(search)
    async def call(**arguments):
        if isinstance(arguments.get("paper_ids"), list):
            arguments["paper_ids"] = ",".join(arguments["paper_ids"])
        return await search(**arguments)

    call.joins_paper_ids = True
    return call


def apply(tools) -> str | None:
    """SAID when ``tools`` hold the wrapper, whose one call into the Asta tool is then fixed; None otherwise. The
    wrapper itself still runs as written: only the Asta tool it calls, held in its closure, is wrapped, once for the
    harness run, since every sample's wrapper shares it."""

    found = False
    for tool in tools:
        code = getattr(tool, "__code__", None)
        if code is None or code.co_name != "inner_snippet_search" or "snippet_tool" not in code.co_freevars \
                or not code.co_filename.endswith("/arxivdigestables/task.py"):
            continue
        cell = tool.__closure__[code.co_freevars.index("snippet_tool")]
        if not getattr(cell.cell_contents, "joins_paper_ids", False):
            cell.cell_contents = _paper_ids_joined(cell.cell_contents)
        found = True
    return SAID if found else None
