"""Check the hand-built ArxivDIGESTables tree that says what a table is for and explores the papers before choosing
its columns, without a benchmark run: every folder loads, and the library's prebuilt tests of each folder (static and
scripted), every file taken as changed.

    PYTHONPATH=. .venv/bin/python -B runs/hand_built/arxivdigestables_purpose/check_folders.py
"""

import asyncio
import json
from pathlib import Path

from gpal.episodic_workflow.episode_support.folder_tests import tests_after_change
from episode_runtime.episode_folder import problems

HERE = Path(__file__).resolve().parent
ROOT = HERE / "choose_columns"
FILL = ROOT / "fill_cells"
EXPLORE = ROOT / "find_aspects"
STATEMENT = (
    "We would like you to build a table that has each paper as a row and, as each column, a dimension that compares "
    "between the papers.\nPlease create a table that compares and contrasts the given papers,\nthat would satisfy the "
    "following caption: Comparison of receivers.\nMake sure that the table has 2 dimensions which are phrases\nthat "
    "can compare multiple papers, and 2 papers as rows.\n\n\nPaper 101 title: A\nPaper 101 abstract: About A.\n\n"
    "Paper 202 title: B\nPaper 202 abstract: About B.\n\nThe answer is the whole content of the file answer.txt in "
    "the working folder when the run ends."
)
TASK = STATEMENT.split("\n\n\n")[0]
PAPERS = [{"paper_id": "101", "title": "A", "abstract": "About A."}, {"paper_id": "202", "title": "B", "abstract": "About B."}]
PURPOSE = "a survey's table, made by its authors, for readers choosing between receivers"
ASPECTS = [{"aspect": "Receiver", "papers": [{"paper_id": "101", "quote": "a coherent receiver", "has": "coherent", "words_found": True}]}]
# The form of a scoring only: what a check asks is written by the root's model, from the purpose, in a run.
SCORING = {"number": 1, "column_checks": ["<a yes-or-no question asked of every column>", "<another>"],
           "table_checks": ["<a yes-or-no question asked of the whole filled table>"]}
MESSAGES = {
    ROOT: {"settle": "the task the statement gives", "for": "This is the whole run. Your report is the run's result.",
           "asked": ["table", "columns_judged"], "given": {"task": STATEMENT}},
    # A filling as the root's own code gives it: one new column, and one held column given again, a cell of it
    # already filled, with the column it is a part of.
    FILL: {"settle": "what each paper says on each of these new columns, every cell filled once from the paper's own text; and how each column does on the column checks",
           "for": "holding these columns among the working columns, each with its cells and its answers to the column checks, to put tables together from",
           "asked": ["columns", "printed"],
           "given": {"task": TASK, "caption": "Comparison of receivers", "papers": PAPERS,
                     "columns": [{"name": "Receiver", "asks": "which receiver"},
                                 {"name": "Objective", "asks": "what is optimised", "parent": 1,
                                  "cells": [{"paper_id": "101", "value": "A", "facts": [{"fact": "it is about A", "words": "About A.", "found": True}], "source_found": True}],
                                  "part_of": {"number": 1, "name": "Aim", "asks": "what the paper aims at",
                                              "cells": [{"paper_id": "101", "value": "A", "facts": [{"fact": "it is about A", "words": "About A.", "found": True}], "source_found": True}]}}],
                     "purpose": PURPOSE, "scoring": SCORING, "aspects": ASPECTS}},
    EXPLORE: {"settle": "the aspects on which these papers can be set side by side, found in their full text, each with each paper's own words on it",
              "for": "choosing the columns of a comparison table of these papers, for the table's caption, with what the papers themselves say in view",
              "asked": ["aspects"],
              "given": {"task": TASK, "caption": "Comparison of receivers", "papers": PAPERS, "purpose": PURPOSE,
                        "explore": "how each paper receives", "known": ASPECTS}},
}


async def main():
    for folder, message in MESSAGES.items():
        print(f"=== {folder.relative_to(HERE)}")
        print("problems:", problems(folder))
        result = await tests_after_change(folder, message, None)
        print("levels:", json.dumps(result["levels"]))
        for name, entry in result["results"].items():
            share = entry.get("share")
            if share != 1.0:
                print(f"- {name}: share {share}", json.dumps({key: value for key, value in entry.items() if key != "share"}, ensure_ascii=False)[:3000])
        print("not made:", json.dumps(result["not_made"], ensure_ascii=False))


asyncio.run(main())
