LESSON = {'topic': 'One bounded signed score for a candidate answer, tanh(net / 2) from -1 to 1, with support and '
          "opposition kept, an unknown never written as a measured zero, and the candidate's credit read "
          'apart from the score; made either from the rows of several kinds of evidence or from one complete '
          'total',
 'use_when': 'turning what several kinds of evidence say about one candidate answer into one score from -1 '
             'to 1 that can run for it or against it, where some evidence rests on the same data and must '
             'not count twice, a kind not yet measured must neither add nor oppose, a conflict must not look '
             'like an absence, and the Episode must earn credit for settling questions whether the answer '
             'they bring is for or against',
 'files': ('credit.py', 'task.py', 'messages/final_to_parent.py'),
 'seen_in': (('literature/literature_axis_output.py',
              'axis_output and _score: the plain form, from rows. Per candidate a score record (support, '
              'opposition, net, scalar, status, target_id) and a credit record (resolution_main, credit) '
              'from one sheet, the two never reading each other'),
             ('literature/literature_annotation_scalar.py',
              'the variant from one complete total: _result makes a record of one value from -1 to 1 whose '
              'direction is support above 0, opposition below 0, measured_neutral at exactly 0 and unknown '
              "at None, labelled 'defined_root_index; not_a_function_probability', with its formula, native "
              'inputs and missing inputs; a value outside the range, or a bool, raises and is never clipped. '
              'require_attribution withdraws the value to None (unknown) while the measured inputs stay '
              'readable; bind_contribution adds the annotation, subject, scope and transfer as declared, '
              'checking none of them. It carries no support and opposition apart and no credit. Its record '
              'maker is read by annotation_scalar'),
             ('literature/literature_assay_contribution.py',
              'the same code as literature_annotation_scalar for the other kind of evidence; only where '
              "bind_contribution takes plain from differs (that evidence's own communication form). Its "
              'record maker is read by annotation_scalar of '
              'evolutionary_history_evidence_literature_aggregation.py, and all three of its functions by '
              'annotation_contribution of the storage below'),
             ('literature/experimental_activity_evidence_literature_aggregation.py',
              "annotation_scalar: maps only a complete 'overall' cell whose one source component is the "
              'natural-log evidence ratio to tanh(value / 2); a partial or unavailable cell gives the record '
              'with no value and its reason. The overall total is a sum over experiments, so support and '
              'opposition are netted before the index is made. The sheet it reads holds annotation_credit '
              'null'),
             ('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              'annotation_contribution: no current cell, or more than one, gives a record of None with the '
              'reason; one cell gives annotation_scalar, then require_attribution with what '
              'direct_target_application found missing, then bind_contribution'),
             ('literature/literature_main_sheet.py',
              'merge_main: builds the rows axis_output reads, one per commissioned class for each candidate, '
              'each marked with its dependence unit (dataset, else source) and its credit (the rise of its '
              'resolution since the update before); a commissioned class with no result is a placeholder row '
              '(status unknown, resolution 0.0, credit 0.0)'),
             ('literature/literature_row_contract.py',
              'AXIS_SCORE_CHANNEL and AXIS_CREDIT_CHANNEL (the two records share only assertion_ref), '
              'AXIS_SCALAR_DIVISOR, CROSS_CLASS_COLLAPSE_RULE, and validate_axis, which refuses a scalar '
              'that is not tanh(net / 2) or a number where status unknown needs null'),
             ('literature/literature_page_update.py',
              'page_update: calls axis_output in the same step that updates the sheets and returns the score '
              "records under 'scores', each candidate's credit as one number under 'credit', and the two "
              "joined per candidate under 'axis', validated again"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'update_sheet: the Episode that uses the plain form; its outcome carries the scores and the '
              'credit channel of each update side by side'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit.py',
              "credit: the Episode's credit is the most any update's credit (summed over candidates) has "
              "reached, because an update that regroups earlier results can lower a row's resolution and so "
              'the credit axis_output returns'),
             ('literature/literature_row.py',
              '_scores: the level below, where a result of unknown direction counts 0 and dilutes its '
              "group's mean, while at the axis an unknown row is left out of its unit's mean"),
             ('grading/contribution.py',
              'the one-sided record of the same shape for evidence that can only support: its range is 0 to '
              '1, so opposition never occurs')),
 'says': 'The point. A candidate answer gets one score from -1 to 1, tanh(net / 2), whose sign says whether '
         'the evidence runs for it or against it. Three states are never written the same: a result against '
         'the candidate is information and enters as opposition; a missing result is no evidence either way '
         'and is null with status unknown, never 0; a completed measurement that discriminates nothing is a '
         "result and is kept as a measured zero. Beside the score, and from the same sheet, the candidate's "
         'credit is made as a separate record that never reads the score, and the score never reads it: the '
         'credit pays for settling questions, so a result against the candidate earns as much as one for it '
         'while it lowers the score.\n'
         'The plain form, from rows (axis_output). The main sheet holds one row for each class of evidence '
         'commissioned for a candidate. Rows that share a dependence unit (the dataset they rest on, else '
         "their source) are one unit: its support is the mean of its rows' support and its opposition the "
         "mean of their opposition; a row with no unit is its own unit. The candidate's support is the sum "
         'over units, likewise its opposition; net = support - opposition. So two classes drawn from one '
         'dataset count once and independent units add. A row of status unknown (a placeholder for a class '
         'with no result yet) is left out of every mean and sum. Status: unknown when no row is known '
         '(support, opposition, net and scalar null), measured_zero when every known row is a measured zero, '
         'else measured. Support and opposition are returned beside the scalar because a candidate with '
         'strong evidence both ways has a scalar near 0 like one with little evidence; only the two totals, '
         'and the status measured rather than measured_zero, tell them apart. Every row of a candidate must '
         'name one target (compared after case and spacing are normalized), else it raises: one score is '
         'about one target. Nothing is added or repaired: a row of an uncommissioned class was already '
         'refused upstream, and every record is validated.\n'
         "Its credit. resolution_main is the mean resolution of the candidate's rows over every commissioned "
         "class, a placeholder counting 0.0, and credit is the mean of the rows' own credit, each the rise "
         'of its resolution since the update before, so credit is the fall of the unresolved share 1 - '
         'resolution_main. The mean runs over every commissioned class because a needed class with no result '
         'is not settled: it holds the mean down, and a result for it later raises credit by what it '
         'resolves. The score leaves that same class out because an unknown is no evidence. Nothing here '
         "floors the credit: a later update that regroups earlier results can lower a row's resolution, and "
         "the Episode that reads this call (the page's credit.py) keeps the most any update has reached so "
         "that its credit never falls. The two records share only the candidate's reference, so a caller "
         'hands up one without the other, and nothing here combines the credit of different candidates.\n'
         'The variation, from one complete total (literature_annotation_scalar, and its copy '
         'literature_assay_contribution). Where the evidence of a candidate has already been summed by '
         'declared arithmetic into one total of natural-log evidence ratios, the index is tanh(total / 2) of '
         'that total, only when it is complete, and is kept in a record that labels its direction (support, '
         'opposition, measured_neutral, unknown), keeps its formula, native inputs and the reasons for '
         'anything missing, and says of itself that it is an index and not a probability that the function '
         'holds. What was adjusted, and what it costs: the sum over experiments has already netted support '
         'against opposition, so the record has no two totals, and a total that is 0 because support and '
         'opposition cancel is labelled measured_neutral exactly as one that found nothing; the record '
         'carries no credit (the sheet it reads holds annotation_credit null), and it binds its own subject '
         'in two steps where the rows form has its target on every row: require_attribution withdraws the '
         'value to unknown, keeping the measured inputs readable, when the experiments are not shown to '
         'apply to the target, because an experiment on an unrelated molecule can neither support nor refute '
         'it; and bind_contribution names the annotation, subject and scope as declared, so competing '
         'annotations are never merged. A designer takes the rows form where several kinds of evidence about '
         'one candidate are scored side by side and a conflict between them must stay visible, and where the '
         'Episode earns credit from the same sheet; the single-total form where one total is already the '
         "whole of one kind's evidence and the record must travel to a later combination carrying its own "
         'formula, inputs and attribution. Where evidence can only support, the one-sided record of '
         'grading/contribution.py keeps the value from 0 to 1.\n'
         'Unknown at two levels. Inside one row (literature_row) a result of unknown direction counts 0 and '
         "dilutes its group's mean; at the axis a row of status unknown is left out of its unit's mean. A "
         'designer reusing the mean-inside, sum-across rule decides at each level which of the two an '
         'unknown member is to do.\n'
         'Fixed numbers. The divisor 2 maps evidence in natural-log-ratio units onto (-1, 1), the convention '
         'both forms share; it sets how fast the scalar saturates and is a setting inside scoring code. -1 '
         "and 1 are the index's range: a value outside it is refused, never clipped. validate_axis compares "
         'the scalar with tanh(net / 2) to within 1e-9, a tolerance of a check. The mean inside a unit and '
         'the sum over units are the rule for dependence, not a tuned number. No decision of an Episode '
         'turns on any of them.',
 'shows': 'from function_library.literature.literature_axis_output import axis_output\n'
          'from function_library.literature.literature_annotation_scalar import _result, '
          'require_attribution\n'
          '\n'
          'def row(sheet, status, support, opposition, resolution, unit):\n'
          "    placeholder = status == 'placeholder'\n"
          "    return {'sheet': sheet, 'assertion_ref': 'a1', 'target_id': 'hsp90', 'row_ref': 'm:' + "
          'sheet,\n'
          "            'source_row_ref': 'no_row' if placeholder else 'r:' + sheet,\n"
          "            'row_status': 'unknown' if placeholder else status, 'support': support, 'opposition': "
          'opposition,\n'
          "            'net': None if support is None else support - opposition, 'weight': 0.0 if "
          'placeholder else 0.8,\n'
          "            'resolution': resolution, 'credit': resolution, 'experiments': 0 if placeholder else "
          '1,\n'
          "            'independent_groups': 0 if placeholder else 1, 'dependence_unit_ref': unit}\n"
          '\n'
          "sheet = [row('ligand_binding', 'measured', 1.0, 0.0, 0.8, 'dataset:d1'),\n"
          "         row('activity_rate', 'measured', 0.5, 0.0, 0.6, 'dataset:d1'),\n"
          "         row('endpoint_conversion', 'measured', 0.0, 0.6, 0.5, None),\n"
          "         row('transport_response', 'placeholder', None, None, 0.0, None)]\n"
          'out = axis_output(sheet)\n'
          "score, credit = out['score']['a1'], out['credit']['a1']\n"
          '# the two rows on dataset d1 are one unit (mean 0.75); the independent row adds its opposition; '
          'the placeholder is left out\n'
          "assert abs(score['support'] - 0.75) < 1e-9 and abs(score['opposition'] - 0.6) < 1e-9\n"
          "assert score['status'] == 'measured' and 0 < score['scalar'] < 0.1\n"
          '# the credit counts every commissioned class, the placeholder as 0, and the row against the '
          'candidate earned too\n'
          "assert abs(credit['resolution_main'] - 0.475) < 1e-9 and abs(credit['credit'] - 0.475) < 1e-9\n"
          "assert set(score) & set(credit) == {'assertion_ref'}\n"
          '\n'
          '# a conflict: the scalar is 0, but the status is measured and both totals are kept\n'
          "conflict = axis_output([row('ligand_binding', 'measured', 1.0, 0.0, 0.8, None),\n"
          "                        row('endpoint_conversion', 'measured', 0.0, 1.0, 0.8, "
          "None)])['score']['a1']\n"
          "assert (conflict['scalar'], conflict['status'], conflict['support'], conflict['opposition']) == "
          "(0.0, 'measured', 1.0, 1.0)\n"
          '# the single-total record sees only the netted value: a total of 0 reads as measured_neutral\n'
          "assert _result(0.0, formula='tanh(overall / 2)', inputs={'overall': 0.0})['direction'] == "
          "'measured_neutral'\n"
          "against = _result(-0.4, formula='tanh(overall / 2)', inputs={'overall': -0.85})\n"
          "assert (against['direction'], against['interpretation']) == ('opposition', 'defined_root_index; "
          "not_a_function_probability')\n"
          "withheld = require_attribution(against, missing=['unresolved_attribution'])\n"
          "assert (withheld['value'], withheld['direction'], withheld['native_inputs']) == (None, 'unknown', "
          "{'overall': -0.85})\n",
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the whole path from a raw result to this score in the Episode that calls it: grader, '
               'subscoring sheet, scoring sheet, and when a product is right instead of a sum'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/the_score_follows_the_latest_update_and_credit_holds_its_most.py',
               'how the Episode that reads this call keeps its credit from falling while the score follows '
               'the latest update'),
              ('literature/lessons/literature_row/merge_row/results_of_one_kind_become_one_row_where_evidence_resting_on_one_thing_counts_once.py',
               'how dependence is kept before this score: results of one kind that rest on one thing count '
               'once inside their row, and each main row is marked with the dataset or source unit this '
               'score averages over'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               "where a row's resolution comes from, and why the same verdicts count differently for the "
               'score and for credit'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               'how the single total of the second form is made, by declared arithmetic over one chosen cell '
               'per experiment, and why a partial total never stands in'),
              ('grading/lessons/contribution/correspondence_scalar/what_correspondence_contributes_to_one_proposed_annotation.py',
               'the one-sided record for evidence that can only support, kept from 0 to 1 and withdrawn to '
               'unknown when the evidence is not shown to apply to the target'))}
