LESSON = {'topic': 'The calculator takes only an extraction that still matches what was selected: every number is the '
          'one at the selected span, exact and float agree, and the covariance still names the two '
          'activities',
 'use_when': 'putting a calculator behind a reader so that the calculator can be run, replayed or tested on '
             'a saved extraction without reading any source, and still can not be handed a number or a '
             'covariance that the selection did not name',
 'files': ('task.py',),
 'says': 'Point: validate_ion_discrimination_extraction(extraction) is the first step of the calculator. It '
         'works on the extraction alone, with no source read, and returns a detached copy of it or refuses.\n'
         "What it checks. The extraction has exactly the fields the reader makes and the reader's version. "
         'Its stored selection is valid against the request form, and agrees with the extraction on route, '
         'source and the value of each relation. On the route of two saved activities: exactly the two '
         'roles; each operand is the saved activity of the selection (same selection, same activity key, '
         'same sheet and component, valid against the closed form of a compiled-assay cell); and if a '
         'covariance is valid, its activity keys and dependency keys are those the operands give and its '
         'matrix is finite, symmetric and positive semidefinite, tested on exact fractions. On the other '
         'routes: the operands are exactly the selected quantities with the selected meanings; and each '
         'number is the token at the selected span of the selected passage, a finite float, with a relation '
         'from the closed list, a flag that is a boolean, and an exact fraction whose value equals the '
         'float.\n'
         'What it is for: the check needs no source and no store, so the calculator can be run on a saved '
         'extraction as well as on one the reader has just made, and in both cases the number it divides is '
         'the one at the selected span and the covariance is the one that names these two activities.\n'
         'What it does not do: no source is read, so it does not check that the quoted passages are in the '
         'source or that a saved activity is still the one in the store; the reader and the store do that. '
         'See the pattern lesson on the input of a calculator for the general rule.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ion_discrimination_calculations.py',
              'populate_ion_discrimination: the first line calls this check'),
             ('literature/experimental_activity_evidence_literature_ion_discrimination_inputs.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_binding_interaction_calculations/validate_binding_interaction_inputs/the_input_of_a_calculator_is_closed_and_says_what_is_unknown.py',
               'the pattern: the input of a calculator is closed, and what is not known is written out'),
              ('literature/lessons/evolutionary_history_evidence_literature_ion_discrimination_calculations/populate_ion_discrimination/a_discrimination_between_two_ions_has_three_routes_and_each_gives_a_number_of_its_own_kind.py',
               'what the calculator makes of an extraction this check accepts'))}
