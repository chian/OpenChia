LESSON = {'topic': 'The store of one reported number: it keeps a single literal value of a paper with its unit and '
          'its printed spread as they stand, derives only the ratio of spread to value, and leaves every '
          'cell that needs a model empty, each with its reason',
 'use_when': 'keeping one number a paper prints in a sentence (a specific activity, an apparent Km) as '
             'evidence, before anyone knows which experiment, which conditions or which molecule it belongs '
             'to, so that nothing is inferred beyond the words and the number can later be used as an '
             'operand of something else',
 'files': ('task.py',),
 'says': 'Point: LiteratureQuantityRepository.populate takes a selection (the source, the section, the '
         'paragraph, the subject token, which quantity, the analyte) and saves one sheet holding what the '
         'paper literally says in that paragraph, and nothing the paper does not say. Where the stores of '
         'other families reconstruct an experiment (arms, conditions, a curve, a model), this one keeps a '
         'reported number and states, inside the sheet, what it does not establish. The pattern every store '
         'of a family follows (the reader, the calculator, the saved sheet read back without recomputing, '
         'the projection of only the cells asked for) is in the lesson on the store of a family; the custody '
         'of this copy is in the lesson on the store with custody left to a scoped store. Here read is the '
         "inherited one with this store's single record version (literature_source_quantity_record), "
         "required of both the source record and the saved payload: it checks that the sheet's parent and "
         "the request's source are the payload's input source, returns the payload as it was saved, and runs "
         'no reader of the paper and no calculator again; project_cells copies the cells asked for and adds '
         'from the saved extraction only the kind of the printed spread (reported_uncertainty_kind). This '
         'lesson is what is particular to a reported number.\n'
         "What it does: the source must be a source record held in the Episode's store and inside its scope, "
         'with an artifact that decodes as UTF-8 (a failure to decode is refused with the code that names '
         'the format expected, html or jats). source_kind picks the reader: primary_html goes to the reader '
         'of Km expressions in HTML, every other kind (primary_jats, synthetic_fixture) to the reader of '
         'JATS prose, which reads a specific activity or a Km. The reader finds exactly one expression in '
         'the selected paragraph and returns the value, the unit converted to umol/min/mg or uM, the spread '
         "typed only as 'unspecified' (printed, meaning not given) or 'unreported', and the paragraph text "
         'with the offsets of the expression. The store then fills three cells from that and nothing else: '
         'reported_value and reported_spread, each the literal with its unit and the formula that names it a '
         "literal (origin 'reported', or 'synthetic' for a fixture), and relative_reported_spread = spread / "
         "|value|, the only derived cell (origin 'derived', dimensionless). Its reasons when empty: "
         'reported_spread_unavailable where no spread was printed, zero_reported_value where the value is '
         'zero, and numerical_model_range where the ratio is not finite.\n'
         'The six cells that need a model (corrected_activity, effect_variance, effect_standard_uncertainty, '
         'effect_precision, source_profile_log_ratio, source_presence_index) come from the correction '
         'calculator called with every operand not supplied, so they are always empty. A reported specific '
         'activity is already normalised (the comment says it cannot silently stand for the unnormalised net '
         'rate, the amount of the molecule or the identity of the product), and the calculator is given '
         'nothing, so each is empty with correction_inputs_not_supplied; for any other quantity (apparent '
         'Km) each carries quantity_not_activity_rate instead, because a Km is not an activity rate.\n'
         'What it leaves unresolved, as the sheet itself says: experiment_ref and condition_ref are None, '
         'annotation_credit and source_conditions are None, and interpretation_limits lists four sentences '
         'the number cannot support (the presence of the subject token in the paragraph is not experimental '
         'attribution; a reported specific activity does not establish the product; a spread of unspecified '
         'meaning is not an SEM or SD; an apparent Km is not an affinity or an activity rate). Only the '
         'bindings that the words themselves give are made: the subject token as a reference record, and the '
         'endpoint, the normalisation, the quantity and (for a Km) the analyte as term records, each '
         "identified by the source and its label, so the same quote gives the same record. The module's own "
         'docstring states the design: a finite route that retains reported quantities, not an inferred '
         'model of the experiment; conditions and quantitative attribution remain unresolved.\n'
         'When to use it, and when the other design: use it where the evidence is a number in prose whose '
         "meaning is clear from the sentence and where deciding the experiment is somebody else's step, "
         'because a later piece can then take the sheet as an operand and check it (the lesson on the Km of '
         'a transport response shows one). Where the numbers come from a table or a figure, or the question '
         'is a contrast between arms under conditions, the stores of those families read tables or curves '
         'and calculate contrasts; this store would keep only a literal.\n'
         'Fixed numbers: none in this file. The scales of the units are in the readers, and the ratio has no '
         'cut.\n'
         'It refuses loudly: a source outside scope (literature_source_outside_scope), a record that is not '
         'a source (literature_source_required), a selection the form does not accept, and, from the '
         'readers, no expression or more than one in the paragraph. It never picks one of two expressions.',
 'seen_in': (('literature/experimental_activity_evidence_literature_quantity_storage.py',
              'the same store with custody kept in its own ledgers: it refuses a source its Episode did not '
              'receive (literature_source_not_received), replays a saved operation by key, and projects only '
              'permitted records; the cells, the readers, the bindings and the schemas are the same'),
             ('literature/evolutionary_history_evidence_literature_prose_reader.py',
              'read_jats_quantity: the one expression in the paragraph, the unit converted, no number '
              'accepted from the caller'),
             ('literature/evolutionary_history_evidence_literature_html_quantity_reader.py',
              'read_html_quantity: the HTML route, which reads only an apparent Km and needs its analyte'),
             ('literature/evolutionary_history_evidence_literature_activity_calculations.py',
              'populate_corrected_activity: called with nothing supplied so that the six modelled cells '
              'exist, empty, with their reasons')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_number/a_printed_number_is_read_by_code_from_the_place_an_episode_named_and_the_text_around_it_decides_whether_and_as_what.py',
               'the two paragraph readers this store calls: the sentence shapes they read, the markup they '
               'accept and what they refuse'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               "the pattern of a family's store that this one follows: save once, read back without "
               'recomputing, hand up only the cells asked for'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'the custody this store has: no ledgers of its own, the store the Episode is given decides '
               'what it holds'),
              ('literature/lessons/evolutionary_history_evidence_literature_quantity_storage/quantity_population_schema/a_measurement_is_commissioned_by_the_selection_of_one_passage_and_answered_by_the_sheet_that_holds_it.py',
               'how a parent commissions this one number by naming its passage, and when the saved sheet '
               'counts as the answer'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'what a later family does with the sheet this store saves: it names the sheet as an operand '
               'and reads it again'))}
