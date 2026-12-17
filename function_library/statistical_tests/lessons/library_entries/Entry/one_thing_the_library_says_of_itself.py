LESSON = {'topic': 'An entry: how one test of the library describes itself and when it is worth showing',
 'use_when': "an Episode's code shows the library's statistical tests to another Episode on the goes where "
             'they fit, or adds a test with its entry',
 'files': ('task.py', 'episode.py'),
 'with': ('relevant', 'relevant_to_design'),
 'says': 'Entry is a named tuple that describes one thing of the library once: name, kind ("test" for a '
         'statistical test, "stop_rule" for the ready stop rules), what_for, fits_when, how (the form it is '
         'used in), example, when, grader and measures. when is a function that takes the facts the '
         "Episode's own code worked out (FACTS names them: last_enter_singles, last_report_unused, "
         'share_measures, used) and returns the reason the entry is shown now, in words, or None when it is '
         "not. grader is the test's function, None for a thing that is no test, and measures are the names "
         'of the measurements it takes. ENTRIES holds the entries of the five tests; FOR_DESIGN holds the '
         'one for the designing Episode. An Episode does not write an Entry; the code that shows entries '
         'calls relevant (or relevant_to_design) and an entry added to the library is shown when its when '
         'fits. No fact reads what a command printed.',
 'leads_to': (('statistical_tests/lessons/library_entries/relevant/the_library_puts_its_tests_in_front_of_an_episode_when_they_fit.py',
               'why the tests are put in front of an Episode by code on the go they fit, rather than listed '
               'in its instructions or looked up by it'),
              ('statistical_tests/lessons/library_entries/relevant/what_each_condition_reads_and_its_numbers.py',
               'how to write the when of a new entry: the facts a condition reads, and why each of its '
               'numbers takes no decision from the Episode'),
              ('statistical_tests/lessons/library_entries/relevant_to_design/the_ready_stop_rules_in_the_librarys_own_words.py',
               "the entry made for the designing Episode: the ready stop rules described in the library's "
               'own words, and which import counts as binding one'))}
