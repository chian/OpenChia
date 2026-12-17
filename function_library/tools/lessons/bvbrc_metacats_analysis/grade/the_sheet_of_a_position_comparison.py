LESSON = {
    "topic": "The sheet of a group comparison: significant positions, a value per group, and confirmed stretches of the target",
    "use_when": "groups of candidate sequences have been compared column by column, and the result must become a sheet that says how far each candidate's group carries the target's own residue where the groups differ, and which conserved sites of a candidate the comparison confirms",
    "files": ("task.py", "credit.py"),
    "says": (
        "grade reads the service's chi-square table (read_chisq_table) against the held alignment rows, the groups the job was commissioned with, the target and the candidates' conserved sites, and gives the sheet (schema metacats_sheet). "
        "For each significant position it keeps the residue counts per group and the target's residue read from the held alignment at the same column, and the fraction of each group's sequences that carry that residue; where the target has a gap there the fraction is 0 for every group. "
        "A group's value is the mean of its fractions over the significant positions, 0 to 1, so a group that shares the target's residue where the groups differ is placed nearest. With no significant position the sheet says no_significant_position and gives no values: the groups were measured not to differ, which places no candidate. "
        "confirmed_stretches lists per candidate the stretches (msa_alignment_sheet.matched_stretches) of its matched conserved sites on significant columns, each with first_position, last_position and the count of its sites, so that a later report can be measured by the target positions its stretches cover that earlier reports did not. "
        "P_VALUE (0.05) is one fixed value, not a choice of any Episode: the service's own p-value is what the table holds, and P_VALUES is the set a job's p-value is checked against. "
        "It raises ValueError (metacats_result_groups_are_not_the_commissioned_groups) when the table's group columns are not the commissioned groups' labels, so a result of another job is not graded as this one."
    ),
}
