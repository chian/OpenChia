LESSON = {'topic': "The model's selection says what each of two fractions is and how they relate through closed lists "
          'with a passage for every answer, and the saved extraction is checked by deriving it again from '
          'what it kept',
 'use_when': 'asking a model to describe two measurements that a later calculation will compare (what each '
             'is of, on what basis, whether they share a preparation, an endpoint and a denominator), and '
             "keeping the result so that it can be trusted again without reading the source or the model's "
             'say-so',
 'files': ('task.py',),
 'with': ('product_partition_arguments_schema', 'strip_witnesses'),
 'says': 'Point: product_partition_arguments_schema is the closed form the model fills, and '
         'validate_product_partition_extraction is the check, made on the saved result and without any '
         "source read, that what was kept is what that selection gives. The form's pattern (places, quotes "
         'and meanings from fixed lists, no field where a measured number could be typed) is in the lesson '
         'on the request form of a reader; this lesson is what is particular to two fractions.\n'
         'What the model states. The source and its kind (primary_source, retained_extraction or '
         "synthetic_fixture; the last makes the origin of each share's cell 'synthetic'); the experiment's "
         'passage or null; for each of the two fractions a and b, null when it was not found, or twelve '
         'scientific meanings each a passage or null (subject, organism, construct, preparation, compound, '
         'endpoint, condition, stage, time, denominator, measurement basis and measurement identity), the '
         "number's span and the unit's span, and three stated answers: the basis (amount_fraction, "
         'signal_fraction, unknown, conflicting), the stage (equilibrium, timepoint, endpoint, unknown, '
         'conflicting) and the qualification of the number (reported_point, source_qualified_approximate, '
         'unknown, conflicting). Then, for the pair, three relationships (same_preparation, same_endpoint, '
         'shared_denominator), each supported, unknown or conflicting, and a list of evidence passages each '
         'given a role (composition, identity_confirmation, competing_contribution, preparation_change, '
         'repetition_basis, uncertainty).\n'
         "Every stated answer carries its passages: 'unknown' needs none, any other value needs one, and "
         "'conflicting' needs two different passages (interpretation_witness_required). So 'unknown' is "
         'always open to the model, and a firm answer has a quotation behind it.\n'
         'What each answer is for. The basis, the qualification, the relationships and the measurement '
         'identity decide whether the calculator may compare the fractions (see the lesson on the '
         'calculator). The measurement identity names the physical species-contribution a number belongs to, '
         'so that one species read twice is known to be one observation; it is not a count of replicates and '
         'not a count of spectra. The stage and the other meanings are not used by the arithmetic: they are '
         'kept and returned beside the cells for the grader and the parent. The evidence passages (a '
         'contaminant, a change of preparation, how the paper repeated and bounded the measurement) are '
         'recorded the same way, so that a later step can weigh them; no number is computed from them.\n'
         'The check. validate_product_partition_extraction takes a saved extraction and: requires its fields '
         "and version; requires each saved witness to be well formed (its span as long as its quote's bytes) "
         'and each saved number to agree with the span it was read from; strips the saved artifact '
         'references from the selection and requires what is left to fit the closed form and, when the '
         "request's own arguments are given, to equal them (partition_saved_selection_mismatch); requires "
         'the roster of sources to be exactly the sources the passages name '
         "(partition_source_roster_mismatch); requires each saved unit to be its quote with the table's "
         'multiplier (partition_saved_unit_mismatch); and then derives both quantities again from the saved '
         'selection and requires them to be identical to the saved ones '
         '(partition_saved_quantity_mismatch).\n'
         'Why it is built so: the calculator runs this check first, so it cannot be handed a quantity that '
         'its selection does not give: a number edited after the fact, a unit multiplier changed, a basis '
         "different from the stated one. The store's read runs it again with the arguments of the request. "
         "It reads no source and classifies nothing: what a passage means is the model's stated answer, with "
         'its quotation, and stays so.\n'
         "Fixed numbers: none takes a decision of an Episode. The two roles a and b are the family's "
         'definition; the count of passages for an answer (none, one, two) is what each answer means.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_product_partition_calculations.py',
              'populate_product_partition_components calls the check first, with no arguments, so only the '
              'saved selection and its derived quantities are compared'),
             ('literature/evolutionary_history_evidence_literature_product_partition_storage.py',
              "read calls it again with the request's arguments, after checking the artifacts and the "
              'custody of each quote'),
             ('literature/literature_product_partition_prompt.py',
              'the instruction that tells the model what to keep: unknown or conflicting relationships kept '
              "without discarding a reported quantity, a species-specific measurement identity, the paper's "
              'uncertainty and repetition meaning'),
             ('literature/experimental_activity_evidence_literature_product_partition_inputs.py',
              'the same form and check, kept for the other kind of evidence; the code is the same')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the pattern of the form a reader takes'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'what the calculator does with the bases, qualifications, relationships and identities stated '
               'here before it adds or compares two shares'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "how the store's read of a partition sheet goes further and runs the calculator again on the "
               'saved extraction, and the other depths a family may choose'))}
