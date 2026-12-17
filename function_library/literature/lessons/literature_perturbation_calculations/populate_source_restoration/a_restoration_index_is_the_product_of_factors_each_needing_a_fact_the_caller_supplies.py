LESSON = {'topic': 'A restoration index from an experiment that takes something away and puts it back: one factor for '
          "each way the evidence could fail to show the effect is the thing's own, each filled only when the "
          'fact it needs is supplied',
 'use_when': 'turning the three arms of an intervention experiment (untouched, perturbed, restored) into '
             'numbers that say how strongly the experiment ties an effect to the thing that was removed and '
             'restored, where the design, the calibration of the endpoint, which measurements are the same '
             'and the bounds on other contributions are facts for the Episode that read the paper to state, '
             'never for the calculation to guess',
 'files': ('task.py', 'credit.py'),
 'says': 'populate_source_restoration(inputs) takes seven primitive values: W, the reference arm; K, the '
         'perturbed arm; R, the restored arm (all endpoints in one unit); A_reference and A_restored, one '
         'nominated amount of the molecule outside the intended change; B_pert and B_rest, bounds in '
         'endpoint units on what else could account for the perturbation effect and the restoration effect. '
         'It takes with them a measurement key for each, the design, whether the endpoint is on a validated '
         'ratio scale, whether the arms share one endpoint, the role of the amount (nuisance or the intended '
         'change), an orientation of plus or minus one and the origin. It gives back the three endpoints and '
         'these cells.\n'
         'perturbation_difference is W - K; symmetric_effect is (W - K)/(W + K), the effect as a share of '
         'the two arms; restoration_fraction_raw is (R - K)/(W - K), not clipped, so a restoration beyond '
         'the reference shows as more than one; restoration_agreement is clip(1 - |R - W|/|W - K|, 0, 1), '
         'how closely the restored arm returns to the reference, so overshooting is penalized as '
         'undershooting is; amount_comparability is the smaller over the larger of the two nuisance amounts; '
         'perturbation_isolation is clip(1 - B_pert/|W - K|, 0, 1) and restoration_isolation is clip(1 - '
         'B_rest/|R - K|, 0, 1), how much of each effect is left once the supplied bound is taken off; '
         'effect_isolation is the smaller of the two; and reference_restoration_index is orientation x '
         'symmetric_effect x restoration_agreement x amount_comparability x effect_isolation. Every factor '
         'but the effect is between 0 and 1, so the index can only be weakened by a factor, never '
         "strengthened, and its sign is the effect's sign set by the orientation, which says the direction "
         'the assertion claims. The index is marked as proposed, a convention (its condition '
         'source_restoration_convention) and not a probability.\n'
         'Why each factor needs a fact the caller supplies. The calculator does not infer the design, the '
         'calibration, the identity of measurements or any bound: a bound is never taken from an absent '
         'control. The two arms are compared only with a validated ratio scale and the same endpoint; the '
         'restoration cells also need one of the two designs that really restore (deleting a native copy and '
         'putting it back, or perturbing selectively and restoring), so any other design (a variant '
         'replacement, a reconstitution, another explicit design, an unknown or conflicting one) still gives '
         'the endpoints and the perturbation cells and leaves every restoration cell empty with '
         'restoration_design_not_established. The amount is compared only when it is declared a nuisance '
         'amount outside the intended change; an amount that is the intended change leaves the cell empty '
         '(amount_is_intended_change), and an undeclared role leaves it empty too. Arms count as distinct '
         'measurements only when their keys differ, and equal numbers under different keys prove nothing '
         'either way; a key shared by two roles must carry the same value and unit or the input is refused.\n'
         'Each missing fact empties exactly the cells that rest on it, with the reason from the closed list, '
         'and the index is empty when any factor it multiplies is empty (it names the first reason: the '
         'effect, then the restoration, then the amount, then the isolation, then the orientation); the '
         'factors that can be made stay, so they remain readable as diagnostics. A raw fraction too extreme '
         'to be a float does not erase an agreement that can be shown. The two cells for a lower and an '
         'upper bound of the index are always empty (joint_uncertainty_unreported).\n'
         'Use this shape when the experiment itself offers a restoration arm. When a document gives only the '
         'effect of removing something, the perturbation cells are all there is; and when the question is '
         'how precisely the arms were measured, the summary form (populate_source_summary_restoration) adds '
         'the variances.\n'
         'Fixed numbers: the clips to 0 and 1, the smaller-over-larger of the amounts, the minimum of the '
         'two isolations and the sign of plus or minus one define the measures themselves, and the '
         "arithmetic is exact on fractions of the numbers read. They are the calculation's own definitions, "
         'inside automatic scoring, and take no decision from an Episode.',
 'shows': 'from function_library.literature.literature_perturbation_calculations import '
          'populate_source_restoration\n'
          "inputs = {'values': {'W': 100.0, 'K': 20.0, 'R': 90.0, 'A_reference': 10.0, 'A_restored': 8.0, "
          "'B_pert': 8.0, 'B_rest': 7.0},\n"
          "          'measurement_keys': {'W': 'm1', 'K': 'm2', 'R': 'm3', 'A_reference': 'm4', "
          "'A_restored': 'm5', 'B_pert': None, 'B_rest': None},\n"
          "          'endpoint_unit': 'fraction', 'exposure_unit': 'molecules_per_cell', 'design': "
          "'native_deletion_restoration',\n"
          "          'measurement_status': 'validated_ratio_scale', 'same_endpoint_scope': 'yes', "
          "'amount_role': 'nuisance',\n"
          "          'origin': 'reported', 'orientation': 1}\n"
          "cells = populate_source_restoration(inputs)['cells']\n"
          "print(round(cells['reference_restoration_index']['value'], 3))\n"
          "inputs['design'] = 'variant_replacement'\n"
          "cells = populate_source_restoration(inputs)['cells']\n"
          "print(cells['perturbation_difference']['value'], cells['amount_comparability']['value'], "
          "cells['reference_restoration_index']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/literature_perturbation_summary.py',
              "populate_summary_restoration runs this calculator first and adds the means' variances beside "
              'its cells'),
             ('literature/literature_perturbation_storage.py',
              "populate calls the reader, then this calculator, and keeps the sheet; the caller's facts "
              'arrive through the reader')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               "what every family's calculator does alike, of which this is one"),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'which cells of this sheet reach the experiment grader as operands (the endpoints, the '
               'differences and their variances), and why the index stays a diagnostic'),
              ('literature/lessons/literature_perturbation_summary/populate_summary_restoration/the_summary_form_of_an_intervention_adds_what_spreads_counts_and_covariances_support_read_from_text_a_raw_table_or_a_figure.py',
               'the summary form, which runs this calculator unchanged and adds how sure each mean and each '
               'difference of two arms is'),
              ('literature/lessons/literature_received_partner_contract/partner_cells_schema/the_take_away_and_put_back_experiment_received_as_closed_rows_for_a_grader_with_its_comparisons_carried_as_checks.py',
               'the same three arms received as closed rows for a grader, where a comparison may stay '
               'unresolved and no index is made'))}
