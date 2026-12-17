LESSON = {
    "topic": "What is handed on about a graded record is a closed table of features that code reads from it, each checked by its own rule and, where the record's parts must agree, by the relations between them; an unknown is left out or null, never written as 0",
    "use_when": "an Episode holds a graded or measured record (a scored row of a sheet, the grading of one experiment, a "
                "total across several experiments, the comparison of two sequences) and must tell its parent or the next "
                "step what kind of evidence it is and how strong, as fields code can check, while the record itself "
                "stays behind its reference; and the reader must be able to tell 'measured as nothing' from 'not known'",
    "files": ("messages/final_to_parent.py", "messages/internal_summary.py", "task.py"),
    "says": (
        "Point. The graded record stays in the Episode that made it; what crosses is its features. A fixed table names "
        "each feature and its rule (a finite number, a number in a range, a count, a word from a fixed list, a boolean, "
        "exactly one reference); code reads each feature from one named field of the saved record; and a validator "
        "runs on the result before it leaves the function, so a feature record that lacks a required feature, holds a "
        "name the table does not know, or holds a value outside its rule is refused with a ValueError, never passed "
        "on or patched (the total across experiments has only a lighter check of its own, below). No feature holds "
        "text a model wrote: the reasons, formulas, conditions and supporting passages "
        "stay behind the record's reference, where a reader who wants them can reach them. The reason is that what "
        "passes between Episodes is controlled data that code can validate: a paragraph cannot be validated and would "
        "give text from a source a way into the parent's model, so the evidence is spread over fields that each hold "
        "one thing.\n"
        "An unknown is never a number. A value the record does not have is absent from the features (null, in the row "
        "record) and, where the record has one, a status field beside it says why. Writing 0 would say the thing was measured and came to "
        "nothing, which has a status of its own (measured_zero for a row; a conditional or unavailable evidence ratio; "
        "a complete, partial or unavailable total). The comparison of two sequences shows where the line falls: when "
        "the report says no alignment was found, nothing paired is the measured result, so the two coverages and the "
        "count of identical pairs are 0, while the paired identity (identical pairs over pairs, of which there are "
        "none) stays absent and traceback_complete reads false with hsp_count 0, so a reader looks at "
        "the count before taking it for a missing traceback; a union whose alternative mappings conflict has no paired identity either. When the "
        "report does not say whether anything was found (its hit list is missing, sheet "
        "status alignment_report_unavailable), the count of identical pairs is unavailable and the validator refuses "
        "it, so it is never read as zero. What an absence means is the reader's to decide: the closeness step reads an "
        "absent paired identity as 0.0, whose identity term is 0, and multiplies that term by the two coverages.\n"
        "The variations. The four readers of this family make the same move on four kinds of record, adjusted as "
        "follows.\n"
        "- One row of a subscoring sheet (row_features, the plainest, and the one the Episodes of the library hand "
        "up): the table of which row field feeds which feature is not the function's but the row contract's "
        "(FEATURE_SOURCES); row_features builds its map from it and refuses to run if that map and the contract's list "
        "of feature fields (FEATURE_FIELDS) name different features. The row is checked whole first (validate_row: a "
        "prose or unknown field refuses it), and the record goes through the contract's validate_features, which also "
        "checks relations: the signal (net, support, opposition) is null exactly when the status is unknown, a measured "
        "zero is exactly 0.0, net equals support minus opposition, and the independent groups do not outnumber the "
        "experiments. The relative deviation is null for a class whose results are not pooled. A null stays null in "
        "the record; on the way up sheet_finding_of drops the null numbers from each record and the form marks those "
        "fields not required. A designer takes this adjustment when the record's fields are already declared by a "
        "contract that other code checks too: the reader borrows the contract's table and checks that it still agrees "
        "with it, instead of keeping a second list.\n"
        "- The grading of one experiment (sheet_features): many more features (the kind of evidence and of quantity, "
        "the references of the sheet, the experiment and the assertion, each a list of one; the signed natural-log "
        "evidence ratio with its status; the measured effect with its status, unit, origin and variance; the "
        "prediction model's kind and how its variance is read, 'not_selected' when there is none; the status of every "
        "criterion; whether the ratio rests on a synthetic or a proposed input; and counts of the fields left unknown "
        "with how many a classification against the source holds justified and unjustified). One feature set serves "
        "every kind of experiment, so its validator checks relations a single field cannot see: the quantity kind is "
        "one the evidence type admits; every criterion the evidence type does not carry reads 'not_selected'; the "
        "evidence ratio is present exactly when its status is 'conditional'; the classification is 'classified' exactly "
        "when both its counts are present, and counts that are present add up to the unknown fields. A unit the grader "
        "does not admit for the quantity kind is written as the word 'unsupported_for_quantity_kind' from the closed "
        "list of units; the evidence ratio of such a sheet is unavailable. The counts of unknown fields are among the "
        "features because credit is read from them (graded_share): a field left unknown that the source does not "
        "state is a correct grading, one the source states is a miss. current_sheet_features reads the current sheet "
        "of each family of revisions, in the order the families began. A designer takes this adjustment when one "
        "feature set must serve several kinds of record, or when credit is computed from the features.\n"
        "- A total across experiments (aggregation_features): only the overall cell is read. The complete total "
        "(overall_value) is present only when every selected experiment contributed; the total over those that did "
        "(overall_available_value) is carried beside it under its own name, with how many were selected and how many "
        "contributed; and a flag says whether the total is a sum of natural-log evidence ratios (its only source "
        "component is that ratio and its unit is dimensionless), so a sum of anything else is not read on that scale. "
        "Its own check is light: only that no more experiments contributed than were selected and that the totals are "
        "numbers (ValueError 'aggregation_finding_feature_invalid'); no other rule of its table is checked where it "
        "is read, and the form built from its table checks the field types and word lists only where a return "
        "carries it. A designer takes this adjustment when a total may rest on part of what was "
        "asked for: a partial total is never passed off as the total.\n"
        "- The comparison of two sequences (grading_features): the rules carry their ranges (0 to 1 for the coverages "
        "and the identity, from 0 for the rest), and a last item 'optional' in the rule marks a feature that may be "
        "absent, in the table itself rather than a separate list. There are no relation checks. A search statistic "
        "that is missing, negative or not finite is left out, not refused; the smallest native e-value is carried and "
        "e-values are never summed. These features are handed not to a parent but to the step that scores closeness, "
        "and the tool that runs the comparison returns them as its result. A designer takes this adjustment when the "
        "features are fractions with a natural range.\n"
        "One table, the form too. For the grading of an experiment and for the total across experiments, the return "
        "form is built from the same table (feature_field): a choice becomes a text field that accepts only the listed "
        "words, a number or non-negative number a number field, a count an integer, a boolean a boolean, a reference a "
        "record reference; a field is required unless the optional list names it; and the table of meanings gives "
        "each field its description. A feature added to the table is then in the validator, the form and its "
        "description at once. The form carries neither the ranges nor the relations: those are checked where the "
        "features are read. The form of a row's features (SHEET_FEATURES_FORM) is written by hand: it takes the "
        "contract's two word lists (CLASSES, ROW_STATUS), but its field names, and which of them are required, are "
        "kept in step with FEATURE_FIELDS by hand.\n"
        "Fixed numbers: none take a decision. The ranges 0 to 1 and the floors of 0 are the definitions of the "
        "measures, the vocabularies are the grader's and the contract's own, and 'exactly one reference' is the form "
        "of a reference."
    ),
    "shows": (
        "import json\n"
        "from function_library.literature.literature_pairwise_grading import graded_report, grading_features\n"
        "from function_library.literature.literature_row_contract import validate_features\n"
        "\n"
        "hsp = {'bit_score': 20.0, 'evalue': 1e-5, 'identity': 9, 'gaps': 1, 'align_len': 10, 'query_from': 1, 'query_to': 10,\n"
        "       'hit_from': 3, 'hit_to': 11, 'qseq': 'MKTAYIAKQR', 'hseq': 'MKTAY-AKQR'}\n"
        "def report(result):\n"
        "    return json.dumps({'BlastOutput2': [{'report': {'program': 'blastp', 'search_target': {'subjects': ['s']},\n"
        "        'results': {'bl2seq': [{'query_len': 12, **result}]}}}]}).encode()\n"
        "def features(result):\n"
        "    return grading_features(graded_report(report(result), 'blastp', 'M' * 12, 'M' * 15), 'grading_1')\n"
        "aligned = features({'hits': [{'num': 1, 'len': 15, 'hsps': [hsp]}]})\n"
        "nothing = features({'hits': []})          # nothing aligned: a measured nothing\n"
        "print(aligned['paired_identity'], aligned['query_paired_coverage'], aligned['reference_paired_coverage'])\n"
        "print('paired_identity' in nothing, nothing['query_paired_coverage'], nothing['identical_residue_pairs'])\n"
        "try:\n"
        "    features({})                          # no hit list at all: not read as zero\n"
        "except ValueError as error:\n"
        "    print(error)\n"
        "\n"
        "row = {'sheet_ref': 'row_1', 'evidence_type': 'ligand_binding', 'assertion_ref': 'hypothesis_1', 'target_id': 'ATP',\n"
        "       'experiments': 2, 'independent_groups': 1, 'relative_deviation': None,\n"
        "       'net': None, 'support': None, 'opposition': None, 'status': 'unknown'}\n"
        "assert validate_features(row) is row      # unknown: the signal is null\n"
        "try:\n"
        "    validate_features({**row, 'net': 0.0, 'support': 0.0, 'opposition': 0.0})\n"
        "except ValueError as error:\n"
        "    print(error)\n"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/literature_sheet_features.py",
         "row_features: the map built from the contract's FEATURE_SOURCES, the refusal when it and FEATURE_FIELDS "
         "name different features, validate_row before and the contract's validate_features after; the contract "
         "gives feature sources for the subscoring row only, so the main-sheet row and the axis output have no "
         "features of their own"),
        ("literature/literature_row_contract.py",
         "FEATURE_SOURCES and FEATURE_FIELDS (which fields may be null); validate_features and _validate_score_triplet: "
         "null exactly when unknown, a measured zero exactly 0.0, net equal to support minus opposition"),
        ("literature/literature_page_update.py",
         "page_update reads the features of every row it returns: the features the page hands up"),
        ("literature/literature_assay_grading_features.py",
         "FEATURES, MEANINGS and OPTIONAL with validate_features and its relation checks, sheet_features and "
         "current_sheet_features for one grading; AGGREGATION_FEATURES, AGGREGATION_MEANINGS, AGGREGATION_OPTIONAL "
         "and aggregation_features for a total, with its two light checks"),
        ("literature/experimental_activity_evidence_literature_assay_grading.py",
         "ASSAY_TYPES, QUANTITY_KINDS, CRITERIA and CRITERIA_BY_TYPE, the vocabularies the grading's table is made of, "
         "and _quantity_unit_supported, the grader's own test of which units a quantity kind admits"),
        ("literature/experimental_activity_evidence_literature_aggregation.py",
         "aggregate_a105 makes the overall cell a total's features are read from: value only when every selected "
         "experiment contributed, available_value over those that did; annotation_scalar applies the same test as "
         "overall_is_log_evidence_ratio (only the log evidence ratio, unit dimensionless) before it maps a complete "
         "total to tanh(total / 2)"),
        ("literature/literature_unknown_classification.py",
         "classification_features gives the counts of unknown fields the grading's features carry; graded_share is "
         "the credit read from them"),
        ("literature/literature_pairwise_grading.py",
         "SHEET_FEATURES with ranges and the trailing 'optional', validate_features, and grading_features: the zeros "
         "of a comparison where nothing aligned, the identity left absent, the statistics left out when unusable"),
        ("grading/blast_pairwise_features.py",
         "the same reader of a comparison's features, which also says whether the comparison is routed to the axis's "
         "credit, gives each feature a meaning, and checks with the shared feature_rules.validated"),
        ("literature/literature_subject_closeness.py",
         "closeness_of_features: the reader of the comparison's features, which reads an absent identity as 0.0"),
        ("tools/literature_pairwise_blast.py",
         "pairwise_blast_comparison returns grading_features as the result of a completed comparison"),
        ("literature/literature_finding_forms.py",
         "feature_field, FIELD_TYPES, SHEET_FORM and AGGREGATION_FORM built from the tables; SHEET_FEATURES_FORM written "
         "by hand from CLASSES and ROW_STATUS; sheet_finding_of drops the null numbers on the way up"),
    ),
    "leads_to": (
        ("literature/lessons/literature_finding_forms/sheet_return_fields/one_return_form_serves_every_level_of_a_chain_and_a_parent_gets_the_fields_it_selected_as_counts_and_references.py",
         "the return these features travel in, and how a parent asks for what it wants back"),
        ("grading/lessons/blast_database_features/grading_features/a_finding_read_by_code_from_a_kept_grading_and_checked_by_the_table_its_form_is_built_from.py",
         "the same move where the check is written once and shared by several readers (feature_rules.validated) and "
         "one table both checks the finding and builds the parent's form"),
        ("literature/lessons/literature_row_contract/validate_result/one_contract_owns_every_vocabulary_and_field_list_and_its_validators_refuse_and_repair_nothing_so_unknown_is_never_a_number.py",
         "the contract the row's features borrow their table and their validator from"),
        ("literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py",
         "the cell a total's features are read from, and why a total says whether it is complete"),
        ("literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py",
         "the credit read from the counts of unknown fields a grading's features carry"),
        ("literature/lessons/literature_pairwise_grading/graded_report/one_report_is_graded_at_once_kept_whole_beside_its_native_report_and_labelled_as_a_product.py",
         "how the graded comparison these features are read from is made, kept and labelled"),
        ("literature/lessons/literature_subject_closeness/closeness_of_features/how_close_the_assayed_protein_is_to_the_target_is_measured_from_what_the_paper_gives_and_scales_its_standing_never_gating.py",
         "what the step after the comparison makes of its features"),
    ),
}
