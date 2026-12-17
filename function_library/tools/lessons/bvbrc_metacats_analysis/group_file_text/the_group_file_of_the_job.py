LESSON = {
    "topic": "The group file the job reads: a header, then one line per grouped sequence",
    "use_when": "groups of sequences must be handed to an analysis service as a tab-separated file of identifier and group label",
    "files": ("task.py",),
    "says": (
        "group_file_text gives the text of the group file: the header line Seq_ID<TAB>group, then one line per sequence of every group, the identifier and the group's label. "
        "Give it the groups of build_groups. The same groups always give the same text, since build_groups orders them and their ids, so a hash of the text can name the job's input."
    ),
    "shows": "from function_library.tools.bvbrc_metacats_analysis import group_file_text\ngroups = [{'label': 'group_01', 'product': 'P', 'ids': ['r1', 'r2']}]\nprint(group_file_text(groups))",
    "runs": "python",
}
