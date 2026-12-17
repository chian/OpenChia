LESSON = {'topic': 'The form a model fills to have an optical rate read: places for four operands, six meanings from '
          'fixed lists each with its supporting passages, and no field where a number could be typed',
 'use_when': 'designing the closed form through which a model points at the numbers and meanings of a '
             'spectrophotometric rate in a paper, so that the model supplies places and meanings and code '
             'supplies every number',
 'files': ('task.py',),
 'says': 'Point: optical_arguments_schema() is the closed form of one call of the optical reader. Every '
         "number is selected from the source's bytes, never supplied as arithmetic: a quantity holds the "
         'numeral as a quotation with the character positions of the numeral inside it, the unit as a '
         'quotation of its own, four optional passages saying which measurement it is, its condition, what '
         'was measured and its interval, and a qualification (reported point, source-qualified approximate, '
         'unknown, conflicting) with its supporting quotes. The form has a sample and a blank signal and an '
         'epsilon, a path length and a wavelength, each null or a quantity. Beside them it has six '
         'interpretations, each a value from a fixed list that includes unknown with the quotes that support '
         'it (the signal kind, whether an extinction relation applies, the role of the blank, whether the '
         'endpoints are the same, whether the windows match, what the rate window is), the five literals of '
         'the experiment each a quotation or null, the source and its kind, and an optional reference to a '
         'covariance document.\n'
         "Why: the form ends the model's part at saying where and what. Whether the numbers can be combined "
         'then rests on the six stated meanings, each tied to a passage: the reader empties a slope when the '
         'signal kind is not an absorbance slope, and the calculator fills the rate only when the other five '
         "say a matched background was measured over one endpoint and window, not on the model's wish. The "
         'value unknown needs no passage and conflicting needs two distinct ones, so a meaning is never '
         'asserted without its evidence.\n'
         'This is the experimental-activity copy; the evolutionary-history copy has the same form, and its '
         'lesson says how each meaning decides whether a rate is made.\n'
         'Fixed numbers: none.',
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_optical_inputs/read_optical_rate_operands/the_four_operands_are_read_with_their_units_and_reuse_and_covariance_are_taken_only_from_what_the_source_names.py',
               'what the reader does with this form: units read beside each number, one printed number used '
               'twice kept as one observation, and the covariance document'),
              ('literature/lessons/evolutionary_history_evidence_literature_optical_inputs/optical_arguments_schema/the_request_form_of_an_optical_rate_says_where_each_operand_and_each_meaning_is_and_has_no_field_for_a_number.py',
               'what each part of the form asks the model to say, and how each of the six meanings decides '
               'whether a slope is kept and a rate is made'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               "the shape every family's request form shares, and why none of them has a field where a "
               'number could be typed')]}
