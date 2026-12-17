LESSON = {'topic': 'The form a model fills to have an optical rate read: places and fixed-list meanings for four '
          'operands, six interpretations of the experiment, and no field for a measured number',
 'use_when': 'designing the closed form through which a model points at the numbers and meanings of a '
             'spectrophotometric rate in a paper (what was measured, whether a blank is a background, '
             'whether two windows match), so that the model supplies places and meanings and code supplies '
             'every number',
 'files': ('task.py',),
 'says': 'Point: optical_arguments_schema() is the closed form of one call of the optical reader, built as '
         "the other families' forms are (see the lesson on the form of a reader's request). What is "
         'particular to this one is what it asks to be said.\n'
         'Operands. A signal for the sample and one for the blank, and an epsilon, a path length and a '
         'wavelength, each either null or a quantity: the number as a quotation with the character positions '
         'of the numeral, the unit as a quotation of its own, four optional passages that say which '
         'measurement it is, what condition it was in, what was measured and over what interval, and a '
         'qualification chosen from reported_point, source_qualified_approximate, unknown or conflicting '
         'with its supporting quotes. No field takes a number.\n'
         'Six interpretations, each a value from a fixed list that always includes unknown, with the quotes '
         'that support it: the signal kind (absorbance slope, absorbance difference, static absorbance), '
         'whether an extinction relation applies, the role of the blank (a matched no-reaction background, a '
         'condition reference, an omitted component), whether the sample and the blank have the same '
         'endpoint, whether their windows match, and what the rate window is (a source-supported rate '
         'interval, an interval mean only, static only). The signal kind is read by the reader (a slope '
         'operand is emptied when the kind is not an absorbance slope); the other five are the meanings the '
         'calculator needs before it will subtract a blank. Each answer rests on a passage of the source and '
         'is kept with it. The value unknown needs no passage, any other value needs one distinct passage, '
         'and conflicting needs two distinct ones.\n'
         'Beside these: the source reference, the kind of source (primary source, retained extraction, '
         'synthetic fixture), the five literals of the experiment (molecule, construct, preparation, '
         'condition, measured entity) each a quotation or null, and an optional reference to a covariance '
         'document.\n'
         "The form's part ends at saying where and what: every number is selected from the source's bytes "
         'and never supplied as arithmetic.\n'
         'Fixed numbers: the numbers of distinct passages an interpretation needs (0, 1 or 2) are a '
         'requirement of the form, checked on what the model filled; the model still chooses the value and '
         'the passages.',
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the pattern of the form, of which this lesson adds only what an optical rate asks to be '
               'said'),
              ('literature/lessons/evolutionary_history_evidence_literature_optical_inputs/read_optical_rate_operands/a_unit_is_read_from_the_source_beside_its_number_and_a_unit_the_table_does_not_know_empties_the_operand.py',
               "the reader that takes this form: how each operand's number and unit are read and when an "
               'operand is emptied with its reason'),
              ('literature/lessons/evolutionary_history_evidence_literature_activity_calculations/populate_corrected_activity/a_rate_is_corrected_by_one_formula_and_each_correction_applies_only_when_the_stated_meanings_make_it_apply.py',
               'how the calculator of the optical rate tests the stated meanings in a fixed order, names the '
               'first unmet one, and subtracts the blank only when it is a matched no-reaction background'))}
