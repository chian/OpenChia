LESSON = {'topic': 'Two reported estimates of a rate are put on one scale and compared in steps (as printed, '
          'converted, descriptive comparison, comparison under a declared common quantity), each step empty '
          'unless what it rests on is established',
 'use_when': 'comparing two published estimates of the same kind of quantity (for example two specific '
             'activities of one molecule from different papers or protocols) where the two may be measured '
             'on different endpoints or denominators, so that a difference, a ratio or a log ratio is '
             'reported only as far as the facts that make it meaningful are established, and a missing fact '
             'leaves an explained empty cell',
 'files': ('task.py',),
 'with': ('measurement_comparison_sheet_schema', 'measurement_comparison_cell_schema'),
 'says': 'Point: populate_measurement_comparison(inputs) is the calculator of the measurement-comparison '
         'family. From the compiled inputs (two estimates called left and right, optionally three more used '
         'for an optical correction, fourteen stated relationships between them, the conversion of each to a '
         'common endpoint, and any supplied covariance) it fills one sheet of cells, 26 named components, of '
         'which the requested ones are returned. What every calculator of a family does alike (a cell with '
         'its formula, origin, conditions and unavailable reason, no threshold, no grade, no credit, exact '
         'arithmetic) is in the pattern lesson on the calculator of a family; this lesson is the ladder '
         'particular to a comparison, and the two lessons beside it take the cells that need a covariance '
         'and the cells that correct a mixed signal.\n'
         'The ladder, from what needs least to what needs most.\n'
         '1. native_left and native_right show each estimate as printed, with its unit and its qualifier (a '
         'bound is shown as a bound, with its relation). They need only that a number was printed: a printed '
         'bound or an approximate value is displayed, but a non-detection or a range is unavailable here and '
         'is never used as a point.\n'
         '2. converted_left and converted_right express each estimate on the common endpoint scale: the '
         "printed value in canonical units times the conversion's multiplier. They are empty unless the "
         'quantity kind is one of the four rate kinds (apparent specific activity, specific activity, '
         'fixed-condition rate, turnover rate), its canonical unit is the common unit the selection names, '
         'the value is a point (a bound, a range or an unresolved value cannot be multiplied and the cell '
         'says which; an approximate point is converted and the cell is marked approximate), and the '
         'conversion is supported in the same direction (an opposite direction, and a conversion whose '
         'coefficients are bounds or approximate, are named unimplemented).\n'
         '3. protocol_difference, protocol_ratio and protocol_log_ratio compare the two converted values as '
         'the two protocols reported them. They need the endpoint relationship to be the same quantity or a '
         'fixed reaction conversion and the denominators to be the same supported basis; nothing is asked '
         'about whether the molecules, preparations or protocols were alike. The ratio is empty when the '
         'right value is zero, the log ratio unless both are positive. Their meaning is the descriptive '
         'comparison of what two protocols printed.\n'
         '4. common_difference, common_ratio and common_log_ratio are the same three numbers under a '
         'stronger claim: that both estimate one common unbiased quantity. They add that a common model was '
         'selected and is not unknown or conflicting, that the constructs are the same supported construct '
         '(an intended variant does not pass), that the preparations estimate one preparation quantity or a '
         'supported common population estimand, that the protocols match except for the intended change, '
         "that both estimates bear on the same quantitative assertion, and that each side's endpoint "
         'validity is supported or a corrected endpoint is supported. A common model whose applicability is '
         "only a stipulated sensitivity puts the value in the cell's conditional fields and sets its status "
         'to conditional scenario, so it can never be read as an established value.\n'
         'Each empty cell carries its reasons in four lists (source, relationship, implementation, domain) '
         'and every reason of a rung it rests on is carried up, so a cell of step 4 that is empty because '
         'the protocols differ says so.\n'
         'Why it is built so: a ratio of two printed numbers is easy to compute and easy to over-read, since '
         'an identical unit does not establish an identical quantity and agreement of two numbers does not '
         'show that they are free of a shared bias (the sheet states this among its remaining limits, with '
         'the limit that unknown systematic errors are not set to zero). So the arithmetic is never withheld '
         'from a plain description of what was printed, and the claim that two numbers measure one thing is '
         'a separate set of cells that opens only on stated relationships. The difference, the ratio and the '
         "log ratio of one comparison are three forms of one fact (the sheet's remaining limits say the "
         'ratio, log and difference of one estimate are dependent), and every cell of the comparison, these '
         'included, carries the same contribution key; the cells of the optical correction carry their own.\n'
         'Beside the cells the sheet lists the dependence between the estimates (two roles that share a '
         'physical estimate are a shared primitive; the stated sampling relation is kept when it is repeated '
         'representation, shared physical estimate, paired observations or independent preparations, and '
         'anything else is written as sampling unknown), the assumptions the cells made, and a fixed list of '
         'what the sheet does not do. Its annotation credit is always null: scoring and credit belong to a '
         'later step.\n'
         'Raises and passes over: malformed inputs raise a contract error naming the field; a missing or '
         'unestablished premise never raises, it empties exactly the cells that need it, so one valid '
         'estimate survives a missing partner.\n'
         'Fixed numbers: the log ratio is taken as log1p of the ratio minus one when the ratio is within one '
         'half of 1, and as a difference of logs otherwise; this only keeps the arithmetic accurate. A '
         'result that is not a finite float is unavailable (numerical_model_range). The arithmetic is exact '
         'on fractions. No decision of an Episode turns on any of them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'compile_measurement_comparison_inputs makes the inputs these cells are worked from; the '
              'relationships, the conversion multipliers and the covariance blocks used above are read and '
              'checked there'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'PROJECTION says for each of the 26 components which roles, relationships and model premises '
              'it rests on; that table is the ladder above written as data'),
             ('literature/literature_measurement_comparison_prompt.py',
              'the instruction under which the model fills the selection whose meanings the ladder tests')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               "the whole path this calculator is one step of, from the model's selection to the saved cell "
               'a judge reads'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'what every calculator of a family does alike, which this lesson does not repeat'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/a_difference_is_standardized_and_combined_only_from_a_supplied_joint_covariance.py',
               'the cells of this sheet that need a covariance of the two estimates'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'the cells of this sheet that correct one estimate for a second species and ask what '
               'interference would reconcile the two'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/a_sheet_carries_what_it_assumed_how_its_inputs_depend_and_what_it_cannot_establish.py',
               'the dependence, the assumptions and the fixed limits the sheet lists beside these cells'))}
