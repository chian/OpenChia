MEANING = (
    "How well the need is established, from 0 toward 1, which it never reaches. Each paper counts once (findings "
    "given under the same address, or under the same title, are one paper), at the best "
    "of its distinct new findings, by how much of what is needed the finding's quoted words show, as the model "
    "judged it from 0 to 1 when it kept them. With n the sum over papers, credit = 1 - 0.5^n, so each further paper "
    "that shows all of the need adds half of what is left, and one that shows part of it adds that share of it. A "
    "finding is not new when the parent holds it already, and not distinct when its quoted words hold, or are held "
    "in, those of another, so the same evidence kept again, with a shorter or longer span or under another address, earns "
    "nothing; a search that found nothing earns nothing. Findings are only ever added, so credit never falls."
)


def _title(finding):
    return " ".join(str(finding.get("title", "")).casefold().split())


def papers(findings):
    """The findings grouped by paper: two findings are of one paper when they give the same address or the same title."""
    groups = []
    for f in findings:
        joined = [g for g in groups if any(f["url"] == h["url"] or (_title(f) and _title(f) == _title(h)) for h in g)]
        merged = [f] + [h for g in joined for h in g]
        groups = [g for g in groups if all(g is not j for j in joined)] + [merged]
    return groups


def credit(summary):
    return 1.0 - 0.5 ** sum(max(f["bears"] for f in group) for group in papers(summary["distinct"]))
