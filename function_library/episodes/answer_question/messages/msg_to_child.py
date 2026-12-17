def msg_to_child(child, summary, request):
    if child == "think":
        missing = (summary["judged"] or {}).get("answered_no")
        return {
            "settle": "the points the answer should make, the report as it can be written from the findings, and what evidence is still needed",
            "for": "a report every sentence of which that says something cites a finding; goals it asks are sent to be found, and what comes back is shown to the next thinking",
            "asked": ["points", "sections", "goals"],
            "given": {"question": summary["question"], "points": summary["points"], "findings": summary["findings"], "sections": summary["sections"],
                      "goals": [{k: g[k] for k in ("id", "point", "need", "outcome")} for g in summary["goals"]],
                      "task_statement": summary["statement"],
                      **({"what_the_stand_in_judge_found_missing_in_the_report_handed_in": missing} if missing else {})},
        }
    goal = next(g for g in summary["goals"] if g["id"] == request["goal"])
    already = [{k: f[k] for k in ("shows", "quote", "url", "title", "bears") if k in f} for f in summary["findings"] if f["goal"] == goal["id"]]
    return {
        "settle": f"evidence in the literature for: {goal['need']}",
        "for": "a report answering the question below: each finding becomes a sentence of the report citing it, words quoted from the paper",
        "asked": ["findings"],
        "given": {"question": summary["question"], "need": goal["need"],
                  **({"earlier_runs_for_this_need": goal["runs"]} if goal["runs"] else {}),
                  **({"findings_already_kept_for_this_need": already} if already else {})},
    }
