LESSON = {'topic': 'Which cells of a corrected-rate sheet stay filled when a fact is missing, and which are emptied, '
          'with the reason written in the cell: the plain operands survive, the effect needs the experiment '
          'to be identified, and a readout of another kind empties every model cell',
 'use_when': 'deciding how a sheet of derived numbers behaves when the experiment is not fully identified: '
             'when to leave a cell filled, when to leave it empty and say why, and which cells must not be '
             'computed at all for a different kind of readout',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/evolutionary_history_evidence_literature_assay_storage.py',
              'populate: the order in which the cells are filled and emptied; assay_cells_schema: the closed '
              'reasons'),
             ('literature/evolutionary_history_evidence_literature_assay_inputs.py',
              "read_assay_inputs: what arrives as 'values', the covariance and the assumptions"),
             ('literature/evolutionary_history_evidence_literature_activity_calculations.py',
              'populate_corrected_activity: the cells whose formulas, units and reasons the store copies in'),
             ('literature/experimental_activity_evidence_literature_assay_storage.py',
              'the same sheet kept by the other kind of evidence; only its custody differs')),
 'says': 'LiteratureAssayRepository.populate(context, arguments, operation_key) reads the arguments with the '
         'reader (taking each source through the store, as it was received by this Episode: the original or '
         'its retained text), runs the calculator of the corrected activity on the six values and what goes '
         'with them, and saves one sheet, once. Which cells result:\n'
         'Descriptive cells, from the operands alone: the six operands themselves (net_rate, '
         'contaminant_rate, recovery, protein_amount, condition_test_rate, condition_reference_rate, each '
         "with the unit it is stored in and the origin set by the source's kind: reported, derived, "
         'graph_derived or synthetic), the attributed rate q-g, and the condition response u/v (empty if it '
         'is zero). An operand that was not supplied gives an empty cell with source_measurement_unavailable '
         'or correction_inputs_not_supplied; they name what was missing from this call, and say nothing of '
         "whether the paper reports it (the earlier reasons ending in 'unreported' stay in the list so that "
         'sheets saved earlier still read).\n'
         'Cells that need a model, from the calculator: corrected_activity (q-g)*v/(k*E*u) per minute; its '
         'variance by first-order propagation through the covariance plus the distinct residual variance; '
         'its standard uncertainty and precision; and the two cells that read the effect as evidence, '
         'source_profile_log_ratio and the bounded source_presence_index made from it, which are filled only '
         'when the variance status is known and the observation model is the known normal non-negative '
         "presence. Each carries what it rests on: every cell begins with 'source_role_assignments' (the "
         "operands carry the model's meanings), the variance cells add first-order propagation, and the two "
         'last add known variance and the observation model.\n'
         "Emptied by the experiment's identity. If the molecule literal is null, or the endpoint is "
         "'unknown' or 'conflicting', the log ratio and the presence index are set to empty with "
         'assayed_molecule_unresolved, source_endpoint_unresolved or source_endpoint_conflicting. The '
         'corrected activity and its variance stay, as exact arithmetic on what the source prints. For the '
         'molecule the reason is that every experiment must name the target molecule that is assayed; for '
         "the endpoint, the instruction to the model says to give 'unknown' when the endpoint is not "
         "established and to give 'conflicting' only for incompatible evidence on the same endpoint, and "
         'that the numerical effect concerns the endpoint actually interpreted.\n'
         'Emptied by the kind of readout. If the endpoint is growth, abundance, ligand binding or another '
         'measured endpoint, every cell of the model (corrected activity down to the presence index) is '
         'empty with endpoint_requires_different_model, whatever numbers were nominated, because a '
         'phenotype, a static amount or an affinity is not a concentration-rate normalized by amount: the '
         'correction is a rate model and does not become one by number and unit looking alike. Oxygen '
         'consumption, product formation, substrate depletion and transport flux go on to the model.\n'
         'Each emptied cell carries its reason, and the cells that do not need the missing fact stay filled. '
         "The sheet carries 'annotation_credit': None and says in its interpretation limits that a matching "
         'quote is not scientific attribution, that the effect score is not an annotation probability, that '
         'condition controls exclude the variable deliberately tested and that the source kind is a declared '
         'basis, not verified validity. Judging how good the experiment is, and any credit, are done '
         'elsewhere.\n'
         "Fixed numbers: none in this file; the arithmetic and its tolerances are the calculator's.",
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the calculator of a family in general: one cell per component, each with its formula, origin '
               'and reason when empty'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store of a family in general: one call reads, calculates and saves a sheet; reading back '
               'does not recompute'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               "how this copy's store differs from the other copy's: custody is left to the scoped store the "
               'Episode is given'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'what is saved with the cells, and what each cell carries when it is asked for'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'the formula this store runs, and the other stores that call the same calculator with the '
               'meanings settled differently'))}
