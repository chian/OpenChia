LESSON = {
    "topic": "Groups for a comparison of residues, built by code: one per product candidate, the target in none",
    "use_when": "sequences of several candidates (gene families, products) are to be compared column by column and the groups must be fixed by code from the reference sequences the candidates hold, never chosen by a model",
    "files": ("task.py",),
    "says": (
        "build_groups takes members ({sequence identifier: product}), the target's identifier and the identifiers the alignment holds, and gives back [{'label', 'product', 'ids'}], one group per product, ordered by the sorted product names and labelled group_01, group_02, and so on; the ids are sorted so the group file does not depend on the order the aligner wrote. "
        "The target is in no group, because it is the sequence being placed and the groups are what it is compared with. A member the alignment does not hold is left out, and a product with fewer than MINIMUM_GROUP_SIZE (2) sequences makes no group. "
        "The labels are written by code because the service cuts a label at its last '/' and a product name can hold one (CspB/CspG/CspI); the sheet keeps each label's product. "
        "MINIMUM_GROUP_SIZE is a setting of the code that builds groups: no decision of an Episode turns on it. "
        "Count the groups before launching: MINIMUM_GROUPS (2) is the fewest groups an alignment may have to be offered for the job; an alignment with fewer is not listed as one the job can take."
    ),
    "shows": "from function_library.tools.bvbrc_metacats_analysis import build_groups\ngroups = build_groups({'r1': 'P', 'r2': 'P', 's1': 'Q', 's2': 'Q', 't': 'P'}, 't', ['t', 'r1', 'r2', 's1', 's2'])\nprint(groups)",
    "runs": "python",
}
