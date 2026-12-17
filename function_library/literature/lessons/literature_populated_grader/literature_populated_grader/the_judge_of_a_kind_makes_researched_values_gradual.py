LESSON = {'topic': 'The sheet-side judge of a kind: every number its grader recorded is judged against values '
          'researched for that method, made gradual so that quality can vary around them',
 'use_when': 'turning a measured quality fact (a count, a ratio, a gap between two estimates, a deviation '
             'from an expected value) into a degree of agreement between 0 and 1, where a pass or fail at '
             'one limit would misjudge near misses and one formula for every method would be wrong for most '
             'methods',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_*_converter.py',
              'JUDGES, _criterion and the EXPERT_REVIEW constants with their reasons'),
             ('literature/literature_populated_grader.py',
              "JUDGES: the judge of every kind, picked by the record's kind")),
 'says': "Each kind's converter, literature_<kind>_converter.py, holds the judgement its grader does not "
         'make. Its JUDGES maps (criterion, the reason the grader handed the criterion over with) to a judge '
         "function, and _criterion(graded, name) gives the grader's own answer unless the grader handed the "
         "recorded number to the sheet, in which case it gives the judge's; JUDGES in this file collects "
         "_criterion for every kind. The judge's numbers are researched for that method, criterion by "
         'criterion: what is generally reasonable in its practice and its physics (a calorimetric '
         "titration's window of c = n [cell] / KD, a concentration series that brackets the constant, a "
         'gigaohm seal, a mass balance closing within the summed error of its species). Each is a named '
         "constant marked EXPERT_REVIEW with its reason beside it (the module's own text cites the method "
         'sources, many of them from memory and not checked), so an expert can correct it. Then the value is '
         'softened, never cut: full agreement at or past the researched good value, falling smoothly to none '
         "at a researched value where the measurement no longer means anything, on the scale the method's "
         'physics gives (linear, linear in the log of a fold, linear in the occupancy c / (c + KD), in log10 '
         'of a dimensionless number, in a leak conductance 1 / R). A value at or beyond that far end is '
         "conflicting: there the paper's own numbers show the standard is not met. Where several limits bear "
         "on one criterion the weakest degree counts, and where the paper's own numbers give a better scale "
         '(a chi-squared against the stated noise) it is used beside the researched one, never instead. A '
         'count below its researched minimum (points of a curve, injections, standards) only lowers the '
         'degree and is never conflicting: a short series is weaker evidence, not evidence against. '
         'Replicates mean precision in every kind: with independence stated yes the degree is min(1, sqrt(n '
         '/ minimum)), because the standard error of a mean falls as one over the root of n; independence '
         "not stated is unknown; a stated no stays the grader's conflicting. No judge puts the weight of an "
         'unknown criterion inside a degree: a degree describes a stated value, and when nothing is stated '
         'the criterion stays unknown. Every researched value is asked: what failure does it catch; is it '
         "general practice or one lab's or instrument's; should its scale be absolute or relative to "
         'something the paper states, and does the grader record that; how badly does a wrong value mislead, '
         'and does the shape follow that (steep where small changes matter, gentle where they do not); is it '
         'consistent with the other kinds. The answers are written beside the constants, and a fact the '
         'answers need that the grader does not record is a gap in the grader, closed by adding it to the '
         'record. Why gradual, and why per method: a researched value is what a method generally achieves, '
         'so a hard cut there scores a near miss like a gross failure and leaves no room for the variation '
         "of real experiments; one formula for every method ignores each method's science; and dropping the "
         'researched values for comparisons inside the paper alone loses the reference range that makes a '
         'single stated value interpretable. The researched values are settings inside scoring code: they '
         "trade how strictly each kind's quality is graded, no choice of an Episode turns on them, and each "
         'carries its reason beside it.',
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the grader that records each number and hands it on with a reason ending in '
               '_recorded_for_the_sheet'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               "the assembly every converter shares around its judges: how a kind's criteria combine onto "
               "its class's sheet"),
              ('literature/lessons/literature_row_contract/weight_unknown/how_much_an_unstated_check_counts_is_set_per_kind.py',
               'how much a criterion still counts when nothing is stated, set per kind with its reasons'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how the degree a judge gives is read: as the weight of the result in the score and as '
               'resolution for credit'),
              ('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               'one family of judges worked out in full: the regime of a titration in solution judged '
               "against the paper's own constant"))}
