LESSON = {'topic': 'A stated meaning is a value from a closed list with the passages that support it, and it becomes '
          'an identity only through one canonical passage that the Episode states is the same',
 'use_when': 'designing how an Episode states what each measured reading is (its endpoint, normalization, '
             'subject, condition, physical measurement) so that code compares readings by identity, and two '
             'readings are never taken for one because their numbers or their paper agree',
 'files': ('task.py',),
 'says': 'The form of a controlled-response reading is built from a few closed pieces: obj makes an object '
         'whose properties are all required and which takes no other, ref points at a named part, array, '
         'nullable and enum build the rest. interpretation(values) is the piece for one stated relation: a '
         "value from a list the caller gives (the lists of this form each hold 'unknown' or 'none' as a "
         'choice) and the passages that support it. The number of different passages a value needs is fixed '
         "by the value: 'unknown', 'unreported', 'unspecified' and 'none' need none, any other value needs "
         "one, and 'conflicting' needs two that differ; fewer is refused.\n"
         'A meaning of an arm (endpoint, normalization, subject construct, condition, physical observation) '
         'is larger: a status (known, unknown, conflicting), a label, its supporting passages, one canonical '
         'passage and a correspondence of that passage, which is again an interpretation (same, unknown, '
         'conflicting). Code makes the meaning known, with an identity, only when the status is known, every '
         'passage was found in the source bytes at its exact place, the canonical passage was too, and the '
         "correspondence is 'same'. The identity is a hash of the category and the place of the canonical "
         'passage. Two arms therefore have the same endpoint exactly when their canonical passages are the '
         'same place in the source, and the Episode makes that so by pointing both at the one passage that '
         'states it. A passage that cannot be checked (its source could not be had) does not refuse the '
         "call: the effective value becomes 'unknown' and the diagnostic says why, so the cells that need "
         'that meaning are empty with a named reason and the rest stand.\n'
         'Why: the instruction for this family says that an equal number, a shared paper or a common '
         'enclosing figure does not establish identity, and that a reading the source designates must be '
         "supported by the source's actual statements, because an initial nomination is not authority. So "
         "identity is where the meaning was stated, never what it equals, and 'unknown' is a value the "
         'Episode may always choose.\n'
         'Fixed numbers: the counts of passages (none, one, two) are what unknown, known and conflicting '
         'mean; no decision of an Episode turns on them.',
 'with': ('obj', 'ref', 'array', 'nullable', 'enum'),
 'shows': 'from '
          'function_library.literature.evolutionary_history_evidence_literature_controlled_response_inputs '
          'import interpretation, obj\n'
          "form = interpretation(('same', 'unknown', 'conflicting'))\n"
          "print(form['required'], form['additionalProperties'], form['properties']['value'])\n"
          "print(obj({'a': {'type': 'string'}})['required'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_controlled_response_source_inputs.py',
              'the arguments schema of the whole selection is built from these pieces; the reading, joint '
              'and local forms are added there'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_owner_calculations.py',
              'the calculator receives only the identities and states these meanings resolve to, and '
              'compares them')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_controlled_response_owner_calculations/populate_controlled_response_owner/a_controlled_response_is_summed_over_the_physical_measurements_its_arms_are_and_one_pair_of_arms_is_the_same_sum_cut_to_two.py',
               'how the identities made here group the four arms into terms, so that a control shown for '
               'both conditions is one term that cancels'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_population/populate_controlled_response/every_reading_and_every_nominated_way_of_reading_the_experiment_is_worked_out_apart_and_a_cell_is_unaffected_only_when_all_agree.py',
               "how 'one science' among several readings of an arm is judged from these identities before "
               'any reading may stand for it'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_source_inputs/validate_controlled_response_selection/a_form_whose_lists_name_one_another_is_checked_for_names_that_resolve_before_anything_is_read.py',
               'the check, run before any source is read, that each stated value carries the number of '
               'passages it needs'))}
