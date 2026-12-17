# The two shares of the credit of a run that is given column checks, together 1.
FILLED, CHECKED = 0.6, 0.4

MEANING = (
    "How much of what the run was given to do is established, from 0 to 1, in two shares. Filled, 0.6: the share, of "
    "the cells that were to fill when the run began (one for each paper and column given, less those the parent "
    "already held filled), that are filled now: the entry states at least one fact whose words stand in that "
    "paper's own text (its title, abstract, a page this run read of that paper, the words the parent's aspects hold as found for it, or, for a column that "
    "is a part of a held column, that column's found words for the paper) and in no other paper's. A cell once "
    "filled is kept as it is, with every fact given with it, so this share only rises; how much a cell's facts count "
    "in a table is its parent's to count, when it puts a table together. Checked, 0.4: the share of the columns given whose column checks are answered of the column "
    "as it stands, paper by paper, each yes with the paper's own words that show it. What the answers are does not "
    "change this share: what the run establishes is how far the papers show each check for each column, and whether "
    "a column is one for the table is its parent's to weigh, by the score of a table it is put into. Filling has the "
    "larger share because it is the work that needs the searching, over many goes; having the checks answered is "
    "one step, paid enough that it is worth taking before the run ends. A run given no column check has nothing to "
    "check, and its credit is the share filled alone. A search or a read earns nothing of itself: it counts through the cells it lets state a fact on a paper's own words. The credit is the best established so far and "
    "never falls: when a column's entries change after its checks were answered, those answers are of its earlier "
    "entries, and what was established is not taken back."
)


def counts(filled, answered):
    """What a run stands at: ``filled``, the share filled of the cells that were to fill; ``answered``, the share of
    the columns whose checks are answered as they stand, or None when the run was given no column check."""
    return filled if answered is None else FILLED * filled + CHECKED * answered


def credit(summary):
    return summary["established"]
