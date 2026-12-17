LESSON = {
    "topic": "Cutting an alignment to the sequences of the groups, with every column kept",
    "use_when": "an alignment is to be given to an analysis that treats any sequence in no group as a group of its own, so the alignment must hold exactly the grouped sequences and its column numbers must still be the held alignment's",
    "files": ("task.py",),
    "says": (
        "derived_alignment gives the aligned FASTA of the rows whose identifier is in a group, with every column of the held alignment kept. The target's row, and any sequence of no group, are left out. "
        "It is cut this way because the service makes a sequence of no group a group of its own, which adds a group column and changes the statistics; leaving the target in would be that. "
        "The columns are kept whole so a position the service reports is a 1-based column of the held alignment, which is what grade reads the target's residue at."
    ),
    "shows": "from function_library.tools.bvbrc_metacats_analysis import derived_alignment\nrows = [('t', 'AC-G'), ('r1', 'ACCG'), ('x', 'AAAA')]\ngroups = [{'label': 'group_01', 'product': 'P', 'ids': ['r1']}]\nprint(derived_alignment(rows, groups))",
    "runs": "python",
}
