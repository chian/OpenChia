GOAL = (
    "A comparison table of the given papers, one row a paper and one column a dimension that compares them, of the "
    "number of columns the task asks for, whose columns, taken together, best serve what a table with this caption "
    "is for: found by working out what the table is for and writing from that purpose, on the task's own words, the "
    "checks a table is scored by, exploring the papers' full text for the aspects on which they can be set side by "
    "side, holding working columns, each filled once from the papers, every entry with the facts it states and the "
    "paper's own words each rests on and the category the paper falls into on the column, putting tables together "
    "from them, each scored by how much each column establishes from the papers (the facts its cells state that the "
    "papers' words show, each piece of evidence counted once, by how far the column checks are shown for each "
    "entry) times how well the column sorts the papers into groups by their categories, and handing in the table "
    "that scores highest."
)
RESULT = (
    'Two pieces. "table": the table in the form the task asks for, {"cell_values": [{"paper_id", "column_name", '
    '"cell_value": "<category>: <entry>", or the entry alone when the cell names no category}, ...]}, the best table assembled of the number of columns asked for. "columns_judged": the working '
    "columns, each with what code counted it as (a starting column, a part of a held column, a replacement), its "
    "cells with their facts and its answers to the column checks, paper by paper; and every table assembled from "
    "them, with its score, which has no most (filled x the sum over its columns of grouping x the sum over the "
    "column's cells of amount x shown), the scoring it was "
    'made under and the answers to the table checks. With them, whatever of these the run holds: "purpose", what the table is '
    'for as last said; "scoring", the scoring in use; "aspects", what the explorations found.'
)
