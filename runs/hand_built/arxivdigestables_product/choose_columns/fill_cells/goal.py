GOAL = (
    "Each given paper's entry on each given column, from the paper's own text, searched, with the distinct facts the "
    "entry states, each resting on the paper's own words: every cell still to fill filled, the cells already filled "
    "kept as they are; and how far the papers' own words show, for each column, the column checks of the scoring its "
    "parent has in use."
)
RESULT = (
    'Two pieces. "columns": each column given as it stands, {"column", "cells", "filled", "of"}, a cell being '
    '{"paper_id", "value", "category", "facts", "no_facts", "source_found"}: "category" the few words naming the '
    'category the paper falls into on the column, the same for every paper in it; "facts" the distinct facts the entry states, each '
    '{"fact", "words": the paper\'s own words given for it, "found": whether code found them in that paper\'s own '
    'text}, "no_facts" why a cell gave none (nothing_there, not_looked or could_not_look), "source_found" whether a '
    'fact of it was found; with "checks", when the column checks were answered of the column '
    "as it stands: for each check and each paper, yes or no, a yes with the paper's own words given for it and "
    'whether code found them in what was shown of that paper. "printed": what the searches of the run printed of '
    "each paper."
)
