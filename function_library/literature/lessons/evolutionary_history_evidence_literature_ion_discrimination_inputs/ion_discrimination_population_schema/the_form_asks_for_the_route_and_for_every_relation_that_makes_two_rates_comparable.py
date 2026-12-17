LESSON = {'topic': 'The form for a discrimination between ions asks for the route, for the setting of each of the two '
          'arms, and for every relation that makes two rates comparable, each as a value from a closed list '
          'with a quoted passage, and has no field for a number',
 'use_when': 'writing the form a model fills to have a comparison of two measured quantities worked out, '
             'when the comparison is meaningful only under a list of conditions (same construct, same kind '
             'of quantity, same basis, matched conditions, correct attribution) and each must be answered '
             "separately, with 'not stated' always an allowed answer",
 'files': ('task.py', 'episode.py'),
 'says': 'Point: ion_discrimination_population_schema() is the whole of what the model may say. It chooses '
         'one of three routes (compiled_activity_pair, reported_ratio, reported_threshold_pair), each with '
         'its own closed fields, and it answers a fixed list of questions about the experiment. Every number '
         'is a pair of positions inside a quoted passage (number_start, number_end) and a unit is a passage '
         'of its own; there is no field in which a number could be typed, so a value cannot be one the '
         'document does not print. See the lesson on the request form of a family for why every such form is '
         'built so; what is particular here follows.\n'
         "The route. For two saved activities: one selector for each ion (a saved sheet's reference, its "
         'component fixed to corrected_activity), a reference to the covariance document or null, a variance '
         'status (known, estimated, unknown) with quoted passages that support it, and the adjustment '
         'bindings. For a reported ratio: one source quantity. For two thresholds: one source quantity for '
         'each ion.\n'
         'A source quantity is the number, its unit and a list of closed statements, each with quoted '
         'passages: its meaning (per-unit ion efflux rate, the same inferred by the authors, a reported '
         'permeability ratio, a reported transport selectivity ratio, a cross-assay summary ratio, a signed '
         'reporter estimator, a charge-equivalent rate), how it was derived (reported estimator, inferred by '
         'the authors from dead time and geometry, from an electrical model, from a summary), whether it is '
         'qualified as approximate, whether it holds for a specific construct or is a paper-level summary, '
         "who bears its domain (a measured estimator, an author's estimate, a physical parameter) and "
         'whether the source supports a physical non-negative limit. A charge flow, an inferred turnover and '
         'a measured ion appearance are different meanings, so that a current is never taken for an ion '
         'count.\n'
         'The setting. For each of the two arms: organism, genotype, molecule, construct, preparation, '
         'membrane, ionic conditions, voltage, pH, detector, normalization, molecular unit, time window, '
         'dead time and the function the source asserts, each a quoted passage or null; and for both: the '
         'preferred ion, the alternative ion, the intended change and the assertion. Every field is required '
         "and may be null, so 'not stated' is an answer and a field the model leaves out is an error.\n"
         'The relations. Eight, each a value with quoted passages: whether the arms are the same construct, '
         'the same ion-specific rate, on the same molecular basis; whether the other conditions are matched, '
         "adjusted for by the source, or different; whether each ion's activity is attributed to the "
         'intended protein and ion; whether the preparations are the same; and whether the two intended ions '
         'differ. Every value list holds unknown and conflicting, and conflicting needs two different '
         "passages. The calculator's refusals are made from these (see the lesson on when the ratio is "
         'made).\n'
         'The differences outside the intended change are listed one by one with an aspect from a closed '
         'list (detector, ion concentration or activity, voltage, pH, membrane, molecular amount, '
         'temperature, other) and quoted passages, so that an adjustment can be bound to each.\n'
         'Why: the model finds what the source says and where; code reads the number and does the '
         'arithmetic. The instruction shown with this form asks the model to examine comparability outside '
         'the intended change and says that matching units or a shared publication do not establish it.\n'
         'Fixed numbers: none; the lists are the vocabulary of the reader.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ion_discrimination_calculations.py',
              '_comparison_reasons: the relations of the form become the reasons that empty a cell'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_storage.py',
              'ion_discrimination_cells_schema: the same lists, handed up to the parent with their support'),
             ('literature/literature_ion_discrimination_prompt.py',
              'the instruction shown to the model with this form'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_inputs.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'why a request form holds places, quotes and fixed meanings and never a number'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'how the selections of the first route name saved activities by sheet and component, never by '
               'value'),
              ('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_number/a_printed_number_is_read_by_code_from_the_place_an_episode_named_and_the_text_around_it_decides_whether_and_as_what.py',
               "how this family's number reader turns the positions of a numeral into a number, and what the "
               'text around it decides'),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_calculations/populate_ion_discrimination/a_ratio_of_two_activities_is_made_only_when_what_makes_it_a_discrimination_is_stated.py',
               'how the relations asked here become the reasons that empty the ratio'),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_calculations/populate_ion_discrimination/a_discrimination_between_two_ions_has_three_routes_and_each_gives_a_number_of_its_own_kind.py',
               'what each of the three routes makes from what this form gives'))}
