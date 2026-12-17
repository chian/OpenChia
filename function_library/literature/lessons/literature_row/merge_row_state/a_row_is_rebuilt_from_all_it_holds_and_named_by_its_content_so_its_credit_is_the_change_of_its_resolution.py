LESSON = {
    "topic": "A row of the sheet is rebuilt at every update from all the results it holds and named by the address of that content, so its credit is the change of its resolution and a repeat, or the same evidence in another order, earns exactly zero; the main sheet keeps one such row for every commissioned class, a placeholder where nothing is measured yet",
    "use_when": "keeping a sheet of evidence that persists over many updates and is fed from places that repeat each other, and paying an Episode for how much less open the sheet became; making a repeat earn nothing without comparing contents field by field; counting a kind of evidence that is needed and not yet measured as unsettled in the credit while the score leaves it out; keeping a score and a credit on one row without either reading the other",
    "files": ("credit.py", "task.py"),
    "with": ("row_ref_of", "complete_row", "group_by_candidate"),
    "says": (
        "Point. A row is rebuilt, at every update, from every result it holds, and its reference is the address of that "
        "content. A repeat, or the same evidence arriving in another order, gives the same row and the same reference, "
        "and the row's credit for the update, the change of its resolution, is exactly 0.0. Credit is paid only when what "
        "the row holds changed, and by how much less open it became. Use it for a sheet that persists across many "
        "updates, is fed from sources that repeat each other, and pays for progress.\n"
        "The accumulator (merge_row_state). The state of one class and candidate is the partial row, the member results "
        "it was built from in result_ref order, and a version. New results join the held ones (a result_ref already "
        "held keeps the copy held, and the new copy changes nothing), and everything is recomputed from the whole list: "
        "evidence resting on the same preparation or dataset as evidence held is joined to it in whatever document it "
        "comes, and the order of arrival changes nothing. The prior state and the state returned are both validated. A "
        "row is about one target, because one score is about one target: every result that enters must be on the row, "
        "carry a target, belong to this class and candidate and name the same target, by normalized name, as the others "
        "and as the prior state. group_by_candidate leaves the results that are not on the row out and raises when one "
        "candidate's results name two targets; merge_row_state refuses both, and a row with no result and no prior "
        "state raises, having no target.\n"
        "The reference (row_ref_of). 'row:<sheet>:<assertion_ref>:<hash>', the hash being the first 16 hexadecimal "
        "characters of the sha256 of the sorted member references and the row version. The same members in any order "
        "give the same reference; one new member, or a new row version, gives a new one. So 'is this the row I hold?' "
        "is a comparison of two references. The main row's reference is 'main:' plus this one and a reference is at "
        "most 200 characters, so this one is at most 195: a too long assertion_ref is cut to its readable prefix with "
        "the hash kept last, and a sheet name that leaves no room raises. The 16 and the 195 are the size of an "
        "identifier and a limit of the form; no choice of an Episode turns on them.\n"
        "Two steps, so score and credit are filled apart (complete_row). merge_row_state gives a partial row without "
        "weight, resolution and credit; the caller adds the three with complete_row, which refuses a row that already "
        "holds any of them and validates the whole. The weight comes from row_weight over the member results, the "
        "resolution from row_resolution of the row, the credit from credit_change; the merger holds no rule for any of "
        "them, so what a result is worth and what progress is paid are each changed in one place. The contract names "
        "the score fields and the credit fields as two groups: nothing that makes a score reads credit, and nothing "
        "that makes credit reads a sign or a size, so a result against the candidate settles questions as much as one "
        "for it.\n"
        "What resolution is (row_resolution). The mean over the row's open questions: each applicable check, read by "
        "criterion_resolved (a supported check at the least degree over its experiments, or 1.0 with none; conflicting "
        "1.0, a definite answer; unknown 0); whether the direction is known (status measured or measured_zero); and "
        "whether independence is known (the stored boolean independence_known, required). That mean is multiplied by "
        "the row's identified_closeness, the greatest standing among its members (0.05 + 0.95 x the sequence closeness "
        "of the assayed protein to the target, an unidentified protein at 0.05), so it scales smoothly, is never a "
        "gate, and adding a result never lowers that factor.\n"
        "The change (credit_change). R(after) - R(before), before 0.0 when there was no row, never clamped; a "
        "resolution that is not a finite number in 0..1 is refused. A repeat gives the same R and exactly 0.0, a zero "
        "and not a small positive number. The change can be negative: a new result silent on a check that every held "
        "result passed turns that check unknown, one that does not state its preparation turns independence unknown, "
        "and one that reports a check the others did not opens a question. What a fall does is the business of the "
        "level that reads it; the page holds its credit at the most any update has reached.\n"
        "The main sheet, one level up (merge_main). One main row for each commissioned class of each candidate, in "
        "candidate order, then class order. For each row handed in, the main row held before for that class and "
        "candidate is found: if its source_row_ref equals the incoming row_ref, the content is unchanged and it is "
        "carried with credit 0.0; otherwise the main row is rebuilt with credit R(after) - R(before), before 0.0 "
        "without a prior row. A prior row this update does not touch stays, with credit 0.0. The page keeps no main "
        "sheet: it rebuilds the prior one from the prior states, recomputing each prior row's resolution from its stored "
        "row and giving it credit 0 and its own reference as source_row_ref, so the equality test holds exactly for an "
        "unchanged row. A commissioned class with no row yet gets a placeholder: status unknown, null scores, weight, "
        "resolution and credit 0.0, no experiments, no dependence unit, source_row_ref 'no_row'. Placeholders are "
        "rebuilt from classes_needed at each update and never carried. They are how a class that is needed and not yet "
        "measured counts as unresolved in the candidate's credit, the mean of its rows' credit over every commissioned "
        "class, while the score leaves it out. Refused with ValueError and never repaired: no commissioned class, or a "
        "class outside the known ones; two rows for one class and candidate; a row of a class or candidate not "
        "commissioned; a row whose target differs from the commissioned target, from its prior main row's or from the "
        "other rows of its candidate (by normalized name); a placeholder whose candidate's target was not passed in "
        "(targets, beside classes_needed, because a placeholder has no row to read a target from).\n"
        "Numbers. Nothing is tuned: the credit is a difference of two stored values, and 0.0 and 'no_row' define a "
        "class not yet resolved."
    ),
    "shows": (
        "def result(ref, experiment, analyte, direction='supports', **more):\n"
        "    base = {'result_ref': ref, 'experiment_ref': experiment, 'assertion_ref': 'a1', 'target_id': 'hsp90', 'experiment_type': 'spr',\n"
        "            'sheet': 'ligand_binding', 'target_match': 'same', 'relevance': 'relevant', 'direction': direction, 'log_ratio': 1.0,\n"
        "            'weight': 0.9, 'effect_support': 1.0, 'source_ref': 's1', 'dataset_ref': None, 'measured_effect': None,\n"
        "            'effect_variance': None, 'effect_unit': None, 'analyte_preparation_ref': analyte,\n"
        "            'immobilized_preparation_ref': 'i-' + experiment, 'surface_ref': 'sf-' + experiment, 'direction_field_support': 'direct',\n"
        "            'statement': None, 'statement_support_refs': None, 'subject_record_ref': 'rec', 'subject_sequence_ref': 'seq',\n"
        "            'subject_resolution': 'database_id', 'subject_match_count': 1, 'subject_closeness': 1.0, 'comparison_ref': 'cmp'}\n"
        "    base.update(more)\n"
        "    return base\n"
        "from function_library.literature.literature_row import complete_row, merge_row_state\n"
        "from function_library.literature.literature_resolution import credit_change, row_resolution, row_weight\n"
        "from function_library.literature.literature_main_sheet import merge_main\n"
        "\n"
        "a = result('r1', 'e1', 'p1', interpretations={'controls': {'status': 'supported'}})\n"
        "b = result('r2', 'e2', 'p2', interpretations={'controls': {'status': 'supported'}})\n"
        "held = merge_row_state('ligand_binding', 'a1', [a, b])\n"
        "assert merge_row_state('ligand_binding', 'a1', [b, a, a], held) == held   # a repeat, in any order: the same row, reference included\n"
        "R = row_resolution(held['row'])\n"
        "row = complete_row(held['row'], row_weight([a, b]), R, credit_change(None, {'resolution': R}))   # a first fill starts from 0\n"
        "\n"
        "needed, targets = {'a1': ['ligand_binding', 'activity_rate']}, {'a1': 'HSP90'}\n"
        "first = merge_main([row], needed, targets=targets)\n"
        "assert [(r['sheet'], r['source_row_ref'], r['credit']) for r in first] == [('activity_rate', 'no_row', 0.0), ('ligand_binding', row['row_ref'], R)]\n"
        "assert [r['credit'] for r in merge_main([row], needed, first, targets)] == [0.0, 0.0]   # unchanged content earns exactly zero\n"
        "\n"
        "silent = result('r3', 'e3', 'p3', interpretations={})   # says nothing of the check the others passed\n"
        "later = merge_row_state('ligand_binding', 'a1', [silent], held)\n"
        "assert later['row']['row_ref'] != held['row']['row_ref']\n"
        "assert credit_change({'resolution': R}, {'resolution': row_resolution(later['row'])}) < 0   # never clamped: it can fall\n"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/literature_row.py", "merge_row_state: the state, the joining of new results to the held ones with a repeat changing nothing, the one target, the validation of both states; row_ref_of: the content address and its length rule; complete_row: the second step; group_by_candidate: results off the row left out, two targets refused"),
        ("literature/literature_resolution.py", "row_resolution: the open questions times the row's identified_closeness; credit_change: R(after) - R(before), never clamped, a first fill from 0.0"),
        ("literature/literature_main_sheet.py", "merge_main: the unchanged test source_row_ref == row_ref, credit as the change of resolution, untouched prior rows kept at 0.0, the placeholder of a commissioned class with no row, and every refusal; _placeholder and _targets"),
        ("literature/literature_row_contract.py", "SHEET_STATE_FIELDS and validate_sheet_state; ROW_CALLER_FIELDS, PARTIAL_ROW_FIELDS, ROW_SCORE_FIELDS and ROW_CREDIT_FIELDS; ROW_REF_HASH_CHARS and ROW_REF_MAX_LENGTH; CREDIT_FOR_REPEATED_FACT; RESOLVED_* and CREDIT_QUESTIONS_EXTRA; NO_ROW_REF, MAIN_ROW_FIELDS and validate_main_row, which holds a placeholder to its definition"),
        ("literature/literature_page_update.py", "page_update: group_by_candidate, merge_row_state with the prior state, the prior row's resolution recomputed from its stored row, complete_row, merge_main; _prior_main_row rebuilds the prior main sheet with credit 0 and each row's own reference as source_row_ref"),
        ("literature/literature_axis_output.py", "axis_output: the candidate's credit is the mean of its main rows' credit over every commissioned class, placeholders included"),
        ("literature/literature_target.py", "identified_closeness: the standing the resolution is multiplied by"),
    ),
    "leads_to": (
        ("literature/lessons/literature_row/merge_row/results_of_one_kind_become_one_row_where_evidence_resting_on_one_thing_counts_once.py", "what is computed from the held results at every rebuild, and how the main sheet marks what a row rests on"),
        ("literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py", "the verdicts the resolution is made of, read once as weight and once as resolution"),
        ("literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py", "what the main rows' credit becomes for a candidate"),
        ("episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit_the_most_resolution_any_sheet_update_reached.py", "what the page does with an update's credit, which can fall, so that the Episode's credit never does"),
        ("literature/lessons/literature_subject_closeness/closeness_of_features/how_close_the_assayed_protein_is_to_the_target_is_measured_from_what_the_paper_gives_and_scales_its_standing_never_gating.py", "the standing the resolution is multiplied by, and why it has a floor and no gate"),
        ("literature/lessons/literature_row_contract/validate_result/one_contract_owns_every_vocabulary_and_field_list_and_its_validators_refuse_and_repair_nothing_so_unknown_is_never_a_number.py", "the validators every state, row and main row passes, which refuse and repair nothing"),
        ("literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py", "the one call that runs these steps in order at the page"),
    ),
}
