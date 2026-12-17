LESSON = {'topic': 'Why the ready stop rules are described to the designer by the library itself, what the example '
          'numbers are, and which import counts as binding one',
 'use_when': 'writing yield_estimator.py for a new Episode and choosing between a ready stop rule of the '
             'library and one of its own, or adding a library entry a designer is shown while a part of the '
             'folder is being written',
 'files': ('yield_estimator.py',),
 'says': 'relevant_to_design is how the library tells a designer of its ready stop rules in its own words: '
         'the code that runs the designing Episode calls relevant_to_design of every library file that '
         "offers one, with the text of the folder's yield_estimator.py, and shows what comes back while that "
         "file is the part being written, with the import line written as one of the folder's own support. "
         'The circumstance is a designer writing the stop rule of an Episode: there are only so many stop '
         'rules worth implementing, so the library is there to help, and a designer has no reason to write a '
         'broken one of its own. What a designer is shown of the library is generated from the library, its '
         'descriptions included. So the entry, its words and its condition are in this file, and adding, '
         'changing or removing a ready rule here changes what the designer is shown with nothing else '
         'changed. The entry only shows: a folder that keeps a rule of its own is shown it again, with that '
         "reason, and nothing else happens here. Its example numbers are each rule's own defaults "
         '(finite_target: target 1.0, continuation_cost 0.01, uncertainty_alpha 0.05; bounded_quality with '
         'most 1.0: continuation_cost 0.005, uncertainty_alpha 0.05; open_search: initial_expectation 1.0, '
         'score_resolution 0.035), shown as an example of what each rule takes; they take no decision from '
         "the designer, who sets the numbers for its Episode: how long a run goes is tuned by a rule's "
         'parameters, so a designer who wants it to go longer sets them so. Which import counts as binding a '
         "ready rule, as the code is: the condition asks bound_rule of the library's stop_rules, which reads "
         'only an import from function_library.yield_estimators.stop_rules. A yield_estimator.py that '
         "imports the rules from a copy in the folder's own support (from .support.stop_rules import "
         'finite_target), the form the designer is shown, is read as writing a stop rule of its own, and the '
         'entry is shown with that reason. These lines run as written:',
 'shows': 'from function_library.statistical_tests.library_entries import relevant_to_design\n'
          'from function_library.yield_estimators.stop_rules import bounded_quality, finite_target, '
          'open_search\n'
          '\n'
          'example = relevant_to_design({"stop_rule_file": None})[0]["example"]\n'
          'assert example["finite_target"] == finite_target().SETTINGS\n'
          'assert example["bounded_quality"] == bounded_quality(most=1.0).SETTINGS\n'
          'assert example["open_search"] == open_search().SETTINGS\n'
          'bound = "from function_library.yield_estimators.stop_rules import open_search\\nRULE = '
          'open_search(initial_expectation=2.0, score_resolution=0.1)\\n"\n'
          'assert relevant_to_design({"stop_rule_file": bound}) == []\n'
          'copied = "from .support.stop_rules import open_search\\nRULE = open_search()\\n"\n'
          'assert relevant_to_design({"stop_rule_file": copied})[0]["shown_because"] == "the folder\'s '
          'yield_estimator.py writes a stop rule of its own"\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'which of the three ready rules to bind, by what credit.py counts: a finish, a quality with a '
               'declared best, or things found with no known number'),
              ('yield_estimators/lessons/stop_rules/bound_rule/what_a_check_reads_of_a_stop_rule_file.py',
               "exactly which forms of import and call bound_rule reads as a bound rule, and when the rule's "
               'numbers can be read from the file'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how to set the numbers the example shows only as defaults: the cost of going on, read off '
               "the credit's smallest step or tuned on records of runs, as the library's Episodes set it"))}
