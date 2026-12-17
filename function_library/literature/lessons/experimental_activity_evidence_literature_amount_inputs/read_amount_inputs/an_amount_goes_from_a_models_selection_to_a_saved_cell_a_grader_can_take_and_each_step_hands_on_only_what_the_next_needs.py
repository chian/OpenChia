LESSON = {'topic': "An amount goes from a model's selection of passages to a saved cell that a grader or a compiled "
          'assay takes, and each step hands the next only what its decision needs',
 'use_when': 'building the whole path by which a reported amount (a mass concentration or a molar amount of '
             'a protein, a stock or a preparation) in a document becomes a number another Episode may use, '
             'with the model choosing passages and meanings, code reading and calculating, a store keeping '
             'the result, and the user of the number admitting only what it can honestly use',
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'says': 'Point: the amount family is five steps, and the lesson of each is elsewhere; this one says what '
         'passes between them and why each step is made to take no more than it needs. This copy of the '
         "family is the one the registered family 'literature_amount_cells' binds (its store, its tool name "
         'and its instruction), and the one the grader of an experiment and the compiled assay of the '
         'experimental-activity kind of evidence read.\n'
         "1. The model's selection (amount_arguments_schema). It chooses passages and meanings, never a "
         'number: the numeral is named by character positions inside a quoted passage, the unit by its own '
         'passage, and each meaning (role, kind, qualification, basis, comparison kind, relationships) from '
         "a fixed list that includes 'unknown'. Its decision is where in the document the amount is and what "
         'the document says it is.\n'
         "2. The reader (read_amount_inputs). It checks every quote against the source's own bytes, reads "
         'the number from them, converts the unit by an exact table into mg/ml or uM, and gives the amount '
         'its keys. It hands on one record of everything it read with its quotes (the extraction) and, '
         'inside it, the plain inputs the calculator needs (calculation_inputs): the two amounts, their '
         'statuses, units, keys, the stated relationships and the covariance if a retained one was named. '
         'Nothing in the second is a quote; nothing in the first is derived by the calculator.\n'
         '3. The calculator (populate_amount_components). From calculation_inputs only, it makes twelve '
         'cells, each a value or empty with one reason, and judges nothing. It sees no quote: whether the '
         'two amounts may be compared rests only on what the reader carried in calculation_inputs (the '
         'stated meanings and relationships, the units and the measurement keys); no meaning is inferred '
         'here.\n'
         '4. The store (LiteratureAmountRepository). One call reads the sources this Episode has received, '
         'runs steps 2 and 3, and saves in one transaction: the payload, the request, one record for every '
         "quoted meaning, and one source record whose id is the sheet's reference. A call with the same "
         'operation key and the same work returns the saved outcome (after checking the sources are still '
         'held), and with other work is refused; a context of another run is refused. Reading a sheet back '
         'checks that its saved selection, extraction and cells agree, that it is the saved output of its '
         'operation, and that every quote and binding record is still the one its source makes; it '
         'calculates nothing again. What is handed up (project_cells) is the requested cells only, each with '
         'the sheet, the evidence source, the records of the experiment and of both amounts, the '
         'relationships, and input_measurement_refs, and only for sheets the receiver was admitted to: a '
         "bare sheet reference grants no cell. The numerator amount rests on the numerator's measurement "
         "alone, the denominator amount on the denominator's, every other cell on both, so that whoever "
         'counts evidence counts a shared measurement once.\n'
         '5. The users of the cell. The grader of an experiment routes the numerator and denominator amounts '
         'to the protein-amount measurement type, the difference to its difference type and the ratio and '
         'reciprocal ratio to its ratio type; the variance, standard uncertainty and mass-factor cells are '
         'not routed. The compiled assay may take a numerator or a denominator amount as its molecule-amount '
         "operand, and refuses it when the amount's qualification or basis is unknown or conflicting "
         '(molar_amount_basis_not_established), when the cell is approximate or a printed limit (the '
         'compilation of those is not built), and when its unit is not uM (nM is scaled): an amount in mg/ml '
         "is not turned into a molar one (its unit is incompatible with the operand's, and no mass-to-molar "
         'conversion exists on this path; the instruction to the model says not to infer a molecular '
         'weight).\n'
         'How the steps divide the work: a quote verifies that the words are in the source, not the meaning '
         "the model gave them, so each meaning stays with its quote and 'unknown' stays unknown; every "
         "number is parsed from the source's own bytes and the arithmetic is done by code. The user of a "
         'cell is handed the cell with the records it rests on and how it was qualified, and admits it or '
         'not by its own conditions.\n'
         'Fixed numbers: none on this path takes a decision of an Episode; the unit tables, the lists of '
         'meanings and the twelve components are closed vocabularies.',
 'with': ('amount_arguments_schema',),
 'seen_in': (('literature/experimental_activity_evidence_literature_amount_inputs.py',
              'amount_arguments_schema is step 1, read_amount_inputs step 2; the extraction and '
              'calculation_inputs it returns are what the next steps take'),
             ('literature/experimental_activity_evidence_literature_amount_calculations.py',
              'step 3: populate_amount_components takes calculation_inputs and nothing else'),
             ('literature/experimental_activity_evidence_literature_amount_storage.py',
              'step 4: LiteratureAmountRepository.populate, read and project_cells; amount_cells_schema is '
              'the closed form of a returned cell'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              'step 5: EFFECT_ROUTES says which amount cells stand as a measured effect of what type'),
             ('literature/experimental_activity_evidence_literature_compiled_assay_inputs.py',
              'step 5: the amount cells may be the molecule-amount operand, with the reasons it is refused '
              '(_intrinsic_reason, _quantity)'),
             ('literature/literature_task_families.py',
              "ROWS binds 'literature_amount_cells' to this store, its tool and its instruction, which is "
              'shown only when that tool is offered'),
             ('literature/literature_amount_prompt.py',
              'the instruction that tells the model, in words, the limits of the same path')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_amount_inputs/read_amount_inputs/an_amount_is_read_from_the_bytes_and_a_unit_cut_short_is_refused.py',
               'step 2 in full: the form, the unit table, the partial-unit refusal and the two keys'),
              ('literature/lessons/experimental_activity_evidence_literature_amount_calculations/populate_amount_components/the_uncertainty_of_a_difference_and_of_a_ratio_of_two_amounts_comes_from_their_full_covariance_and_is_empty_without_one.py',
               'step 3, the uncertainty of its cells'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'step 3, when two amounts may be compared and what the ratio is not'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               "What a row handed up carries beside its value, and why a numerator amount's row rests on its "
               'own measurement only.'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               "the custody (replay by operation key, run, admitted sheets) this copy's store inherits"),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               "Step 5 on the grader's side: how an amount cell is routed by its quantity and enters the "
               'common sheet as an operand with its limits and measurement keys.'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               "Step 5 on the compiled assay's side: how an amount cell is taken by sheet and component as "
               'the molecule-amount operand, and when it is refused.'))}
