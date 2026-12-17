LESSON = {'topic': 'What a check of a folder can read of its yield_estimator.py without running it: which ready rule '
          "it binds, and the rule's numbers only where the file writes them all as constants",
 'use_when': 'writing yield_estimator.py so that checks of the folder see which ready stop rule it binds and '
             "with what numbers, or reading a folder's stop rule from its text to learn its rule, its "
             'formula or the most it declares',
 'files': ('yield_estimator.py',),
 'says': 'bound_rule(text) reads the text of a yield_estimator.py and runs none of it, so it knows only what '
         "the text says plainly. It gives back (the rule's name, the rule, the line that imports it), or "
         'None when the text imports no ready rule or is not Python. It is a reader for checks of a folder; '
         "an Episode's own files do not call it. So a folder whose checks are to see its stop rule binds the "
         'ready rule with the plain from-import at the top of the file, from '
         'function_library.yield_estimators.stop_rules, and calls it once, with each number as a literal in '
         'the call or a name the top of the file binds to a literal (target = TARGET under TARGET = 2.0). '
         "That is the form the library's ready-rule entry shows and the form of the three yield_estimator.py "
         'files of the answer_question example, and bound_rule reads each of them with its numbers. The gene '
         'annotation example Episodes write stop rules of their own and import no ready rule, so bound_rule '
         'reads each of their yield_estimator.py files as None. What reads as no rule (None): an import '
         'inside a function, "import ... as s" with s.finite_target(...), and an import of a copy of the '
         'rules from elsewhere (from .support.stop_rules import ...). An "as" name in the from-import is '
         "followed. The library's own reader of the answer, the condition of the ready-rule entry the "
         'designing Episode is shown, asks only whether a rule is bound: on None the designing Episode is '
         'shown the ready rules, with the reason that the folder writes a stop rule of its own. Which call '
         'is read: the first call of an imported rule name the reading comes to, wherever it is in the file '
         '(a call at the top is reached before one nested inside a function or a list); where several rules '
         'are imported, the one called is the one named. What reads as the rule with its defaults, every '
         'number of it and not only the one that could not be read: a number worked out by code '
         "(float('0.02'), a name bound to a call, a name bound to a literal and bound again further down to "
         'something that is not one; the last binding of a name counts), a constant written with a type '
         "(TARGET: float = 2.0, which is not read as a constant), numbers out of the rule's range, a call "
         "that leaves out a number the rule needs (bounded_quality's most), or a rule imported and never "
         'called. A **dict in the call is passed over, so the rule takes its defaults for the numbers in it. '
         'bounded_quality has no default most, so it is then built with a stand-in most of 1.0. The stand-in '
         'is only there so that FORMULA and the names of SETTINGS can be read, which are the same whatever '
         'the numbers; it takes no decision from an Episode. So from what bound_rule gives, trust FORMULA '
         'and the names of SETTINGS always, and the numbers only for a file that writes them all as '
         'constants. What comes back is the ready rule as the call builds it: a folder that adds to it (the '
         'answer_question root extends FORMULA with its own words and wraps fit with a check of a report not '
         "yet handed in) is read as the ready rule with the call's numbers, without what the folder added.",
 'shows': 'from function_library.yield_estimators.stop_rules import bound_rule\n'
          '\n'
          'IMPORT = "from function_library.yield_estimators.stop_rules import bounded_quality\\n"\n'
          'name, rule, line = bound_rule(IMPORT + "MOST = 2.0\\nRULE = bounded_quality(most=MOST, '
          'continuation_cost=0.02)\\n")\n'
          'assert name == "bounded_quality" and rule.SETTINGS["most"] == 2.0 and '
          'rule.SETTINGS["continuation_cost"] == 0.02\n'
          'assert line == "from function_library.yield_estimators.stop_rules import bounded_quality"\n'
          'name, rule, line = bound_rule(IMPORT + "RULE = bounded_quality(most=2.0, '
          'continuation_cost=float(\'0.02\'))\\n")\n'
          'assert rule.SETTINGS["most"] == 1.0 and rule.SETTINGS["continuation_cost"] == 0.005\n'
          'name, rule, line = bound_rule(IMPORT + "MOST: float = 2.0\\nRULE = '
          'bounded_quality(most=MOST)\\n")\n'
          'assert rule.SETTINGS["most"] == 1.0\n'
          'assert bound_rule("from .support.stop_rules import bounded_quality\\nRULE = '
          'bounded_quality(most=2.0)\\n") is None\n'
          'assert bound_rule("x = 1\\n") is None\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/stop_rules.py',
              'bound_rule: only top-level from-imports of MODULE are looked for; the first call found by '
              'ast.walk is read; _constants keeps the last top-level plain assignment of each name to a '
              'literal; _value reads a name or a literal; any failure builds the rule from _STAND_IN, where '
              'bounded_quality gets most 1.0'),
             ('statistical_tests/library_entries.py',
              '_writing_a_stop_rule: the one reader of bound_rule in the library, which asks only whether it '
              "is None, and the entry's how, the form bound_rule reads"),
             ('episodes/answer_question/think/yield_estimator.py',
              'the plainest bound file: the import, one call with a literal, the four names bound'),
             ('episodes/answer_question/find/yield_estimator.py',
              'literals in the call, so its continuation_cost of 0.02 is read'),
             ('episodes/answer_question/yield_estimator.py',
              'binds bounded_quality with literals and then extends FORMULA and wraps fit: bound_rule reads '
              "the ready rule with the numbers 1.0, 0.016 and 0.05, not the folder's own FORMULA or fit")),
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'What the completion ready rules give back under the four names FORMULA, SETTINGS, fit and '
               'should_stop: fit reads the whole record and works out the stop, and should_stop only returns '
               'it.'),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'Which ready rule to bind before writing its import, chosen by what credit.py counts.'),
              ('yield_estimators/lessons/stop_rules/credit_past_most/the_declared_most_read_and_tested_before_a_run.py',
               "How declared_most reads the most a rule's settings declare, under target or most, and the "
               "test of a folder's scripted goes against that most before any run."),
              ('statistical_tests/lessons/library_entries/relevant_to_design/the_ready_stop_rules_in_the_librarys_own_words.py',
               'What the designing Episode is shown of the ready rules when bound_rule reads no rule, and '
               'why a folder that imports a copy from its own support is read as writing its own.'))}
