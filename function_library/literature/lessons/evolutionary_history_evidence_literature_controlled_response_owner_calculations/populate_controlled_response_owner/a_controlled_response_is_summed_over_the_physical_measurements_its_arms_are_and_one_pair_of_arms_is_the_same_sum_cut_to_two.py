LESSON = {'topic': 'A protein-present against protein-free response under two conditions is summed over the physical '
          'measurements its four arms are, so a control shown for both conditions is one term that cancels '
          'and the variance is a quadratic form over the measurements that remain; one pair of arms of one '
          'condition is the same sum cut down to two arms, and stands when the whole contrast cannot',
 'use_when': 'working out an effect from published readings where each of two conditions has a treated arm '
             'and a control arm, a source may reuse one control or one measurement for several arms, the '
             'uncertainty of the effect depends on how the readings covary, and a difference of two arms '
             'should still be kept when the whole comparison cannot be made',
 'files': ('task.py',),
 'with': ('controlled_response_owner_arguments_schema', 'validate_controlled_response_owner_inputs'),
 'says': 'The point. populate_controlled_response_owner works out the controlled effect (protein minus '
         'control under condition 1) minus (protein minus control under condition 0), with the coefficients '
         '1, -1, -1, 1 over the arms protein_condition1, empty_condition1, protein_condition0, '
         'empty_condition0. It does not add four numbers. It first groups the arms by the physical '
         'measurement each one is (physical_observation_id, an identity made from the passage the Episode '
         'pointed at, never from a value): arms that name one measurement are one term and their '
         'coefficients are added. A term whose coefficients add to zero is canceled: it leaves the effect, '
         'it leaves the variance, its row of the covariance is not required, and its printed readings need '
         'not be reconciled, because whatever number it has is subtracted from itself. An arm with no known '
         'measurement is never merged; it stays a term of its own. The variance is the sum over active terms '
         "i, j of c_i c_j times the covariance of their two measurements, c being the term's summed "
         'coefficient. The calculator never picks one of two readings and never assumes independence.\n'
         'The circumstance. A source often shows one empty-vector or protein-free control once and uses it '
         'under both conditions (control_reference_reuse same_reference_with_stated_invariance). Four '
         'independent arms would count that control twice in the variance and force a choice between two '
         'printed readings of a measurement that cancels; grouped by measurement, the effect is the '
         'difference of the two protein arms and the variance has two terms. Where every arm is its own '
         'measurement (distinct_observations) nothing cancels and the same code is the plain difference of '
         'differences over four measurements. A designer does not choose between the two: the relationships '
         'and the identities say it, and when they contradict each other (reuse said but the control arms '
         'name two measurements, or distinct said but they name one) the effect is empty with '
         'conflicting_control_reuse. Only the two protein arms, or the two control arms, can share a '
         'measurement: arms that share one but differ in endpoint, normalization, subject, condition or '
         'protein arrangement are conflicting_owner_context or conflicting_protein_arrangement, never a '
         'shared term. The canceled control keeps its scientific meaning: it is still checked as a meaning '
         'of the contrast, it is only not a number of it.\n'
         'Readings of one term. For a canceled measurement the effect is worked out and what was set aside '
         'goes on its conditional_on list (owner_cancellation always; canceled_representation_difference, '
         'canceled_reading_domain_conflict, canceled_source_reading_conflict, canceled_unit_unknown, '
         'canceled_reading_unavailable, canceled_graph_reading as they apply). For an active measurement two '
         'different usable readings empty the effect: conflicting_source_literal when no value satisfies '
         'both, unresolved_active_reading_model when both could hold. contrast_dependencies records the '
         'groups, the active and canceled roles, the reasons and the covariance measurements required and '
         'provided, which is what the population reads to say what each cell rests on.\n'
         'Twelve cells, each emptied only by what it needs. The four raw responses (each needs only its '
         'arm), the two per-condition differences (two readable arms of one endpoint and normalization, '
         'protein present against a protein-free or empty-vector control, both with a known condition and '
         "matching that condition's target; a control said to be a shared reference must still have a known "
         "condition but need not be that condition's target), the effect (all that for both conditions, save "
         'that the arms of a canceled measurement need be present but not readable, and distinct condition '
         'levels, the same subject, a named intended factor, one unit dimension and a consistent statement '
         'of reuse), its variance, standard uncertainty and precision, and the signed score and bounded '
         'index. The reasons of meaning are worked out from the stated meanings and relationships, not the '
         'printed values, so a disagreement about what was measured is reported by its own reason even where '
         'no number is printed. Unmatched non-intended conditions, an unknown reuse, a shared-reference '
         'assumption, approximate or digitized readings and synthetic data never empty the effect; they are '
         'named in conditional_on. The effect is conditional on the control applying; it does not say the '
         'protein alone caused it. In the two per-condition cells, two arms claimed to be one observation '
         '(the same physical or the same source observation) must agree in everything printed about it, '
         'compared exactly after scaling (2 umol/min equals 2000 nmol/min, 2.0 does not equal 2.1), or the '
         'cell is conflicting; one source observation claimed as two measurements is '
         'conflicting_source_literal.\n'
         'Limits and bars stay intervals. Each arm is a range: a point; a point read off a bar, whose '
         "digitization interval is its ends; a printed limit with one open end (closed for 'at most' and 'at "
         "least'). A negative coefficient swaps the ends; the sum has a point only if every term has one. A "
         'cell says status available, bounded or partial (a raw reading that has a point or a limit and '
         'lacks only its unit is partial, with no number in the cell), its relation (eq, interval, ge, gt, '
         'le, lt), bound_kind (reported_limit, conditional_digitization, mixed, none) and bound_state per '
         'side (available, unbounded, numeric_range_failure, unknown, not_applicable); both sides open is '
         'uninformative_bounds. A one-sided effect has no point, so its variance and score are withheld with '
         'unresolved_censoring_model. All of it is exact: floats become fractions of their shortest decimal, '
         "each reading is scaled exactly into its dimension's base unit (umol/min, uM/min, per_min, "
         'umol/min/mg), and a float appears only at the end; a result that cannot be one is '
         'numeric_range_failure.\n'
         'Variance and the cells that need a model. No covariance (variance_status unknown) empties the '
         'variance with unknown_covariance; one that lacks an active measurement, or an active arm with no '
         'identity, gives incomplete_active_covariance; a covariance that also names a canceled control is '
         'accepted and that row unused. An estimated covariance fills variance, standard uncertainty and '
         'precision, marked estimated_covariance, but not the score. Precision needs a variance above zero. '
         'The score and index (the likelihood construction is taught in the lesson this one leads to) need '
         'model_kind known_joint_normal_source_means, a known covariance, no active limit and no active '
         'graph-derived, approximate or digitized arm (unresolved_reading_model); otherwise they are empty '
         'with the reason and the descriptive cells stand.\n'
         'What the calculator accepts. Its input type (controlled_response_owner_arguments_schema, a '
         'detached copy, the parsed-input type and not a form a model fills) is closed: every field '
         'required, none added, a meaning known exactly when it carries an identity, a fact not stated '
         'written as unknown and turned into a reason on the cells that need it. '
         'validate_controlled_response_owner_inputs (run first by the calculator, and on a trial input by '
         "the reader that projects a source's covariance) raises at the first breach: a point has a value, a "
         'limit a threshold and a less-or-greater relation, a missing arm nothing; a digitization interval '
         'belongs only to a graph-derived or synthetic point and contains it; a covariance is supplied '
         'exactly when the status is known or estimated, names only measurements of these arms (row i the '
         'measurement of arm i in the four-row form), in units of their dimension, square, finite, exactly '
         'symmetric, and with every principal minor of the printed decimals at least zero in exact '
         'fractions, with no tolerance; a measurement listed twice in the four-row form must have one '
         'context, one dimension and equal rows once scaled, and is then kept once.\n'
         'Where the covariance comes from. Only the source can say how two measurements covary, so the '
         'reader takes a covariance document the Episode nominated and validates the whole matrix in exact '
         'arithmetic before any part is used (valid entries never repair an invalid whole; a document that '
         'is not UTF-8, not of the supported form or malformed is kept as unsupported or invalid with its '
         "reason, and nothing is taken from it), the Episode ties each variable to an arm's measurement by a "
         "label passage (which must be the document's own label of that variable), an owner passage (which "
         'must be one of the passages the arm already uses to say what its physical measurement is) and a '
         "correspondence of same that code checks in the bytes, and the projection onto the arms' "
         'measurements is refused on two measurements on one variable, a variable of another dimension or '
         'shared rows that differ, is converted to floats, must stay positive semidefinite and pass '
         'validate_controlled_response_owner_inputs (a refusal is covariance_owner_dimension_conflict), and '
         'a conversion that changes a value keeps the normal model off (source_model_projection_rounding). '
         'The variance status and model the Episode requests take effect only when the document says the '
         'same, and a synthetic document is not used with reported readings. A spread printed beside a '
         'reading is kept beside it and never becomes a variance.\n'
         'The variation: one pair stands on its own. populate_controlled_response_local is this calculation '
         'cut down to a protein reading and a control reading of one condition, with the coefficients 1, -1. '
         'It takes readings by role and reading key (several readings of one role, and a reading with no arm '
         'whose cell is empty with missing_arm) and the pairs the Episode nominated, builds no four-arm '
         'contrast, and gives a raw cell for every reading and, per pair, the difference, the variance a^2 '
         'Var(x) + b^2 Var(y) - 2ab Cov(x, y) (a and b the exact unit scales of the two variables) and its '
         'standard uncertainty; there is no precision, score or index, since no model is applied to a pair. '
         'The adjustments: the pair also needs joint admissibility compatible and a scope that is not '
         "unknown or conflicting; its variance is taken from the source's covariance document itself, not "
         "from a projection, so validate_controlled_response_local_inputs re-reads the document's text and "
         "recomputes every fact kept about it (the hash, the whole matrix's validity, the number tokens, "
         "each variable's label, unit and scale, each label's byte span) and raises "
         'local_covariance_document_mismatch on any difference, while a document that could not be had, is '
         'of an unsupported form, or is malformed or not positive semidefinite does not raise and empties '
         'the variance (source_covariance_unassessed, source_full_covariance_invalid); each reading must be '
         "bound to one variable whose owner is its measurement, with the document's own label and a "
         'correspondence of same; one variable for two readings, or one measurement whose two rows differ '
         'once scaled, is local_covariance_binding_conflicting. The difference stands when its variance '
         'cannot. It shares _validate_arm and _context_reasons with the four-arm calculator, so an arm and a '
         'shared measurement mean the same in both, and its accepted form and result form are built once, in '
         'the source_inputs file that turns the nominations into its inputs, and handed out as copies, so '
         'what the producer makes is what the calculator accepts. A designer wants this adjustment where the '
         'source supports the difference of two arms but not the compatibility of the whole experiment, or '
         "the whole contrast cannot be made: the family's instruction is to keep a supported partial "
         'difference when its variance is unknown, and that local support does not establish '
         'whole-experiment compatibility.\n'
         'Two kinds of evidence, one calculation. The evolutionary-history and experimental-activity copies '
         'of the calculations, owner and local files are the same code statement for statement; each binds '
         "its own kind's contracts module (the same nine rate units in four dimensions, its own error "
         'class). Nothing to choose between them.\n'
         'Fixed numbers: the coefficients (1, -1, -1, 1) and (1, -1) are the definition of the contrast and '
         'the pair; four arms and one to four covariance measurements are its size; square roots are carried '
         "to 80 digits; the index is set to exactly 1 or -1 where the score's absolute value passes 100 "
         '(tanh is already 1.0 in floating point there); the factors of 1/2 and the tanh define the two '
         'model cells; the exact tests take no tolerance. These keep the arithmetic exact and representable; '
         'no decision of an Episode turns on them.',
 'shows': 'from '
          'function_library.literature.evolutionary_history_evidence_literature_controlled_response_owner_calculations '
          'import populate_controlled_response_owner\n'
          "known = dict.fromkeys(('endpoint', 'normalization', 'subject_construct', 'condition', "
          "'physical_observation'), 'known')\n"
          'def arm(owner, value, protein, condition):\n'
          "    return {'value': value, 'threshold': None, 'relation': 'eq', 'approximate': False, 'unit': "
          "'umol/min', 'status': 'point', 'endpoint_id': 'rate', 'normalization_id': 'per_mg', "
          "'subject_construct_id': 'enzyme', 'condition_id': condition, 'physical_observation_id': owner, "
          "'source_observation_id': owner + '_text', 'origin': 'reported', 'digitization_interval': None, "
          "'protein_arrangement': protein, 'meaning_statuses': dict(known)}\n"
          "target = lambda name: {'status': 'known', 'canonical_id': name}\n"
          "inputs = {'version': 'controlled_response_owner_inputs',\n"
          "  'arms': {'protein_condition1': arm('P1', 5.0, 'protein_present', 'c1'), 'empty_condition1': "
          "arm('E', 1.0, 'empty_vector_control', 'ref'), 'protein_condition0': arm('P0', 3.0, "
          "'protein_present', 'c0'), 'empty_condition0': arm('E', 1.0, 'empty_vector_control', 'ref')},\n"
          "  'relationships': {'condition1_target': target('c1'), 'condition0_target': target('c0'), "
          "'condition_levels_relation': 'different', 'subject_construct_across_conditions': 'same', "
          "'condition1_control_application': 'shared_reference_assumption', "
          "'condition0_control_application': 'shared_reference_assumption', 'control_reference_reuse': "
          "'same_reference_with_stated_invariance', 'nonintended_conditions': 'matched', 'intended_factor': "
          "'pH'},\n"
          "  'covariance': {'physical_observation_ids': ['P1', 'E', 'P0'], 'units': ['umol/min'] * 3, "
          "'matrix': [[0.5, 0.0, 0.0], [0.0, 0.5, 0.0], [0.0, 0.0, 0.5]]},\n"
          "  'variance_status': 'known', 'model_kind': 'known_joint_normal_source_means'}\n"
          "cells = populate_controlled_response_owner(inputs)['cells']\n"
          "print([cells[name]['value'] for name in ('controlled_response_difference', 'contrast_variance', "
          "'source_profile_log_ratio')])\n"
          "inputs['arms']['empty_condition0']['value'] = 2.0\n"
          "cell = populate_controlled_response_owner(inputs)['cells']['controlled_response_difference']\n"
          "print(cell['value'], cell['conditional_on'])\n"
          "inputs['arms']['protein_condition0'].update(value=None, threshold=3.0, relation='lt', "
          "status='bound')\n"
          "cells = populate_controlled_response_owner(inputs)['cells']\n"
          "effect = cells['controlled_response_difference']\n"
          "print(effect['status'], effect['relation'], effect['lower'], effect['bound_kind'], "
          "cells['contrast_variance']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_controlled_response_owner_calculations.py',
              '_groups (one term per measurement, summed coefficients), _reading_dependencies (canceled '
              'against active readings), _scientific_reasons (reasons from meanings, not values), the '
              'variance as a quadratic form over the active groups, the model cells, and '
              '_validate_covariance with its exact principal minors'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_calculations.py',
              'the shared arithmetic: COMPONENTS (the twelve cells), _range and _linear (each arm a range, '
              'regrouped by measurement, ends swapped by a negative coefficient), _cell (status, relation, '
              'bound_kind, bound_state), _common_alias_reasons (two arms claimed as one observation must '
              'agree exactly), _sqrt and _bounded_index'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_local_calculations.py',
              'the variation for one pair: _pair_science adds joint admissibility and scope, _variance takes '
              "the pair's two variables from the source document with a^2 Var + b^2 Var - 2ab Cov, _document "
              'recomputes every retained fact of a document from its text; the forms come from the '
              'source_inputs file'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              "_project_owner_covariance: the whole source matrix checked and projected onto the arms' "
              'measurements, then accepted as a trial input by validate_controlled_response_owner_inputs; '
              '_effective_model: the requested variance status and model take effect only when the document '
              'says the same; _calculation_inputs builds the input type'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_source_inputs.py',
              '_owner_projection has every final, partial and alternative input accepted by the validator '
              "before use; _schemas builds the local calculator's input and result forms and embeds the "
              'input type in the sheet and extraction forms'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_population.py',
              'calls this calculator for the final input, the partial input and each alternative, and the '
              'local calculator once; reads active_roles and required_covariance_owner_ids from '
              'contrast_dependencies'),
             ('literature/experimental_activity_evidence_literature_controlled_response_owner_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/experimental_activity_evidence_literature_controlled_response_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/experimental_activity_evidence_literature_controlled_response_local_calculations.py',
              'the same code for the other kind of evidence (only line breaks differ)'),
             ('literature/experimental_activity_evidence_literature_controlled_response_inputs.py',
              'the same code for the other kind of evidence; only one import, which the file does not use, '
              'differs'),
             ('literature/literature_controlled_response_prompt.py',
              'the instruction: keep a supported partial difference when its variance is unknown, local '
              'support does not establish whole-experiment compatibility, do not assume independent '
              'multiplication, keep the meaning of a shared control whose number cancels')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern every calculator of a family follows: cells that say why they are empty, and no '
               'threshold, grade or credit'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/populate_binding_model/a_likelihood_ratio_only_under_a_declared_model_and_a_supplied_covariance.py',
               'how the signed score and its bounded index are built for two estimates under a declared '
               'model, of which the four-arm score is a variation'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'why a covariance names the physical measurements it is about, which is what lets a shared '
               'control be found and cancelled'),
              ('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               'where the digitization interval of a bar reading is made, which enters the sum as a range'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_inputs/finish_controlled_response_arm/a_reported_spread_is_read_with_its_meaning_and_kept_beside_the_arm_never_turned_into_a_variance.py',
               'how the spread printed beside a reading is read in parts and kept beside the arm, never as '
               'its variance'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_inputs/interpretation/a_meaning_becomes_an_identity_only_through_one_canonical_passage_that_is_stated_to_be_the_same.py',
               'how the measurement identities the arms are grouped by are made from one canonical passage'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_population/populate_controlled_response/every_reading_and_every_nominated_way_of_reading_the_experiment_is_worked_out_apart_and_a_cell_is_unaffected_only_when_all_agree.py',
               'the whole path this calculator is one step of: the readings, the ways of reading the '
               'experiment and the pairs it is run on, and how their cells are compared'))}
