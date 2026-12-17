LESSON = {'topic': 'The reader of a corrected-rate assay: six numbers that each have a fixed meaning, the twelve '
          'things that say what the experiment was, and the model assumptions, each tied to a passage or '
          'left null',
 'use_when': 'reading from a paper the numbers needed to correct a measured reaction rate for a blank, a '
             'contaminating contribution, a calibration recovery, the amount of the molecule and a '
             'same-endpoint control for the condition, so that nothing is filled that the paper does not '
             'print and every unknown stays an exact null',
 'files': ('task.py', 'episode.py'),
 'seen_in': (('literature/experimental_activity_evidence_literature_assay_inputs.py',
              'the same reader, the same code, written for the other kind of evidence; only the import lines '
              'differ'),
             ('literature/evolutionary_history_evidence_literature_assay_storage.py',
              'what the store makes of what this reader returns: cells, and what empties them'),
             ('literature/evolutionary_history_evidence_literature_activity_calculations.py',
              'populate_corrected_activity: the arithmetic on the six values and the covariance this reader '
              'returns'),
             ('literature/literature_assay_prompt.py',
              'the instruction the model is given for choosing the six operands and the endpoint; its '
              'warnings are the misreadings this reader cannot see')),
 'says': 'This is the shared reader of a family of measurement (see the lesson on the reader of a family) '
         'built for an assay whose reported rate is corrected before it is used. Only what is particular to '
         'it is taught here.\n'
         'What it reads. Six operands, each a printed number with its unit, each allowed to be null: q, the '
         'net rate of the sample (sample minus blank); g, a separately measured contaminating contribution '
         'to the same endpoint; k, a calibration or recovery ratio; E, the molar amount of the assayed '
         'molecule; u and v, the test and the reference rate of a same-endpoint comparison that controls the '
         'condition. Rates are read as uM/min (also mM/min and nM/min), E as uM (also mM, nM), k as a '
         "dimensionless ratio (the unit may be empty, 'fraction', 'dimensionless' or '1'), all by exact "
         "factors (1, 1000, 0.001); any other spelling for the role is refused. A null operand is 'not "
         "supplied to this reading', never a statement that the paper does not report it. Besides the six it "
         'reads, as the same kind of measurement, one distinct residual variance (per_min_squared, never '
         'negative), which is refused if it is the very measurement that stands in one of the six: '
         'uncertainty already carried by an operand must not be added a second time.\n'
         'What it records of the experiment. Twelve literals, each a quoted passage or null: the molecule, '
         'organism, genotype, construct, preparation, condition, the variable deliberately changed, the '
         'experimental system, the expression host, the entity measured, and the molecular input and output '
         'the source asserts. Two interpretations, each a value of a fixed list with its supporting '
         'passages: the endpoint (oxygen consumption, product formation, substrate depletion, ligand '
         'binding, transport flux, growth, abundance, another measured endpoint, unknown, conflicting) and '
         'the molecular arrangement (single preparation, replacement, coexistence, not applicable, unknown, '
         "conflicting). 'unknown' needs no passage, 'conflicting' needs two different passages, every other "
         "value needs one. The source's kind (primary source, retained extraction, graph extraction, "
         'synthetic fixture) is declared and carried on, as a basis of provenance and not a check of '
         'validity.\n'
         'Model assumptions. The variance status (known, estimated, unknown) and the observation model '
         "(none, or known normal non-negative presence) are fixed lists, and any choice other than 'unknown' "
         "with 'none' needs at least one passage that supports it: the reader never lets an assumption of "
         'the model enter without text for it.\n'
         'The covariance. Where the six operands have a covariance, it is read from a retained JSON file of '
         'a closed form (version, the order q,g,k,E,u,v, the measurement key of each of the six, their units '
         'as written, a 6 by 6 matrix and an origin of reported, derived or synthetic). It is accepted only '
         'if all six operands are present, the keys are the keys this reader computed for those very '
         'measurements in that order, and the units are the units as printed; the matrix is then brought to '
         'the canonical units (each entry times the factors of its row and column), and a measurement read '
         'for two roles must have identical rows and columns for both. A covariance is never supplied by the '
         'model and never assumed zero or diagonal.\n'
         'Why. The calculator needs six values with fixed meanings and units, and a wrong operand (the '
         'instruction to the model warns of a rate per mg of protein taken as a rate, a no-inhibitor control '
         'taken as a blank, a recovery claim taken as a ratio) gives a number that looks right. The reader '
         'therefore only checks custody, the literal numbers and their units, and who owns the covariance; '
         'as its docstring says, those checks are not a proof that the meaning the model gave a passage is '
         "true. Which passage is the net rate and which is the control is the model's part, so each meaning "
         'stays beside its passage. The molecule literal is the assayed molecule, the target of the '
         'experiment, and the store empties the source profile log ratio and the presence index when it is '
         'null.\n'
         'Raises: a refusal with a code and the field, for the whole call, at the first thing wrong. Passes '
         'over: null operands and null literals, which stay null in what it returns (the values, the '
         'observations, the covariance and its origin, the model witnesses and every source it touched).\n'
         'Fixed numbers: the unit factors are exact equivalences. The positive-denominator rule (k, E, u and '
         "v must be above zero) is the calculator's, not the reader's. Nothing here takes a decision from "
         'the Episode.',
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of a family in general: the closed arguments, the callback that authorizes a '
               'source, the identity key of a measurement'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the request form of a family in general: places, quotes and fixed meanings, never a number'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the calculator of a family in general: one cell per component, each with its formula, origin '
               'and reason when empty'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/a_printed_number_is_a_point_only_if_its_surroundings_say_so.py',
               'the checks that keep a bound, an approximation or a cut-off number from being read as a '
               'point'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_storage/LiteratureAssayRepository/what_fills_a_cell_and_what_empties_it_in_the_corrected_rate_sheet.py',
               'what becomes of what this reader returns'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'the calculator these six operands go to: the corrected-rate formula, when each correction '
               'applies, and the stores that empty its cells'))}
