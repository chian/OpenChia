LESSON = {'topic': 'A correction the source already applied is an identity in the arithmetic and is never repeated; '
          'every intermediate quantity that can be formed from what is eligible is kept, each with the '
          'reason it is empty',
 'use_when': 'deriving one comparable quantity from measurements that may be partly corrected already (a '
             'rate already net of background or already per molecule, a contaminant or recovery already '
             'removed), where applying the full formula to whatever numbers exist would subtract, calibrate '
             'or normalize twice',
 'files': ('task.py',),
 'says': 'Point: populate_compiled_assay wraps the existing corrected-activity calculator, (q - g) * v / (k '
         '* E * u), and decides, operand by operand, what that formula may be given. It keeps the plain '
         'operands and every partial quantity that is sound, and it empties only what is not, with a reason '
         'in the cell. It judges nothing and assigns no credit or reliability grade.\n'
         'Which operands count. An operand is eligible only if it was selected and available, its stated '
         "relationship is one of the role's own meanings (not a different assay or endpoint, unknown or "
         'conflicting), an active-site or total-molecule amount matches the relationship stated for it, and '
         'k, E, u and v are positive. An ineligible operand still shows its own value in its own cell, with '
         'the reason as a qualification, because it is useful evidence; it is simply not combined. q is '
         'further required to be a rate already net of background: the background stage must be declared '
         "'already_applied', since this operation never reads or subtracts a blank from a gross signal.\n"
         'What a stage does. Each of the contaminant, recovery and nuisance-condition stages declared '
         "'already_applied' replaces its operands by the value that means no correction (g = 0; k = 1; u = v "
         '= 1), recorded as an algebraic identity of an already applied correction, not as a measurement: '
         "the condition response then has the origin 'definition_identity', the dependencies of every "
         "derived cell that rests on such a role carry no keys, the status 'definition_identity' and the "
         'name of the stage, and the attributed rate and the condition response say so in their formulas. A '
         "stage declared 'unknown' or 'conflicting' empties the operands it governs (for instance "
         "contaminant_stage_unknown). A stage 'not_applied' leaves the measured operands in use. The "
         'molecule-amount stage is the reverse: E is usable only when the amount is not yet applied.\n'
         'A native normalized rate. When q is already per minute (an activity per amount), it is not turned '
         'into a concentration rate and divided again: the cells that would divide it are empty '
         '(already_amount_normalized_native_rate). If the amount stage is also declared applied and q is '
         'eligible, the printed value itself is the measured endpoint per amount, and when recovery, '
         'contaminant and nuisance stages are all already applied it is the corrected activity, labelled as '
         "the source's own already corrected value; the calibrated per-amount cell of a normalized rate "
         'whose recovery is not already applied is empty '
         '(additional_correction_of_normalized_rate_unimplemented), and the uncertainty cells of a '
         'normalized rate are empty (normalized_native_uncertainty_not_selected).\n'
         'The cells, then: the six operands; the attributed rate q - g; the condition response u / v; the '
         'measured endpoint per selected amount q / E; the same calibrated by k; the corrected activity; and '
         "the calculator's variance, standard uncertainty, precision, source profile and presence index. "
         "Each carries its formula, its section, a meaning, qualifications (the per-amount cells say 'not "
         "contaminant isolated' and 'not nuisance corrected' unless the source applied those corrections), "
         'what it is conditional on, and the dependencies of the roles it rests on. A growth, abundance, '
         'ligand-binding or other measured endpoint empties the corrected activity and the cells of its '
         'uncertainty, profile and index that the calculator makes (endpoint_requires_different_model), and '
         'the profile and index cells also need the molecule named and the endpoint known.\n'
         'Circumstance: use this when sources report their numbers at different stages of correction and '
         'each quantity that can be soundly formed should survive without the ones that cannot. The '
         'calculator it wraps, populate_corrected_activity, is the right design when all six operands are '
         'supplied as raw measurements, and it is what this function calls once the identities are '
         'substituted.\n'
         "Fixed numbers: 0, 1, 1, 1 are the values that mean 'no correction'; they are definitions, not "
         'tuned. No other number is fixed here.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py',
              'the relationships and the five stage declarations this function reads come from '
              'read_compiled_assay_inputs'),
             ('literature/evolutionary_history_evidence_literature_activity_calculations.py',
              'populate_corrected_activity: the calculator that receives the effective operands'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_storage.py',
              'compiled_assay_cells_schema: the closed list of reasons and qualifications a cell may hold')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'the formula this function wraps, and the design when every operand is a raw measurement'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern: cells with a formula, an origin and a reason, and no judging'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_compiled_assay/the_uncertainty_of_a_partial_result_comes_from_a_joint_block_that_covers_its_own_operands.py',
               'the uncertainty of the partial quantities formed here'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'how the six operands reach this calculation as cells other families saved, named by sheet '
               'and component and never by value'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_calculations/populate_common_assessment/a_comparison_of_two_arms_carries_a_named_alternative_beside_it_and_a_number_resting_on_an_assumption_never_sits_in_value.py',
               'the other view of the same store: a test arm against a reference arm with a named '
               'alternative, where a number resting on an assumption never sits in value'))}
