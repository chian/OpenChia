MEANING = (
    "How far the papers' aspects are established, from 0 toward 1, which it never reaches. An aspect counts by the "
    "papers it holds checked words from: words of that paper, given with the aspect on an entry that says the paper "
    "has something on it, that code found in the passages a search printed of that paper while no search made by "
    "then had printed them of another paper. Words once found for a paper stay found, whatever a later search prints. "
    "An aspect with checked words from n "
    "papers counts 1 - 0.5^n: half for its first paper, a quarter more for its second, an eighth for its third, so "
    "each further paper adds less and an aspect held in every paper counts nearly 1. With W the sum over aspects, "
    "credit = 1 - 0.5^(W / 2): every two aspects held in many papers halve what is left, so each further aspect adds "
    "less than the one before. A paper the parent already holds found words from, on an aspect it passed as known, "
    "is not counted when found again (a paper new to that aspect is); an entry that says its paper has nothing on "
    "the aspect is a finding of nothing_there for that paper and is not counted. Entries whose words were not found, "
    "aspects named twice under one name, and the same "
    "words given again add nothing; a search that came to nothing, or failed, adds nothing of itself. Entries are "
    "only ever added, and words once found stay found, so credit never falls."
)


def established(aspects):
    """1 - 0.5^(W / 2), W the sum over aspects of 1 - 0.5^n, n the papers an aspect counts for."""
    held = sum(1.0 - 0.5 ** len(aspect["papers_counted"]) for aspect in aspects)
    return 1.0 - 0.5 ** (held / 2.0)


def credit(summary):
    return established(summary["aspects"])
