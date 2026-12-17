LESSON = {'topic': 'A time to a stated completion: it is an effect only as an exact time or an exact ratio of two '
          "times, the smaller time being the stronger; a bound such as 'more than 18 h' is kept as its "
          'number beside a fact that it is a bound and is never an effect; a ratio is worked out by code '
          'from two exact times only when both arms were read against the same end state; and the result is '
          "judged on the sampling grid against the time, the two arms' enzyme loadings against each other "
          'and the replicate count, with an unstated check counting less than for a calibrated readout',
 'use_when': 'reading, grading and scoring an experiment whose result is how long a sampled reaction took to '
             'reach a state the paper names (a time to completion or to equilibrium), possibly beside a '
             "reference arm's time and the ratio of the two, where the paper may give only a limit ('more "
             "than 18 h'), a ratio without its two times or two times without the ratio, and where the time "
             'means something only if the arms had the same end state, the same enzyme amount and a fine '
             'enough sampling; also any readout with no calibration whose size depends on how it was sampled '
             'and loaded',
 'files': ('task.py', 'credit.py'),
 'says': 'Point. A time to completion is a relative result: the same enzyme gives minutes or days by the '
         'amount loaded alone, and a time read off samples is only known to the gap between two of them. So '
         'the five files of this kind do three things a share converted at one fixed time (the other kinds '
         'of the end-point class) does not need. They keep a bound as a number with a controlled fact that '
         "it is a bound, and let only an exact value be the effect. They prefer a ratio against the paper's "
         'own reference arm to a bare time, and work one out only when the two times are comparable. And '
         'with no calibration to judge, they judge the grid, the loadings and the count, and let an unstated '
         'check count less. The pattern the five files follow (record, form, criteria, grader, converter) is '
         'taught in the lessons this one leads to; what follows is what this kind adjusts and why.\n'
         'The experiment and its record. One enzyme with one substrate, the reaction sampled over time by '
         'any detector until a stated state (no substrate left, the product no longer rising, the ratio of '
         'two species no longer changing). Not a rate (rates belong to the activity class) and not a share '
         "converted at one time. The quantities are the completion time and its spread, the reference arm's "
         'completion time, the ratio of the two (the reference time over the test time, above 1 when the '
         'test is sooner) and its spread, the sampling interval, the enzyme loading of each arm and the '
         'replicate count; times in s, min or h, loadings in nM, uM or mg/mL. The stated-result fact is '
         'conversion_detected_above_control. The controls are two separate facts, a course without the '
         'enzyme and a course with an inactive enzyme. The state called complete and the detection method '
         'are plain choices kept for the reviewer; no criterion reads them, since a choice carries no source '
         'reference of its own. The four preparation references are never asked, because they are references '
         "to records that no passage states, and the record leaves them unknown; of the class's keys the "
         "enzyme preparation would be the analyte's, and this kind has no immobilized enzyme and no "
         'electrode.\n'
         "A bound is a number with a fact. 'More than 18 h' is stored with its number and unit like a "
         'measured time, and the fact completion_time_is_exact (reference_time_is_exact, '
         'completion_time_ratio_is_exact) answers no; the form asks each exactness fact beside its number. '
         'The record holds a bound as an ordinary point, and the direction function would read any point it '
         "is given as a measured value; so it is the converter's reading of the exactness fact that keeps a "
         'bound out of the effect. A designer of a record of any quantity a paper may state as a limit keeps '
         'the number and a controlled fact beside it, as here.\n'
         'What the model is told to keep apart, and never to compute. A passage about a time states several '
         "numbers in neighbouring words, so the form's meanings and the instruction text keep apart the test "
         "arm's time, the reference arm's time and the ratio (stated only when the passage itself gives it); "
         "each spread in its own quantity's field; the two loadings; the two controls. The model never works "
         'out the ratio from two times nor a sampling interval from a list of sampling times; the quotient '
         'of the two stated times is worked out afterwards by code, in the grader. A value is converted only '
         'by an exact unit change (120 s is 2 min), and one in a unit the field does not offer is '
         'unavailable with the reason unit_not_in_vocabulary. A passage with several time courses is read '
         "for the one that follows the conversion of its substrate by the enzyme it is about. 'No "
         "conversion' never arrives as a time of 0, which the form refuses (every stated number must be "
         'above 0); it arrives as conversion_detected_above_control answered no. The replicate count is a '
         'whole number.\n'
         'The fifteen questions, by what each catches, and the sheet criterion each serves (CRITERIA_MAP). A '
         'time that names no defined end: completion_criterion (measurement_identity). Arms or samples read '
         'differently: matched_endpoint, samples_stopped and sampling_resolution together '
         '(endpoint_alignment, the central criterion of a ratio of times). Reaction not from the enzyme: '
         'spontaneous_course_control (background_alternatives); enzyme_dependence and contaminating_activity '
         '(attribution_supported; a contaminating enzyme is the classic false positive of a long '
         'conversion). A product that is not what it seems: product_identity and mass_balance '
         '(product_identity). A complete state with no known amount: initial_substrate '
         "(conversion_denominator). Arms not alike or a sample not the claim's: matched_loading, "
         'matched_temperature and purified_enzyme (condition_scope); native_reaction (assertion_relevance). '
         'Too few runs: replicates (sampling_basis; repeated reads of one mixture are not replicates). The '
         "class's calibration and matrix criteria get no member and are not selected: this kind reads a time "
         'from the pattern of the signal, not an amount through a calibration, and its record holds no '
         'matrix check. spontaneous_course_control reads two facts: either course stated done supports it, '
         "and it conflicts only when neither is yes and one is no. matched_loading: a stated 'not the same "
         "loading' conflicts before any number is read; when both loadings are stated in one kind of unit "
         '(both molar, nM or uM, or both mass, mg/mL; a molar and a mass loading are never compared) their '
         'fold difference, whichever arm has more, so never below 1, goes to the sheet even when the fact '
         'says yes: where both numbers are given they decide and the stated yes is not read; with no '
         "comparable numbers the fact alone answers. In this converter the quote support of each member's "
         "fields lowers that member's degree before the smallest degree of the members is taken.\n"
         'Which number is the effect. The grader works out the test time and the reference time in minutes '
         'and their quotient (reference_over_completion) from the stated numbers whatever the exactness '
         "facts say, and judges nothing; whether the quotient may stand as a ratio is the converter's "
         "decision. The converter takes, in the class's order: the stated ratio when its exactness fact is "
         'yes; else the ratio worked out from the two times, only when both times are exact AND the paper '
         'says the same completion state was used in both arms (unknown is not enough: times read against '
         "different end states are not comparable), marked origin 'derived', citing the two times and the "
         'three facts and taking the weakest of their quote supports, with no variance of its own '
         '(ratio_derived_from_two_times_has_no_stated_spread); else the exact completion time in minutes. A '
         'ratio stated only as a bound does not stop the derived one from being tried. A stated effect cites '
         'its exactness fact beside its own quote and takes the weaker of the two supports. An exactness '
         'fact left unknown keeps the number out, as a no does. The ratio comes first because it is read '
         "against the paper's own reference arm, where a bare time depends on the enzyme and substrate "
         'loaded. When nothing is exact the effect stays empty '
         "(no_completion_time_or_ratio_given_as_an_exact_value) and the paper's own answer to "
         'conversion_detected_above_control stands as the stated result with its references and support; a '
         "bound in words ('not complete after 18 h') is no detection by itself, only that fact decides.\n"
         'Which way is stronger. The ratio runs on the log scale from 1 (no faster than the reference) to '
         '1000 (three orders of speed-up, the practical range of a time comparison). The time runs '
         'backwards: 1440 minutes is the noise end, because a reaction that needs a day is hard to tell from '
         'slow background chemistry and enzyme decay, and 1 minute the strong end, the fastest an ordinary '
         'sampled assay resolves. A quantitative result never opposes; the criteria lower the weight only.\n'
         'The three judges, each on the scale its cause gives. The sampling grid: a completion seen at a '
         "sample is anywhere after the sample before it (completion 'at 4 h' from samples at 0, 4 and 24 h "
         "lies between 0 and 4 h), so the interval over the time is the time's relative uncertainty; full "
         'agreement up to 0.1 (about 0.04 decades of the ratio scale), none at 1.0, where the time is in '
         'effect a bound, linear between; a coarse grid is weaker evidence and never conflicting. The '
         'loadings: the time to a given conversion is about inversely proportional to the enzyme amount, so '
         'an arm with ten times more enzyme finishes about ten times sooner without being any better; full '
         'agreement up to 1.5-fold (how far two loadings called equal differ by pipetting or a nominal '
         'against a measured amount), none at 1000-fold, the whole span of the ratio scale, linear in the '
         'log of the fold (10-fold gives about 0.71); at or beyond 1000-fold the verdict is conflicting, '
         "because the paper's own numbers show the comparison is not like for like. The replicates: the "
         'shared replicate rule with three independent time courses as full agreement and one run giving '
         'about 0.58 (min(1, sqrt(n / 3))), a time course by NMR or HPLC often being run once; independence '
         'not stated is unknown.\n'
         'How much what is left unsaid counts. The default weight of an unstated check is 0.70, the lowest '
         'of the end-point kinds, because a bare time has no reference range one would trust if the paper '
         'said less. Per criterion: measurement_identity 0.55 (no stated end state, no defined estimate), '
         'endpoint_alignment 0.60 (different end states or grids make the arms not comparable), '
         'background_alternatives 0.65 (times of hours are where spontaneous chemistry competes), '
         'attribution_supported 0.60 (a contaminating enzyme is rarely examined), product_identity 0.75 '
         '(substrate loss is usually seen with the product), conversion_denominator and sampling_basis 0.85 '
         "(benign when unstated). The magnitude of a stated 'conversion detected' is 1.1, under the 1.3 of "
         'the chromatographic and NMR end points and the 1.4 of the mass-spectrometric one, since a time is '
         'relative to the loading and to the end state chosen.\n'
         'Fixed numbers. The unit tables (minutes per s, min and h; nM, uM and mg/mL with the kind of each) '
         "are exact by definition. The scale ends, the judges' limits and the weights are settings inside "
         'scoring code, each kept with its reason and marked for expert review: they trade how strictly the '
         'method is held to practice, and no choice of an Episode turns on them. The vocabularies and the '
         'bound that a number is above 0 decide nothing.\n'
         'When a designer makes these adjustments: for any result whose size depends on how the experiment '
         'was sampled and loaded (a time, a half-life, a lag), keep a stated limit as a number with a fact '
         "and never as the effect; prefer the comparison with the paper's own reference arm and compute it "
         'in code only when the arms were read alike; judge the sampling against the quantity itself; '
         "compare the two arms' amounts on the scale the quantity responds to and let the numbers outrank "
         'the statement; and put the weight of an unstated check where an unstated detail would most '
         'mislead. Where the result is a share or an amount read through a calibration, the kinds read from '
         'a standard or from integrals are the model instead.',
 'shows': 'from function_library.literature import literature_endpoint_time_course_completion_record as R\n'
          'from function_library.literature.literature_endpoint_time_course_completion_grader import '
          'grade_endpoint_time_course_completion\n'
          '\n'
          "quantities = {n: R.unavailable(R.UNITS[n][0], n, 'not_stated_in_passage') for n in R.QUANTITIES}\n"
          "for name, value, unit in (('completion_time', 2, 'h'), ('reference_completion_time', 24, 'h'), "
          "('sampling_interval', 30, 'min'),\n"
          "                          ('enzyme_loading_test', 1, 'uM'), ('enzyme_loading_reference', 100, "
          "'nM'), ('replicate_count', 2, 'count')):\n"
          "    quantities[name] = R.point(value, unit, name, ['span_' + name])\n"
          "facts = {n: R.fact('unknown') for n in R.FACTS}\n"
          "facts['same_loading_in_arms'] = R.fact('yes', ['span_same_loading'])\n"
          "facts['independent_replicates'] = R.fact('yes', ['span_replicates'])\n"
          "facts['reference_time_is_exact'] = R.fact('no', ['span_reference_bound'])   # the reference time "
          'is only a bound\n'
          "record = {'version': R.VERSION, 'experiment_type': R.EXPERIMENT_TYPE, 'experiment_ref': 'e1', "
          "'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "          'preparations': dict.fromkeys(R.PREPARATION_KEYS), 'quantities': quantities, "
          "'spread_kind': None, 'completion_criterion': None,\n"
          "          'detection_method': None, 'facts': facts, 'choice_support': {}, 'spans': {}}\n"
          'graded = grade_endpoint_time_course_completion(record)\n'
          '# the grid, the loadings (1 uM against 100 nM) and the count are recorded for the sheet, not '
          'judged\n'
          "assert graded['native']['sampling_interval_over_time'] == 0.25 and "
          "graded['native']['loading_fold'] == 10.0\n"
          "assert graded['reasons']['matched_loading'] == 'loading_recorded_for_the_sheet'   # the numbers "
          'go on although the fact says yes\n'
          "assert graded['reasons']['replicates'] == 'replicate_count_recorded_for_the_sheet'\n"
          '# the quotient of the two times is worked out even from a bound; the converter reads the '
          'exactness facts and decides\n'
          "assert graded['native']['reference_over_completion'] == 12.0\n"
          "assert graded['native']['facts']['reference_time_is_exact']['answer'] == 'no'",
 'runs': 'python',
 'seen_in': (('literature/literature_endpoint_time_course_completion_converter.py',
              'the effect chosen from _stated_effect (exactness fact yes, its refs and the weaker support) '
              "or _derived_ratio (both times exact and the same end state, origin 'derived'); the "
              'qualitative path when nothing is exact; CRITERIA_MAP with calibration and matrix left out; '
              'JUDGES with the grid, loading and replicate limits and the reason beside each constant; quote '
              'support applied to each member before the smallest degree'),
             ('literature/literature_endpoint_time_course_completion_grader.py',
              'times taken to minutes, and reference_over_completion and the sampling interval over the '
              'completion time worked out whatever the exactness facts say; spontaneous_course_control read '
              'from two facts; loading_fold only within one kind of unit and after a stated no has already '
              'conflicted; the three numbers handed over with _recorded_for_the_sheet'),
             ('literature/literature_endpoint_time_course_completion_criteria.py',
              'the fifteen questions, each with what it reads and every status it returns: eleven read one '
              'stated fact each, spontaneous_course_control reads two, and sampling_resolution, '
              'matched_loading and replicates hand a number to the sheet; MIN_PER_UNIT and LOADING_SCALE, '
              'the only constants, exact by definition; the fields kept without a question (the exactness '
              'facts, the stated-result fact, the spreads and the two choices)'),
             ('literature/literature_endpoint_time_course_completion_extraction.py',
              'MEANING keeps the three times and the two loadings apart and asks each exactness fact beside '
              'its number; quantities above 0 and the count a whole number; record_from_answer turns a '
              'stated field into a point and an unstated fact into unknown'),
             ('literature/literature_endpoint_time_course_completion_record.py',
              'the quantities and their units, the nineteen facts with the three exactness facts and '
              'conversion_detected_above_control, the two choices kept for the reviewer, the preparation '
              'keys left unknown'),
             ('literature/literature_leaf_extraction.py',
              'ENDPOINT_TIME_COURSE_COMPLETION_INSTRUCTIONS: the method as the model is told it, the fields '
              'to keep apart, how to answer a bound, the no-calculation and exact-unit rules'),
             ('literature/literature_row_contract.py',
              'ENDPOINT_STRENGTH_ANCHORS for completion_time_ratio and completion_time (the time running '
              'backwards) and ENDPOINT_EFFECT_ORDER with the reason of the order; WEIGHT_UNKNOWN_BY_TYPE, '
              'WEIGHT_UNKNOWN_BY_CRITERION and QUALITATIVE_LOG_RATIO of this kind with their reasons'),
             ('literature/literature_endpoint_conversion_direction.py',
              "select_endpoint_effect takes the first point in the class's order; endpoint_strength reads "
              'whatever point it is given, which is why the converter keeps a bound out'),
             ('literature/literature_endpoint_nmr_converter.py',
              'a kind of the same class that fills a share converted from integrals and has no exactness '
              'fact; its judges are relaxation, noise, the acquisition window and the detection limit'),
             ('literature/literature_endpoint_hplc_uv_grader.py',
              'a kind of the same class that records a calibration where this one records a grid and two '
              'loadings')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the assembly every kind of the class shares: empty roles with reasons, the smallest degree '
               "of a criterion's members, the variance rules, the stated yes or no when no effect is filled"),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'the pattern of the judges and the questions asked of each researched value'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               "why the ratio stands before the bare time in the class's order, and why the time scale runs "
               'backwards'),
              ('literature/lessons/literature_endpoint_colorimetric_converter/convert_endpoint_colorimetric/a_fixed_time_end_point_is_one_stated_quantity_and_each_method_varies_how_it_holds_its_control_the_whole_and_its_calibration.py',
               'the other kinds of the end-point class, which read a share or an amount through a '
               'calibration and are the model where one is used'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'the same comparison of two times made in a family of measurement, also refused unless the '
               'source states that the end points match'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'the other treatment of a printed limit: carried through the arithmetic as an exact interval, '
               'where a derived quantity must still be worked out from it'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the whole scoring of a document this converter is one step of: each kind's grader, then its "
               'converter through one table, then who was measured and what was asked, the direction by '
               'class, the rows, the score and the credit'))}
