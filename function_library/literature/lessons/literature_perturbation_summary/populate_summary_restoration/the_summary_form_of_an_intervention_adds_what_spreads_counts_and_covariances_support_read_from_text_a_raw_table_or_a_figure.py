LESSON = {'topic': 'The summary form of an intervention experiment: the point sheet unchanged, and beside it what '
          "each arm's spread and count support, read from printed text, from raw readings per unit or from a "
          'figure, and the variance of a difference of two arms only as far as their covariance is known',
 'use_when': 'an experiment compares two or three arms (an untouched, a perturbed and a restored arm, or any '
             'groups) whose means are printed with spreads and counts, in the text, as raw readings per '
             'experimental unit, or only as bars with error caps in a figure, and the next step needs how '
             'sure each mean and each difference of two arms is, without taking an unknown covariance as '
             'zero and without reading an error bar measured from pixels as a confidence interval',
 'files': ('task.py', 'credit.py'),
 'with': ('read_summary_measurements', 'covariance_variance_enclosure', 'covariance_descriptors'),
 'says': 'Point: populate_summary_restoration(extraction, origin=), reached through '
         "populate_source_summary_restoration, runs the intervention family's point calculator first and "
         'unchanged, then adds for each of the seven roles the summary value, the reported spread, the '
         'reported count, the sample SD of the unit means, the standard error and the variance of the mean, '
         'and for the perturbation contrast (W - K) and the restoration contrast (R - K) the variance of the '
         'difference, a lower and an upper bound on it, and the covariance the two contrasts share through '
         'K. It is the precision of a reported mean (the lesson it leads to) adjusted in two ways: there are '
         'several arms, so the covariance of two means decides how sure a difference is; and a summary can '
         'arrive three ways, each kept with what it is.\n'
         'Three ways a summary arrives (read_summary_measurements). A request takes either the printed text '
         'or a retained data file, never both (choose_retained_data_or_source_measurements); inside a '
         'retained file each entry is typed, raw readings or a figure, and a raw table and a figure together '
         'are refused.\n'
         "(1) Printed text. The request's optional source_measurements part (source_measurements_schema, "
         'used with no retained data file) holds, per role, a selector for the number, for its spread (a '
         'value or interval ends and a coverage) and for its count, and the meanings with their quotes; '
         'read_source_measurements reads them and hands the same closed input to read_summary_measurements, '
         'with no intermediate file. Each number must be one printed point: a bound, an approximation, one '
         'end of a printed interval or a spread printed as a percent is refused. A count is a numeral in '
         'digits, whole and at least one. The endpoint unit is read once, and every endpoint number, and '
         'each spread number of an entry, must come from the same source, representation and artifact as it; '
         'the count need not. An amount with no printed exposure unit is refused. A printed spread arrives '
         "with variance status estimated, never known. A number's identity is the byte span of its digits, "
         'so the same number read twice is one measurement.\n'
         '(2) A retained data file of the same closed form (its version tells the reader of the family to '
         "hand it here): typed values read from the file's bytes (a typed value may carry a digitization "
         'constraint of its own, which must contain it), or raw readings per experimental unit. From raw '
         "readings code averages each unit's readings and then the units, exactly; the count is the number "
         'of units, a typed count that disagrees is refused, and the entry must be declared an arithmetic '
         "mean on the value's scale. Only this route can give a sample SD of unit means and a covariance "
         'from shared units.\n'
         '(3) A figure, named by an entry of a retained file. The entry names the image and a closed '
         'selection of the bar and its caps, and may carry no typed value, typed spread or digitization of '
         "its own; the value is on the endpoint scale and the figure's unit is the role's unit. The mean "
         'comes with a digitization bound of kind conditional_digitization_not_confidence_interval, or stays '
         'empty with the reason the figure reader gave. What a cap means is never read from the picture: the '
         'entry says SD, SEM, an untyped plus-or-minus or a confidence interval, and on which scale. For the '
         'first three, each cap gives a magnitude and the range of magnitudes the pixel tolerance allows, '
         'and a cap on the wrong side of the mean is refused; one cap gives the spread; two caps whose '
         'ranges overlap give the midpoint of the overlap, declared a digitization estimate of one symmetric '
         'spread; two that do not overlap give no spread, keep both ranges and leave the cell empty with '
         'asymmetric_graph_error_readings. For a confidence interval the caps are its ends. An unknown '
         'spread scale leaves graph_spread_scale_unresolved. On a log spread scale a mean or cap read below '
         'zero has no logarithm, and the decimal error this raises refuses the whole reading; a cap read at '
         "exactly zero gives no number for that cap. Both caps' values stay in the spread cell either way.\n"
         'What every entry keeps: closed meanings checked together (the kind of summary; the scale of the '
         'value, endpoint, log10 or ln; the scale of the summary; the kind of spread, sd, sem, confidence '
         'interval, detection limit, untyped plus-or-minus or unreported, each accepted only in its own '
         'shape; how sure the variance is; what the count counted, culture, organism, preparation, '
         'biological unit, technical reading, other or unknown; whether those units were independent). '
         "'unknown' stays unknown. An optional basis per meaning (as reported, an inference the source "
         'supports, a conditional assumption, unresolved) qualifies it and changes no number; '
         'covariance_descriptors, made only when some pair was given a basis, lists the three pairs with '
         'their kind and basis (null where none was given) and never a number. A number without a unit is '
         'not kept, and two roles naming one measurement must be one entry in one unit.\n'
         'The variance of one mean is reached as the precision lesson says (independent raw units, a '
         'reported SEM squared, an SD squared over an independent n above one). Added here: the cell keeps '
         'its scope (technical readings within a unit, preparations, biological units, other, unresolved), '
         'and a variance on a log scale is kept as a cell but cannot enter a difference, which needs '
         'arithmetic means on the endpoint scale.\n'
         'The covariance of two arms comes from three places and no other: a printed covariance of the '
         'means, its unit the endpoint unit squared and read from the same source as its number; a '
         'declaration that the pair is uncorrelated (zero); or paired units, both arms given as raw readings '
         "of the same set of units (at least two, both arms' variances supported), from which the covariance "
         'of the means is worked out exactly and marked estimated (a pair declared paired without that is '
         'refused). The printed-text route offers only the first two and unknown. Any pair not covered is '
         'unknown: the variance cell of that difference is empty (cross_arm_covariance_unknown) and its two '
         'bound cells hold covariance_variance_enclosure(Va, Vb), the range (sqrt(Va) - sqrt(Vb))^2 to '
         '(sqrt(Va) + sqrt(Vb))^2 that holds for every possible covariance, marked '
         'covariance_enclosure_not_confidence_interval. It is computed so that it can only be too wide: '
         'sqrt(Va Vb) is bounded from above by an exact integer square root, the lower end is (Va - Vb)^2 '
         'over the upper end so nearly equal variances are not subtracted, and both ends are rounded outward '
         'to the next float; a positive lower end too small for a float is 0, a lower end too large is the '
         'largest float, and an upper end too large is empty. Where the covariance is known the two bounds '
         'equal the variance. Every set of covariances must be one that can exist (each squared covariance '
         'at most the product of its two variances, and with all six known the 3 by 3 determinant not '
         'negative, tested on exact fractions with no tolerance), or the calculation refuses it. A '
         "difference's variance is known only when both variances and the covariance were known, unknown "
         'when either variance is, estimated otherwise; two scopes that differ give mixed_estimator_scopes. '
         'The covariance shared through K, Cov(W,R) - Cov(W,K) - Cov(K,R) + Var(K), is filled only when both '
         'differences exist and all four terms are known.\n'
         'Units on the printed-text route: endpoint_unit_token turns a printed unit into a lookup token (an '
         'exponent in a superscript tag becomes ^ and the exponent, a minus sign or a hyphen alike; entities '
         'decoded; whitespace dropped; a tag whose content is not a number left as it is), and the witness '
         'keeps the unit as printed. HOURLY_RATE_UNITS and CFU_DENSITY_UNITS map spellings of one unit to '
         'its name and convert nothing: a rate per hour is never rescaled to one per minute; a squared label '
         'squares the whole unit (a variance of a density is CFU_per_mL_squared, never a unit with only its '
         'denominator squared); a density normalized by the optical density at the start is its own '
         'quantity, reached from no other. A spelling the tables do not hold refuses the reading, and a '
         'label cut short by neighbouring letters is refused as partial.\n'
         'When to use which: the point form when a paper prints values only; this form when spreads and '
         'counts are printed; the text route when they are printed in the text or a table; a retained file '
         'of raw readings when the readings per unit are available (it alone gives a sample SD and a '
         'covariance from shared units); the figure when only bars are shown. Why it is built so: reported '
         'spreads, statistics of raw units, sampling variance estimates and digitization constraints keep '
         'different meanings, and no distributional fit, confidence interval or score is invented; the text '
         'route supplies no numerical predictions, missing measurements or assumed covariances.\n'
         'Fixed numbers: none takes a decision of an Episode. 2 to the 256 is how finely the root in the '
         'enclosure is worked out and only keeps it tight; the step of one float outward and the 100-digit '
         'working precision of roots and logs only keep the arithmetic sound; a coverage lies between 0 and '
         '1 and a count is at least one by definition.',
 'shows': 'from function_library.literature.literature_perturbation_summary import '
          'populate_summary_restoration, covariance_variance_enclosure\n'
          "spread = lambda kind, value, scale: {'kind': kind, 'value': value, 'lower': None, 'upper': None, "
          "'coverage': None, 'scale': scale,\n"
          "                                    'variance_status': 'estimated' if value is not None else "
          "'unknown'}\n"
          'def entry(value, sd, n, key):\n'
          "    return {'value': value, 'measurement_id': key, 'value_scale': 'endpoint',\n"
          "            'summary_kind': 'arithmetic_mean' if key else 'unknown', 'summary_scale': 'endpoint' "
          "if key else 'unknown',\n"
          "            'uncertainty': spread('sd', sd, 'endpoint') if key else spread('unreported', None, "
          "'unknown'),\n"
          "            'count': {'n': n, 'unit_kind': 'culture' if key else 'unknown', 'independence': "
          "'independent' if key else 'unknown'},\n"
          "            'raw_units': None, 'graph': None, 'digitization': None, 'meaning_witnesses': []}\n"
          "arms = {'W': (100.0, 6.0, 4, 'w'), 'K': (20.0, 4.0, 4, 'k'), 'R': (90.0, 8.0, 4, 'r')}\n"
          "roles = ('W', 'K', 'R', 'A_reference', 'A_restored', 'B_pert', 'B_rest')\n"
          "extraction = {'values': {r: arms[r][0] if r in arms else None for r in roles},\n"
          "              'measurement_keys': {r: arms[r][3] if r in arms else None for r in roles},\n"
          "              'endpoint_unit': 'fraction', 'exposure_unit': 'unreported', 'design': "
          "'native_deletion_restoration',\n"
          "              'measurement_status': 'validated_ratio_scale', 'same_endpoint_scope': 'yes', "
          "'amount_role': 'unknown',\n"
          "              'orientation': 1, 'summary_data': {'measurements': {r: entry(*arms.get(r, (None, "
          'None, None, None))) for r in roles},\n'
          "                                                 'covariances': [], 'graphs': {}}}\n"
          "cells = populate_summary_restoration(extraction, origin='reported')['cells']\n"
          "print(cells['W_mean_variance']['value'], cells['K_mean_variance']['value'], "
          "cells['K_mean_variance']['variance_scope'])\n"
          "print(cells['perturbation_mean_variance']['unavailable_reason'],\n"
          "      cells['perturbation_variance_lower']['value'], "
          "cells['perturbation_variance_upper']['value'])\n"
          'assert covariance_variance_enclosure(9.0, 4.0) == (1.0, 25.0)\n'
          "extraction['summary_data']['covariances'] = [{'first': 'W', 'second': 'K', 'kind': "
          "'uncorrelated', 'value': None,\n"
          "                                              'variance_status': 'known', 'witnesses': []}]\n"
          "cells = populate_summary_restoration(extraction, origin='reported')['cells']\n"
          "print(cells['perturbation_mean_variance']['value'], "
          "cells['perturbation_mean_variance']['variance_status'],\n"
          "      cells['restoration_mean_variance']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/literature_perturbation_summary.py',
              "read_summary_measurements and its entry check (the three ways a summary arrives, the figure's "
              'caps), the variance of one mean and its scope, the three sources of a covariance and the test '
              'that the set can exist, covariance_variance_enclosure, populate_summary_restoration (the '
              'cells), covariance_descriptors'),
             ('literature/literature_perturbation_source.py',
              'the printed-text route: source_measurements_schema, the unit read once and every number held '
              "to its source, printed spreads marked estimated, a number's identity as the byte span of its "
              'digits'),
             ('literature/literature_perturbation_inputs.py',
              'endpoint_unit_token and the unit tables; where the request offers source_measurements (with '
              'no retained data file) and where a retained file of the summary version is handed to '
              'read_summary_measurements'),
             ('literature/literature_perturbation_calculations.py',
              'populate_source_summary_restoration, the entry; the point calculator whose sheet the summary '
              'form keeps unchanged'),
             ('literature/literature_summary_figure_reader.py',
              'read_summary_figure: the pixel reading of the mean and the caps, and the reasons a reading '
              'could not be made'),
             ('literature/evolutionary_history_evidence_literature_partner_source_fields.py',
              'read_source_number: what counts as one printed point number, and the bounds, approximations, '
              'intervals and percent spreads it refuses'),
             ('literature/literature_perturbation_summary_storage.py',
              'the closed lists the returned cells are typed with, and what was said of each covariance '
              'saved with its quotes'),
             ('literature/literature_perturbation_operands.py',
              'how a variance cell reaches the experiment grader, with its status and scope as '
              'qualifications')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               "the reasoning this form applies to several arms: how a mean's variance is reached and what a "
               'spread and a count can never supply'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/a_restoration_index_is_the_product_of_factors_each_needing_a_fact_the_caller_supplies.py',
               'the point sheet this form keeps unchanged, and what each of its cells rests on'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations/populate_kinetic_summary_precision/the_precision_of_one_reported_mean_keeps_three_counts_apart_and_what_the_source_supports_beside_what_is_stipulated.py',
               'the other adjustment of the same reasoning: one mean, no contrast, named assumptions and a '
               'column of stipulations'),
              ('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               "how the figure's mean and caps are read from ink before they arrive here"),
              ('literature/lessons/literature_perturbation_summary_storage/publish_covariance_meanings/what_was_said_of_each_covariance_is_saved_with_its_quotes_and_checked_again_on_reading_back.py',
               'how what was said of each pair is kept and returned beside the cells that depend on it'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'how another family accepts a supplied covariance only for the exact physical measurements it '
               'names, and why two names never prove two measurements independent'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'where these variances go next: the grader receives them with their status and scope, and an '
               'estimated one never passes as known'))}
