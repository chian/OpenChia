LESSON = {'topic': 'A total across graded experiments for one claim: plain arithmetic by a rule declared for each '
          'metric, over exactly the one saved graded cell the parent chose for each experiment and metric, '
          'saying whether it is complete, partial or unavailable; and the two stores that save it, which '
          'differ in custody, in how deep they read back and in whether a saved total is registered with the '
          'refresh of dependent sheets',
 'use_when': 'adding up the graded results of several experiments into one saved total for a claim, where '
             'the rule for each metric is declared by the scoring (a sum for some, the largest for others), '
             "which graded result stands for an experiment is the parent's choice, a missing value must stay "
             'visible as missing and never count as zero, and a total over part of the experiments must '
             'never be read as the whole; choosing whether the total is kept current by the system or made '
             'again by the Episode when its inputs change',
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'with': ('aggregation_population_schema', 'aggregation_cell_schema', 'aggregation_sheet_schema'),
 'seen_in': (('literature/experimental_activity_evidence_literature_aggregation.py',
              'REDUCERS, DIMENSIONS, the three closed forms and aggregate_a105; the comment above REDUCERS '
              'ties them to the rule sentence of the instruction'),
             ('literature/evolutionary_history_evidence_literature_aggregation.py',
              'the same code line for line; only the import lines differ, and annotation_scalar takes '
              '_number and _result from literature_assay_contribution instead of '
              'literature_annotation_scalar, which hold the same code'),
             ('literature/literature_a105_aggregation_prompt.py',
              'A105_AGGREGATION_TASK: the rules in exact words, what is never done, what is left to the '
              'model, and the sentence that saving a grading updates the total by itself'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'the store that keeps custody by what it holds: cells projected from held grading sheets, the '
              'metrics to return as an argument, its own SHEETS and CURRENT tables keyed by family (claim '
              'and comparison), a light read'),
             ('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              'the store built on the shared base: cells through a reader the system hands in and compared '
              "with the grading store's saved cells, the metrics from the assignment, the whole chain of "
              'sources bound, a strict read, and populate wrapped, so each save registers the total with the '
              'refresh of dependent sheets'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              '__init_subclass__ wraps populate of every subclass with the automatic update; held_sheet_refs '
              'and _native_provenance used by the evolutionary store'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'project_cells of a held grading sheet, which the experimental store calls'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              'assay_grading_cells_schema, the form of the graded cells that are the only things a selection '
              'can name; project_cells, which takes one sheet'),
             ('literature/literature_task_answers.py',
              'assembled_answers: an assembly counts only when every selected cell is of a grading sheet '
              'still current, which is how credit waits for a total made again after a regrading'),
             ('literature/literature_task_families.py',
              'the row literature_a105_aggregation_cells: the instruction, the experimental store and the '
              'tool literature.a105.aggregate; family_tasks shows the instruction only when that tool is '
              'offered'),
             ('literature/literature_grading_instructions.py',
              "grading_section, which calls family_tasks; the experimental activity Episode's credit.py "
              'calls it with no tools, so there the aggregation instruction is not shown and the rules reach '
              'the model only through the grader-selection and grading instructions'),
             ('literature/literature_assay_selection_prompt.py',
              'the grader-selection instruction, which states the same five rules in one sentence')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_aggregation_storage/direct_target_application/a_total_counts_for_a_proposed_annotation_only_as_a_bounded_signed_index_and_only_through_direct_current_links.py',
               'what is done with the overall total next: one signed index for a proposed annotation, '
               'withheld unless the experiments are tied to the target'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation_storage/family/the_question_of_an_aggregation_is_its_claim_and_comparison_not_its_experiments.py',
               'what makes a saved total the current one: the question it answers, not the experiments it '
               'adds up'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation_storage/LiteratureA105AggregationRepository/only_the_current_aggregation_of_each_question_is_reported_and_counted.py',
               "where the saved total goes: the parent's finding as fixed fields, and the credit of an "
               'assembly'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               'how the complete and the partial total travel up apart, with how many experiments each rests '
               'on'),
              ('literature/lessons/evolutionary_history_evidence_literature_sheet_updates/publication/keeping_sheets_current_the_same_question_the_rebuilt_total_the_read_back_and_who_keeps_custody.py',
               'the whole system that keeps saved sheets current, of which the rebuilt total is one part'),
              ('literature/lessons/evolutionary_history_evidence_literature_aggregation_storage/aggregation_cells_schema/the_returned_cell_is_the_saved_cell_and_a_declared_fact_must_match_its_form_exactly.py',
               "the form in which a cell of the total is handed up, and why it is the saved cell's own form"),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading_storage/LiteratureAssayGradingRepository/the_grading_store_saves_each_sheet_once_keeps_one_current_sheet_per_experiment_effect_and_hands_up_only_the_cells_asked_for.py',
               'The store of the grading sheets whose cells a selection names: one current sheet for each '
               "experiment's effect, and a repeated representation kept as one experiment."),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'step 4 of building each part for its decision, combining pieces by what they mean: a measure '
               'of how much adds over independent pieces, a measure of whether it applies takes the best.')],
 'says': 'Point. aggregate_a105(arguments, source_cells) makes one sheet for one claim (and an optional '
         'comparison) with five cells: reliability, validity, relevance, attribution and overall. The rule '
         'of each is declared once in REDUCERS: reliability, validity and overall are summed (math.fsum, '
         'whose rounding does not depend on the order of the experiments), relevance and attribution take '
         'the ordinary largest. Choose the rule by what the metric says. Where it says how much evidence an '
         'experiment brings, an amount that independent experiments each add to (the precision of an '
         'estimate, here the reliability cell effect_precision, 1/variance; a log evidence ratio, here the '
         'overall cell source_log_evidence_ratio), sum it. Where it says whether the evidence bears on this '
         'claim and this molecule at all (here attribution: attributed_fraction, the share of the selected '
         'total signal assigned to the studied molecular contribution), take the best experiment: many '
         'experiments that bear weakly do not make one that bears. The largest is the best only on a scale '
         'where larger is better. The relevance cells this code takes the largest of are signed differences '
         'between the estimate and an explicit prediction (assertion_prediction_error, '
         'alternative_prediction_error), so their largest is the estimate lying highest against its '
         'prediction, not the closest fit; where your measure of whether the evidence applies is an error or '
         'a distance, put it on a scale where larger is better before taking the largest. The parent '
         'chooses, for each experiment and metric, which saved graded cell stands for it; code supplies what '
         'that cell equals and adds it up. The total says whether it is complete, partial or unavailable, '
         'keeps every cell it rests on and every input it lacks, and carries no credit (annotation_credit is '
         'typed null in every cell and in the sheet).\n'
         'The circumstance. Several experiments are each graded on the same dimensions, an experiment may '
         'have been graded more than once, and a total is wanted for a claim. Which grading is the one for '
         'an experiment is a scientific judgment that belongs to the parent: a second delivery or a revised '
         'assessment of an experiment is not another experiment. The rule of combination belongs to the '
         'scoring and is applied by code the same way every time. So each judgment is made where the '
         'knowledge is, and the combining step is automatic arithmetic. The rules are stated to be '
         'approximate: no averaging, normalising, clamping or weighting, no discount for shared weaknesses '
         'and no demand for orthogonality; dependence between experiments is kept as information for a later '
         'refinement and not applied. The only guard is that an experiment named twice is refused, which is '
         'not a correction for statistical dependence. Where experiments share their inputs and the total '
         'must be corrected for it, this function is not that correction. The dimensions and reducers belong '
         'to this kind of evidence; another kind declares its own.\n'
         'The selection form (aggregation_population_schema) is closed. Every experiment names every metric, '
         'as one {sheet_ref, component} of a saved grading sheet or as null, and no field takes a number. A '
         'metric can be left out of an experiment only by saying null, and the total then lists that '
         'experiment as missing for it. What the form cannot settle (that the named cell is of this '
         "experiment, this claim and the metric's dimension; overall must be of the experimental_evidence "
         'dimension) is checked from the saved cell when the total is made.\n'
         'What it refuses and what it passes over. It raises, naming the failure, for an experiment named '
         'twice, a source cell given twice, cells received that are not exactly the cells selected, a cell '
         'of another experiment, claim or dimension, and a selected value that is not a finite number. It '
         'records in missing_inputs, with the experiment and a reason, a metric left null '
         '(metric_component_not_selected) and a selected cell with no value or whose status is not populated '
         'or conditional (selected_component_<status>). A missing value is never replaced by zero and its '
         'experiment is never dropped, because a total over fewer experiments is another total.\n'
         'The cell. value is filled only when the metric is complete: at least one experiment, none missing, '
         'and the arithmetic in range. available_value is the total over the experiments that did have a '
         'number. status is complete, partial (some number, something missing) or unavailable. So a reader '
         'that takes value never gets a partial total by mistake, and one that wants the partial total asks '
         'for it by its own name. A total that leaves the finite range gives no value and the condition '
         'numerical_range; a sheet with no experiments is unavailable with no_experiments_selected. The unit '
         'is the one unit of the inputs, mixed_native_units when they differ, unknown when there is none. '
         'The selected cells ride inside the cell whole, with their measurement keys, source references, '
         'origins and conditions, so the total can be checked against what it was made from; the conditions '
         'say what was and was not done (the declared rule applied, native meanings and units unchanged, no '
         'weighting), and a comparison is marked parent_declared, not inferred from the native predictions. '
         'The sheet is checked against aggregation_sheet_schema before it is returned, so a malformed total '
         'fails where it is made.\n'
         'The instruction (A105_AGGREGATION_TASK) states the same rules in exact words, spells out the '
         "largest with an example (the largest of 1, 2, 5, 4 is 5), says overall sums the experiments' own "
         'overall scores and is not a new sum or product of the four dimensions, and lists what is never '
         'done. It leaves the model one thing: bind each requested metric to an actual saved component by '
         'experiment, sheet and component, one populated assessment per experiment, the current one where '
         'there are several, missing left missing, a partial total labelled partial. The rules are typed by '
         'hand in the instruction, in REDUCERS of both modules, in OPERATION_DESCRIPTION of both stores, in '
         'the grading instruction of each kind of evidence and in the grader-selection instruction; a '
         'designer who changes a rule changes every place.\n'
         'Saving. populate checks the selection against its form; checks that the claim, the comparison and '
         "each experiment are records of the right kind in the commission's scope; reads the selected cells; "
         'makes the sheet; and in one transaction saves the payload (selection, source cells, sheet, direct '
         'records, input sources, identity digests of the bound records) as one content-addressed artifact, '
         'the request (operation key, arguments, scope, requested metrics) as another, and one source record '
         "whose identity is the sheet's reference. The same inputs under the same key give the same "
         'reference and report nothing changed. Only the requested metrics are handed back, each with the '
         'sheet reference, checked against aggregation_cells_schema; a call that selects no experiment still '
         'saves a sheet whose cells are all unavailable. Reading a saved sheet back never redoes the sum or '
         'the maximum: the sheet is trusted as the result of its operation once its identity, its request '
         'and its forms check out.\n'
         'The variation: the two stores. The arithmetic modules are the same code. The two '
         'LiteratureA105AggregationRepository classes differ in five things, and each difference is a choice '
         'a designer makes for the store at hand.\n'
         '1. How the selected cells reach the total. The experimental store requires every record, the '
         'grading sheets included, to be held by its store (a105_aggregation_record_not_received), in scope '
         "and of the right kind, and projects the cells straight out of the held grading sheet's saved "
         "record with that store's project_cells: holding the sheet is what makes its cells the Episode's. "
         'The evolutionary store is handed a reader (read_cells) by the system that builds it and refuses to '
         'read without one (a105_aggregation_grade_reader_unbound); the rows must be exactly the selected '
         "cells in order and equal, as canonical text, what the grading store's fact_cells gives for them "
         '(a105_aggregation_component_not_received). Its comment: the callback supplies exact possessed '
         'rows, and their numbers are checked again against the saved row without widening custody. So a '
         "sheet reference never reaches the sheet's other cells. Take the reader where the class is rebuilt "
         'by code that must hand it the cells the Episode was given; take projection from a held sheet where '
         'what the store holds is exactly what the Episode may use.\n'
         '2. Which metrics go back. The experimental store takes them as an argument (requested), and '
         "project_cells reads them later. The evolutionary store reads them from the Episode's assignment "
         '(requested_a105_aggregation_components), so what the Episode hands back is what it was '
         'commissioned for. In both, an empty list still saves the sheet and returns no cell.\n'
         '3. What of the sources is bound. Both bind the claim, the comparison, the experiments and the '
         'grading sheets by identity digest. The evolutionary store follows the sources above the grading '
         'sheets to their roots and binds each, checked in scope but not required to be held (its comment: '
         'keep closure facts, not source bytes or private numbers). The experimental store lists the sources '
         'one step up in input_source_refs without binding or checking them.\n'
         '4. What is current, and whether the total is registered with the refresh. The experimental store '
         'declares its own tables, SHEETS (every sheet saved) and CURRENT (one row for each question), and '
         'family(arguments) makes the question the claim with the comparison: the newest total for a '
         'question is current even over other experiments. This class is not wrapped by the automatic '
         'update. The evolutionary store keeps no table: it subclasses the shared base and lists what its '
         'store holds (held_sheet_refs); its populate is wrapped when the class is made, so each save '
         "registers the total in the update's own tables as the current sheet of its question (the claim and "
         'the comparison, with who produced it), which current_scoring_sheets reads, and then runs the '
         'refresh of what rests on it. The refresh rebuilds a total from the gradings registered in those '
         "tables, keeping the parent's selection and adding each new experiment with every metric null; the "
         "base's comment says a dependent update is part of its original publication, not another "
         'model-selected operation or a new credit event. The instruction and the grading instructions tell '
         'the model that saving a grading updates the total by itself and that it should pick no action '
         'merely to refresh it. Where the total is made again by the Episode instead, credit waits for it: '
         'assembled_answers pays an assembly only when every selected cell is of a grading sheet still '
         'current.\n'
         '5. How deep a read goes. Both check that the record is a source this tool made, that its identity '
         'is the reference, that request and payload are the artifacts they are named for (hash, JSON '
         "object, exactly the expected keys), that the selection is the request's arguments and the input "
         "sources are the record's parents, that the selection, source cells and sheet satisfy their forms, "
         'and that the direct records are among the bound ones. The evolutionary read also checks the '
         "request's scope and that the sheet lies in it, that every bound record still lies in scope and has "
         'the digest it had when saved, and that the source cells still equal what each grading sheet '
         'projects now; selected_sheet_refs reads each held sheet first, so one that fails raises and is not '
         "offered. The experimental read does none of those comparisons; it is the read that the parent's "
         'finding (aggregation_features) and the assembly credit (assembled_answers) make through a reader '
         'of records, and it takes a saved total as it was saved even if a grading under it has since been '
         'replaced (the credit checks that separately). Take the strict read where a total must be refused '
         'once anything it rests on has changed; the light one where what was saved is to be reported as '
         'saved and its standing is judged elsewhere.\n'
         'Only the evolutionary store also lists the record references a returned cell names '
         '(cell_record_refs) and scores a proposed annotation from the overall cell '
         '(annotation_contribution).\n'
         'Fixed numbers: none. The reducers are declared scoring code, applied automatically; no decision of '
         'an Episode turns on them.'}
