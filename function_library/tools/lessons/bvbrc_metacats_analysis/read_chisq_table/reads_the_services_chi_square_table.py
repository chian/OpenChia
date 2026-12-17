LESSON = {
    "topic": "Reading the service's chi-square table of significant positions",
    "use_when": "the chi-square result file of a position-by-group comparison has been fetched and must be read into rows with the residue counts of each group",
    "files": ("task.py",),
    "says": (
        "read_chisq_table gives back (group labels, rows). The labels are the table's group columns after the five fixed ones; each row holds position, statistic, p_value, degrees_of_freedom, fewer_than_5 (the column Fewer_5 is Y) and counts, {label: {residue: count}}, read from cells such as '6 A, 1 P'. A gap is counted as the residue '-', and a group with nothing at the position gives an empty count. "
        "The table holds only positions whose p-value is below the job's p-value, so the rows are the significant positions and no other. "
        "It raises ValueError (metacats_chisq_table_header_unrecognised) when the first five columns are not the expected ones."
    ),
    "shows": "from function_library.tools.bvbrc_metacats_analysis import read_chisq_table\ntext = 'Position\\tChi-square_value\\tP-value\\tDegrees_of_freedom\\tFewer_5\\tgroup_01\\tgroup_02\\n7\\t12.5\\t0.01\\t1\\tN\\t6 A, 1 P\\t3 V\\n'\nlabels, rows = read_chisq_table(text)\nprint(labels, rows[0]['counts'])",
    "runs": "python",
}
