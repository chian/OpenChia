LESSON = {'topic': "A relative squared deviation from a stated nominal value, made of a recovery pair's bias and a "
          'reported coefficient of variation, is shown as a supported estimate only when three stated links '
          'hold, and otherwise is kept visibly conditional',
 'use_when': 'turning a reported precision (a coefficient of variation) and a reported recovery of a '
             'standard into one number for how far a measurement lands from its nominal value, when the '
             'source gives only displayed summaries and no replicate values, and the number must not be '
             'mistaken for a measured or verified error of prediction',
 'files': ('task.py',),
 'with': ('measurement_validation_cell_schema', 'measurement_validation_sheet_schema'),
 'says': 'populate_measurement_validation(extraction) turns what the reader kept into a sheet. For each '
         'coefficient of variation (CV) selected it fills six cells: the CV as printed (reported_cv); the '
         'same in fraction units (cv_fraction, a printed percent divided by 100); the squared relative bias '
         'of the recovery pair (relative_bias_squared); a relative variance, (CV fraction x recovery) '
         'squared; the relative squared deviation from the stated nominal, which is the squared bias plus '
         'that variance; and the same deviation as a percent root mean square, 100 x its square root. The '
         "last three are the plug-in cells: the printed summaries stand in where the population's true mean "
         'and spread would go. The arithmetic is an identity, so it needs no assumption that the '
         'measurements are normal or independent; no division by the number of replicates, no correction for '
         'sample size and no weighting is added.\n'
         'When the plug-in cells are supported. What they mean depends on three links that the Episode '
         'stated, each with its quote: the displayed mean and the precision summarize the same population '
         "(mean_precision_population is 'same'); the CV is divided by that displayed measured mean "
         "(cv_denominator is 'displayed_measured_mean'); the recovery pair describes the same standard "
         "context as the precision (recovery_context is 'same'). Only when all three hold are the plug-in "
         'cells populated, with interpretation estimated_plugin. When any link is different, unknown or '
         'conflicting, the same arithmetic is done but its result is put in conditional_value, value stays '
         'empty, the status is conditional, the interpretation is conditional_plugin, and the reasons name '
         'the link that failed (for example cv_denominator_unknown). A reader who takes value cannot take a '
         'conditional number for support. Even a supported plug-in is marked an estimate: each plug-in cell '
         'carries the assumptions it rests on (the displayed measured amount stands for the population mean; '
         'the CV is the population SD over that displayed mean; recovery and precision describe one '
         'measurement population; the nominal is the reference value and not an established error-free '
         'truth; the displayed summaries give plug-in estimates, not known moments), and its qualifications '
         'say that a plug-in from displayed summaries is not an unbiased empirical or verified predictive '
         'error and gives no uncertainty of the mean, of the CV or of the loss.\n'
         'When a cell is empty. A plug-in cell has no number at all, and says why, when the recovery pair '
         "failed its checks (the pair's reasons are copied in); when the CV is a bound (less than, at most, "
         'greater than, at least: bounded_precision_plugin_unimplemented); when the reader kept it as an '
         'approximation, a range or a value that is not finite (its own reasons are copied in); when the CV '
         'is negative as a point or an upper bound, or zero as a strict upper bound '
         '(negative_reported_CV_incompatible, which is also written beside the printed CV cells, whose '
         'values stay as printed); and when the displayed recovery is not positive '
         '(nonpositive_displayed_measured_mean). Each cell is emptied by what it needs and nothing else: the '
         'CV cells do not need the pair, and the squared bias does not need the CV, so a CV that is only a '
         'bound still gives cv_fraction with its relation, and a failed pair still leaves the CV cells.\n'
         'What is kept apart. Each CV carries its basis (within run, between run, between preparation, '
         'unspecified, unknown, conflicting) and has its own six cells; the basis does not change the '
         'arithmetic, and the sheet states that within-run and between-run precision are alternative bases '
         'and are never added. The variance, the deviation and the percent root mean square are one '
         'contribution, not three supports (they share a contribution key; the sheet says the loss and the '
         'root mean square are the same contribution); the squared bias is keyed to the pair, and the two '
         "printed CV cells to the CV's measurement key. A reading of how the recovery and the precision were "
         'validated (validation_relation) is kept with its quotes but no cell uses it, and the sheet says '
         'validation independence is not inferred. Every sheet and every row carries the same fixed list of '
         'qualifications, among them: no uncertainty of the nominal stock is quantified; the recovery bias '
         "and the precision reuse the original measurements; a reporter's response does not identify a "
         'product or a productive coupling; target correspondence and final annotation credit are outside '
         'this operation (annotation_credit is null). The cell schema fixes, for each component, its formula '
         'and its meaning as constants, and the sheet schema fixes the version, the qualifications and the '
         "null credit, so a cell cannot carry another component's formula and a saved sheet that does is "
         'refused when read back.\n'
         "Circumstance: a source reports a method's precision as a CV and checks the method by recovering a "
         "prepared standard, and a larger sheet needs one number for the method's closeness to its nominal "
         "that says what it rests on. The sheet is a list of the displayed summaries' implications, honestly "
         'labelled; a measure of error from the replicate values themselves is not made here.\n'
         'Fixed numbers: the 100 is the percent definition; the square root of the deviation is exact when '
         'its numerator and denominator are perfect squares and otherwise worked to 65 significant digits '
         'with the exact value left empty, which only keeps the float accurate. No decision of an Episode '
         'turns on any of them. The count of three links is not a threshold: it is the three statements the '
         'arithmetic needs to mean what it names.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_validation_inputs.py',
              'RELATIONSHIPS: the five readings the Episode states for each CV (basis, '
              'mean_precision_population, cv_denominator, recovery_context, validation_relation); the '
              'population, denominator and recovery context decide what is shown as supported; the basis is '
              'carried'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_storage.py',
              'COMPONENTS, FORMULAS and QUALIFICATIONS of this file are what a saved sheet and each row '
              'handed up are checked against'),
             ('literature/evolutionary_history_evidence_literature_calibration_recovery_calculations.py',
              'the recovery and relative bias cells this calculation takes as its operands; _q and _float of '
              'that file are the exact-fraction and float conversion used here'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/literature_measurement_validation_prompt.py',
              'MEASUREMENT_VALIDATION_TASK: the instruction that tells the Episode to keep unknown or '
              'conflicting links, to keep conditional arithmetic visibly conditional, not to call a plug-in '
              'a source-reported or unbiased empirical error, and not to add within-run and between-run '
              'precision')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_inputs/measurement_validation_population_schema/a_link_between_two_reported_numbers_is_a_stated_reading_with_a_quote_from_a_closed_list_and_unknown_is_allowed.py',
               'how the Episode states the three links with their quotes, and why an unknown link is kept '
               'unknown rather than read from adjacent rows or equal values'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'how the recovery and its relative bias are taken from an earlier sheet by name, and how '
               'recovery_pair_reasons decides whether the two rows are one pair'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_calculations/populate_measurement_validation/a_reported_control_separation_statistic_is_kept_as_printed_and_re_expressed_only_by_its_own_formula.py',
               'the other half of this sheet: the control-separation statistic, which needs no recovery '
               'pair'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the rules every calculator of a family follows (a cell for each component, a named reason '
               'for an empty one, no threshold, grade or credit), which this one applies'))}
