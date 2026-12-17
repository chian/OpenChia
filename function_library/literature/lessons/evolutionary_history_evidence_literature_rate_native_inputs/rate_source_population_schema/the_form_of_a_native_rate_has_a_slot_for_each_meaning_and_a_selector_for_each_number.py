LESSON = {'topic': 'What the form of one native rate request holds for each arm: a quote slot for every meaning, '
          'selectors for the rate, its spread and its count, a unit that is a quote or a source definition, '
          'and closed lists for every interpretation',
 'use_when': 'designing the form a model fills to ask for the rate of a reference and a test arm to be read '
             'from a document, so that the model can say where and what, and no field exists in which to '
             'type a rate',
 'files': ('task.py',),
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_native_inputs.py', 'the same form'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'the store validates a request against this form before it reads anything'),
             ('literature/evolutionary_history_evidence_literature_rate_meaning_delivery.py',
              'a closed view that returns the meanings saved with a request, from the same reasons and '
              'units')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the request form of every reader: why it has no field for a number'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/the_rate_reader_reads_a_reference_and_a_test_arm_from_selected_spans_and_keeps_what_it_cannot_read.py',
               'the reader that takes this form and reads each selected number, unit, spread and count from '
               "the source's bytes"),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/validate_native_extraction/a_saved_rate_extraction_is_rederived_from_its_saved_spans_and_matched_to_the_selection_that_made_it.py',
               'how the arguments filled in this form are kept and later compared exactly with what the '
               'saved extraction gives back')),
 'says': 'The form has the input mode (one fixed value), the source reference, the kind of source (primary '
         'source, retained extraction, synthetic fixture), an experiment quote or null, the two arms, the '
         'comparison, and the two model choices. Every property is required; an arm may be null.\n'
         'An arm has a slot for each of the eight meanings and for the measurement identity (each a quote or '
         'null), the rate (null, or a number selector and a unit), and the uncertainty. A number selector is '
         'a witness (source, representation, start, end and the exact quote) and the start and end of the '
         'numeral inside the quote: no field holds a value. The unit is one of three things: a quote of the '
         'unit, a source-defined unit with its definition (the quotes and the amount selector that define '
         'it), or null. The uncertainty has its kind from a closed list, a magnitude selector or null, a '
         'unit, quotes for its kind, a count selector or null, and a sampling basis.\n'
         'Every interpretation is a value from a closed list with a list of quotes: same, different or '
         'unknown for each of the three relationships; unknown or independent for dependence; none or '
         'independent normal groups for the observation model; the sampling basis from its list. The '
         'comparison also has an intended-change quote or null.\n'
         'Why: the model is the one who finds which passage names the endpoint and which printed number is '
         "the measurement; reading the number is code's. So the form can carry a place and a meaning for "
         'every operand, and never an amount.\n'
         'Fixed numbers: none.'}
