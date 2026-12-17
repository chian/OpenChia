LESSON = {'topic': 'The precision of one reported mean, from its printed SD and count: a family built on another '
          "family's reader, three counts kept apart, six named assumptions, and a column of what the source "
          'supports beside a column of what the Episode stipulates',
 'use_when': 'a document prints one value (a kinetic parameter or any single summary) with a standard '
             'deviation and a number of repeats, and a later step needs the uncertainty of that one mean (a '
             'variance, a standard error, a relative error, an interval) while the document may not say what '
             'the repeats were, how the SD was computed or whether the units were independent, and the '
             'Episode should be able to work under assumptions it names while what the document establishes '
             'stays apart from them',
 'files': ('task.py', 'credit.py'),
 'with': ('summary_precision_inputs_schema',
          'summary_precision_sheet_schema',
          'validate_kinetic_summary_precision_inputs'),
 'says': 'Point: populate_kinetic_summary_precision(inputs) takes the one summary its reader read (a Km, '
         'kcat or catalytic efficiency with its printed SD and count) and fills fifteen cells twice: a '
         'source column, in which an assumption counts as met only where the document supports it, and, when '
         'the Episode chose a scenario, a scenario column, in which the assumptions it stipulated count as '
         'met and every cell names the stipulations it used. The fifteen: the reported parameter and SD; '
         'three counts (the printed count, the independent physical preparations, the count the SD was '
         'computed over); the relative SD; the variance of the mean (SD squared over n), its standard error '
         "and relative standard error; and, only when an interval is asked for, the Student-t interval's "
         'level, degrees of freedom, multiplier, half-width and two ends (else interval_not_requested). It '
         'is the precision of a reported mean (the lesson it leads to) adjusted for one mean and no '
         'contrast, where the assumptions behind a variance are to be named rather than taken.\n'
         "The reader. read_kinetic_summary_precision_inputs reuses the kinetic family's reader whole "
         '(read_kinetic_inputs: its source and quote checks, its unit table, its count reader) on a kinetic '
         'selection fixed to one operand (the denominator is null and every comparison relationship is '
         "'unknown' with no quote, so no contrast can be asked for), and adds only the meanings a precision "
         "needs, each tied to quotes: whether the row's footnote applies; what the printed count counts "
         '(physical preparations, statistical estimators, both the same, technical measurements, unknown, '
         'conflicting); an optional separate statistical count, read by the same count reader; and seven '
         'assessments, each source_supported, source_contradicted, unknown or conflicting (whether that '
         'separate count matches the SD, and the six assumptions: one estimate per preparation, the SD '
         'summarizes the counted estimates, an equal-weight arithmetic mean, an SD with n minus one, '
         "independent units with one mean and finite variance, normal sampling units). 'Unknown' needs no "
         "quote; a supported or contradicted state needs one passage and 'conflicting' two different ones, "
         'or the call is refused. The model also chooses a scenario (a count rule and the assumptions it '
         'stipulates, from closed lists) and whether an interval is wanted; stipulating what the source '
         'already supports is refused, so a stipulation always adds something. The parameter and the SD are '
         'handed on as reduced fractions with an exact scale from the unit table, the counts as count '
         'readings, and every number with the byte span of the document it was read from, because a cell '
         "names what it rests on by those spans. The SD states its own unit or inherits the parameter's, and "
         'inherits it only where both are the same known unit read from the same span. '
         'validate_kinetic_summary_precision_extraction reads the whole extraction again from its selection '
         'and the source bytes and requires it identical (detached_source_operand_mismatch).\n'
         "Three counts, never one. Only the count the SD was computed over gives a mean's variance. It is "
         'the printed count when the source says that count counts estimators or technical measurements, a '
         'separate count the source gives when it is assessed to match the SD, or the physical count when '
         'the two mapping assumptions (one estimate per preparation; the SD summarizes those estimates) '
         'hold; a physical count is never silently relabelled, and two routes that give different numbers '
         "empty the cell (statistical_count_conflicting). Unless the source supports that the row's footnote "
         'applies, the two derived counts and everything made from them are empty in both columns. The '
         "scenario's count rule is either the counts the source supports or one estimate per physical "
         'preparation. A stipulation never overrides the source: an assumption the source contradicts or '
         'states two ways empties the cell (scenario_assumption_conflicts_with_source).\n'
         'What each cell needs: the variance and standard error need n of at least two, the n minus one '
         'convention and independent units with one mean, and no central value; the relative standard error '
         'also needs an equal-weight arithmetic mean and a parameter that is not zero, and is worked out '
         'from the exact variance over the parameter squared, so a standard error too small for a float does '
         'not erase it; the degrees of freedom need the SD convention; the multiplier also needs normal '
         "units, so normality is asked of the interval and not of the mean's precision; the half-width needs "
         'an SD above zero; the relative SD needs no count and no assumption. For a Km of 20 uM, an SD of 3 '
         'uM and four preparations with the footnote supported and nothing else established, the source '
         'column gives the relative SD (0.15) and no variance; the scenario column with all six assumptions '
         'stipulated gives a variance of 2.25 uM squared, a standard error of 1.5 uM, 0.075 relative, and, '
         'when an interval is asked for, 3 degrees of freedom.\n'
         "Adjusted against the intervention family's summary form, and when a designer wants each: (1) only "
         'an SD gives a variance; a reported SEM leaves it empty (reported_statistic_not_sd), where the '
         'intervention form takes an SEM squared at its word; (2) the n minus one convention is a named '
         'assumption, which the intervention form does not ask; (3) an interval is offered on request; the '
         'intervention form makes none; (4) the unit table converts scale exactly (M, mM, uM, nM to uM; '
         'seconds to minutes) and a converted cell is marked derived, and a unit the table does not know '
         'empties the cell (unsupported_source_kinetic_unit); the intervention tables hold spellings of one '
         'unit, convert nothing and refuse an unknown spelling; (5) a count may be printed as a word '
         "('four'), and a qualified or ranged count ('at least three') is kept with its status and empties "
         'only the cells that need an exact n; the intervention text route takes only a digit numeral '
         'printed as a point and refuses the rest. Take this design where the document is often silent on '
         'how its spread was made and the Episode should still be able to work under assumptions it names, '
         'with every number saying which it rests on; take the intervention form where arms are compared and '
         'their covariance decides.\n'
         'What the sheet never holds: total uncertainty, an assay error probability and annotation credit '
         'are null; the sheet is one contribution (one_summary_precision_contribution, independence never '
         'inferred) and lists its ten limits, among them that the count, SD, variance, standard error and '
         'interval are not independent evidence, that shared calibration does not shrink with the number of '
         'preparations, and that no contrast between two constructs is made. A contrast of two constructs is '
         "the kinetic family's work, with a covariance from a model it is given.\n"
         'The copies for the two kinds of evidence are the same code: the reader and the calculator differ '
         'only in their imports and their layout.\n'
         "Fixed numbers: the level 0.95 and its quantile 0.975 are a calculation setting (the level cell's "
         "origin is 'proposed', not read from the document); the Episode chooses only whether an interval is "
         "asked for ('none' or 'student_t_95'), and the sheet's schema allows only 0.95 for the level. n of "
         'at least two and n minus one belong to the sample SD itself. The squared-unit names and the unit '
         "table are closed vocabularies, and the schemas' accessors return detached copies. None takes a "
         'decision of an Episode.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations.py',
              'the three counts and their routes, the two columns and what each cell needs'),
             ('literature/experimental_activity_evidence_literature_kinetic_summary_precision_calculations.py',
              'the same calculator for the other kind of evidence: only its imports and layout differ'),
             ('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_inputs.py',
              'the reader: the closed selection, the ten meanings with their quotes, the scenario, the exact '
              'fractions with their spans, the checks at its own door and the rebuild that validates a saved '
              'extraction'),
             ('literature/experimental_activity_evidence_literature_kinetic_summary_precision_inputs.py',
              'the same reader for the other kind of evidence: only its imports and layout differ'),
             ('literature/*_literature_kinetic_inputs.py',
              'read_kinetic_inputs, the count reader and the unit table with exact multipliers, which this '
              'family reuses whole'),
             ('literature/*_literature_kinetic_summary_precision_storage.py',
              'where the reader and calculator are called, and the thirty cell names (source_ and scenario_ '
              'before each of the fifteen) a parent can ask for'),
             ('literature/literature_kinetic_summary_precision_prompt.py',
              'the instruction that tells the model the same limits in words'),
             ('literature/literature_perturbation_summary.py',
              'the other adjustment of the same reasoning: several arms, an SEM squared taken at its word, '
              'covariances, no interval')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               'the reasoning this family applies: what a spread and a count can and cannot supply'),
              ('literature/lessons/literature_perturbation_summary/populate_summary_restoration/the_summary_form_of_an_intervention_adds_what_spreads_counts_and_covariances_support_read_from_text_a_raw_table_or_a_figure.py',
               'the other adjustment: several arms whose differences need a covariance'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               "the pattern every family's calculator follows: cells with reasons, no threshold, no grade, "
               'no credit'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_inputs/read_kinetic_inputs/a_reported_number_of_repeats_is_an_exact_sample_size_only_when_the_words_around_it_say_nothing_more.py',
               'the count reader this family reuses, whose statuses decide whether a count can be n'),
              ('literature/lessons/evolutionary_history_evidence_literature_concentration_window_inputs/validate_concentration_window_extraction/each_stage_of_a_reading_has_a_closed_form_and_is_accepted_only_if_it_is_what_the_stage_before_gives_again.py',
               "the ways a saved reading can be checked; this family's check, reading the sources again and "
               'requiring the same extraction, is the one that re-establishes custody'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_storage/LiteratureKineticSummaryPrecisionRepository/a_returned_cell_cites_only_the_route_that_made_it_and_context_comes_back_in_windows_the_parent_chose.py',
               'the store, and which conditions and spans a returned cell cites'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_storage/summary_precision_cells_schema/a_precision_cell_meets_a_grader_as_a_variance_and_a_count_and_never_as_an_effect.py',
               'what a grader does with these cells'))}
