LESSON = {'topic': 'Showing the ready stop rules to the designing Episode while a folder has no stop rule of the '
          "library's",
 'use_when': 'the code that runs the Episode that designs a folder decides whether to show it the ready stop '
             'rules for yield_estimator.py',
 'files': ('yield_estimator.py',),
 'says': 'relevant_to_design(facts) takes the mapping DESIGN_FACTS names, whose one fact is stop_rule_file: '
         'the text of yield_estimator.py in the folder being written, or None when the folder has none yet. '
         'It returns the entries of FOR_DESIGN worth showing, each in the form relevant gives (name, kind, '
         'for, fits_when, how, example, shown_because), or an empty list. The stop_rules entry is shown when '
         'the folder has no yield_estimator.py yet, and when the one it has writes a stop rule of its own; '
         "it is left out when the file already binds one of the ready rules. The entry's example holds the "
         'settings of finite_target, bounded_quality and open_search. These lines run as written:',
 'shows': 'from function_library.statistical_tests.library_entries import relevant_to_design\n'
          '\n'
          'shown = relevant_to_design({"stop_rule_file": None})\n'
          'assert [entry["name"] for entry in shown] == ["stop_rules"] and shown[0]["shown_because"]\n'
          'own = relevant_to_design({"stop_rule_file": "def should_stop(record):\\n    return False\\n"})\n'
          'assert [entry["name"] for entry in own] == ["stop_rules"]\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/library_entries/relevant_to_design/the_ready_stop_rules_in_the_librarys_own_words.py',
               'why the ready rules are shown this way, what the example numbers are, and which import '
               "counts as binding one: a copy in the folder's own support reads as a rule of its own"),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'which of the three ready rules to bind, by what credit.py counts'),
              ('yield_estimators/lessons/stop_rules/bound_rule/what_a_check_reads_of_a_stop_rule_file.py',
               "how the condition reads the file's text: which forms of import and call bound_rule takes as "
               'a bound rule and which read as none'))}
