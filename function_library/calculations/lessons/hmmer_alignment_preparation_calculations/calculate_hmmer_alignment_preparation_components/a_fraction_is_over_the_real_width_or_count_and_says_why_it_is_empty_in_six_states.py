LESSON = {'topic': 'A number of a calculated row is a component: its value, a state of six, its unit and the operands '
          'it was worked from; a fraction is over the real width or count of what was read and is empty, '
          'with a reason, when a part is missing, in conflict or cannot be divided by',
 'use_when': 'building the numbers of a calculated sheet so that a later step can tell a true zero from a '
             'number that could not be worked out, and can see what each number was divided by; where a '
             "ratio's two parts come from different saved records that may disagree",
 'files': ('task.py',),
 'says': "A component is {'value', 'state', 'unit', 'inputs'}. 'inputs' lists the saved fields (record key "
         'and field) the value was worked from, so the number can be traced to bytes the sheet holds. The '
         'state is one of present, missing, incomplete, incompatible, nonfinite, failed. A count that is '
         "read from a record is 'present' only when the whole alignment record is valid (every row the right "
         'width, symbols valid, names unambiguous); a record that is there but is not valid gives '
         "'incomplete' with no value, and no record gives 'missing'. A zero is a value; it is never put in "
         'place of a count that could not be read.\n'
         '\n'
         "A ratio (_ratio) says which two components it divides and keeps them as 'numerator' and "
         "'denominator' among its inputs. Its state is worked out in this order: 'incompatible' when the "
         'association between the two records is conflicting, or when either part is incompatible, nonfinite '
         "or failed; else 'incomplete' if either part is; else 'missing' if either is; else 'present', and "
         "then 'nonfinite' when the denominator is zero. So a fraction of a model length over an input "
         'alignment width is empty, with its reason, if the model and the alignment were found not to belong '
         'to one run.\n'
         '\n'
         "What each fraction is over. The module's own rule: fractions use the actual input alignment width "
         'or sequence count, never the sum of the lengths of requested ranges, and counts have their literal '
         'populations (a column count is of the distinct columns, so overlapping requested ranges are '
         'counted once). The model alignment fraction is match states over input columns; the '
         'effective-input-sequence ratio is effective sequences over input sequences; the masked fraction is '
         'columns actually masked in the output over input columns.\n'
         '\n'
         'This is the same design as the other calculators of the library that keep a state beside every '
         "number; it differs in having six states and in a ratio's state coming from the agreement of the "
         "records it rests on. Where a designer's numbers come from one record and cannot conflict, fewer "
         'states are enough.\n'
         '\n'
         'Fixed numbers: none. The units are fixed names that say what is counted.',
 'shows': 'from function_library.calculations import hmmer_alignment_preparation_calculations as m\n'
          '\n'
          'a = m._component(10, unit="columns", inputs=[{"record_key": "r", "field": "column_count"}])\n'
          'b = m._component(4, unit="states", inputs=[{"record_key": "m", "field": "length"}])\n'
          'ratio = m._ratio(b, a, unit="states_per_column")\n'
          'assert ratio["value"] == 0.4 and ratio["state"] == "present"\n'
          'assert [item["role"] for item in ratio["inputs"]] == ["numerator", "denominator"]\n'
          'assert m._ratio(a, m._component(0, unit="states"), unit="u")["state"] == "nonfinite"\n'
          'assert m._ratio(a, b, unit="u", association=False)["state"] == "incompatible"\n'
          'assert m._ratio(a, m._component(unit="states"), unit="u")["state"] == "missing"\n',
 'runs': 'python',
 'seen_in': (('calculations/hmmer_alignment_preparation_calculations.py',
              '_component, _count and _ratio; every row of both paths is made of them'),
             ('calculations/hmmer_model_calculations.py',
              "the model's own components, given here as they are for the model rows")),
 'leads_to': (('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               'the family this design belongs to: the shared record of a worked-out number and the other '
               'calculators, each varying what it divides over and how it names an empty number'),
              ('calculations/lessons/hmmer_model_calculations/calculate_hmmer_model_components/a_model_s_numbers_are_worked_out_from_saved_cells_a_number_made_of_others_takes_the_worst_state_of_its_parts_and_a_reference_the_data_lacks_is_supplied_never_assumed.py',
               'the worst-state rule for numbers made inside one model record, which this ratio varies for '
               'two saved records whose join may conflict'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/what_a_program_did_is_worked_out_again_from_its_saved_sheet_and_every_agreement_with_what_it_printed_is_a_check_that_may_be_unknown.py',
               'the whole recalculation of a run whose rows are made of these components, with each '
               'agreement with what the program printed as a check of its own'))}
