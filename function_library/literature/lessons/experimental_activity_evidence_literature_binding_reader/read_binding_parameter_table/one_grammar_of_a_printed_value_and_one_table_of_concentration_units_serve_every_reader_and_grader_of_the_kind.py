LESSON = {'topic': 'One grammar of a printed binding value and one table of concentration units are kept in one place '
          'and imported by the readers of figures and interactions and by many graders and converters of the '
          'kind',
 'use_when': 'several pieces of one kind of evidence (readers of a table, of a figure and of an interaction; '
             'a grader for each experimental method; converters) each need to read a printed concentration '
             'with its limit or spread, or bring a quantity in nM, uM or mM to one unit, and a spelling or a '
             'limit sign accepted in one must be accepted in all',
 'files': ('task.py',),
 'says': 'Point: this file holds, besides the table reader, two small things that the rest of the kind '
         'imports by name. The unit table (_SCALES) maps each accepted spelling of a concentration unit to '
         'its factor into nM: nM is 1, uM is 1000, mM is 1000000, and uM is accepted with the micro sign and '
         'with the Greek mu. The grammar of one printed value (_measurement) takes the printed text, a '
         'factor and the name of the field it is read for, and returns (value in nM, relation, spread in '
         'nM), where the relation is eq, gt, ge, lt or le (the signs > >= < <= and the two single signs for '
         'greater-or-equal and less-or-equal), or unreported for the literal n.d. with no value. A limit '
         'printed with a spread is refused, a value must be above zero and a spread not below zero, and a '
         'nonzero decimal that underflows to zero is refused as outside the range of a number a model can '
         'hold.\n'
         'Who takes them. The reader of printed tables here parses every expression with the grammar. The '
         'reader of printed pictures (binding_visual_inputs) and the reader of printed interactions '
         '(binding_interaction_inputs) parse a transcribed expression with the same grammar and the same '
         "table, so a figure's printed value is read exactly as a table's. The graders of the experimental "
         'methods (surface plasmon resonance, bio-layer interferometry, isothermal titration calorimetry, '
         'stopped flow, chromatographic, luminescent and the others) and the converters of the three binding '
         "methods multiply a record's quantity, which names the unit it was printed in, by the factor of "
         'that unit to compare it with other quantities in nM.\n'
         'Because the other pieces import this code and hold no copy of it, a spelling or a limit sign that '
         'one accepts is accepted by all, and a refusal has one source. The pieces of the other kind of '
         'evidence import the same code from their own copy of this file. Where a kind prints values in a '
         'different shape (rates with a unit that sets the dimension), it has its own grammar; the rate '
         "reader's is taught with it.\n"
         'Fixed numbers: none takes a decision. The factors are the equivalences between units of one '
         'quantity.',
 'shows': 'from function_library.literature.experimental_activity_evidence_literature_binding_reader import '
          '_SCALES, _measurement\n'
          '\n'
          'assert (_SCALES["nM"], _SCALES["uM"], _SCALES["mM"]) == (1.0, 1000.0, 1000000.0)\n'
          'assert _measurement("2 \\u00b1 0.5", _SCALES["uM"], "x") == (2000.0, "eq", 500.0)\n'
          'assert _measurement(">=5.5", _SCALES["uM"], "x") == (5500.0, "ge", None)\n'
          'assert _measurement("n.d.", 1.0, "x") == (None, "unreported", None)\n'
          'try:\n'
          '    _measurement("<3 \\u00b1 1", 1.0, "x")\n'
          'except Exception as error:\n'
          '    assert str(error).startswith("censored_parameter_has_spread")\n'
          'else:\n'
          '    raise AssertionError("a limit with a spread was read")\n',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_binding_visual_inputs.py',
              'parses each transcribed cell with _measurement and _SCALES'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_inputs.py',
              'parses each printed measurement with _measurement and brings its unit to nM with _SCALES'),
             ('literature/literature_spr_grader.py',
              'takes _SCALES to bring each quantity of the record to nM before comparing them'),
             ('literature/literature_itc_grader.py',
              'the same use in the grader of a calorimetry experiment'),
             ('literature/literature_bli_converter.py',
              'brings the spread of a record to nM with _SCALES; the converters of the other binding methods '
              'do the same'),
             ('literature/literature_*_grader.py',
              'many of the per-experiment graders (about thirty of them) take their unit factors from here')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_binding_reader/read_binding_parameter_table/a_table_of_fitted_binding_parameters_is_read_whole_and_rows_go_to_two_arms_by_exact_labels.py',
               'The reader of a table in whose file this grammar and unit table are kept, and how it sends '
               'rows to two arms by exact labels.'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_visual_inputs/read_binding_visual_inputs/a_number_printed_in_an_image_is_nominated_by_the_episode_authenticated_by_code_and_read_only_when_exact.py',
               'How the readers of pictures of this kind parse a transcribed value with this same grammar '
               'and unit table.')]}
