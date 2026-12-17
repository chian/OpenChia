LESSON = {
    "topic": "Reading an aligned FASTA into rows of identifier and aligned sequence",
    "use_when": "an alignment held as FASTA text must be read into rows keyed by sequence identifier before groups are built, an alignment is cut down, or a result is read against its columns",
    "files": ("task.py",),
    "says": (
        "parse_alignment gives back [(identifier, aligned sequence)] in the order of the file; the identifier is the first word of the header line and a sequence written over several lines is joined. "
        "Use it on the held alignment before build_groups, derived_alignment or grade, which all take these rows. "
        "It raises ValueError (alignment_rows_must_have_distinct_names_and_one_length) when two rows share an identifier or the rows are not all of one length, so a text that is not a true alignment is refused loudly instead of read."
    ),
    "shows": "from function_library.tools.bvbrc_metacats_analysis import parse_alignment\nrows = parse_alignment('>a x\\nAC-G\\n>b\\nACCG\\n')\nprint(rows)",
    "runs": "python",
}
