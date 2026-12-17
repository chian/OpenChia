LESSON = {'topic': 'Which statistical tests to put in front of an Episode on this go, given the facts it holds',
 'use_when': "the code that runs an Episode decides on each go which of the library's statistical tests to "
             'show it, from what it holds as evidence and its last go',
 'files': ('task.py',),
 'says': 'relevant(facts) takes a mapping of the facts FACTS names (last_enter_singles, last_report_unused, '
         'share_measures, used), every one optional, and returns a list of dicts, one for each entry of '
         'ENTRIES worth showing, each {"name", "kind", "for", "fits_when", "how", "example", '
         '"shown_because"}; it returns an empty list when nothing fits. An entry whose name is in used is '
         "left out, since the Episode's own record shows the use. The tests of several measurements of one "
         'thing (scores_over_splits, average_of_repeats, one_more_run) are shown when a measure holds two or '
         'more single measurements or a report held two or more numbers together that were not taken as '
         'evidence; count_out_of is shown when a measure that could be a share was just given one number; '
         'single_measurement is never shown, since an Episode that enters at all already uses it. These '
         'lines run as written:',
 'shows': 'from function_library.statistical_tests.library_entries import relevant\n'
          '\n'
          'shown = relevant({"last_enter_singles": {"error": 3}})\n'
          'assert {entry["name"] for entry in shown} == {"scores_over_splits", "average_of_repeats", '
          '"one_more_run"}\n'
          'assert all(entry["shown_because"] for entry in shown)\n'
          'assert relevant({"last_enter_singles": {"error": 3}, "used": ["one_more_run"]}) != shown\n'
          'assert relevant({}) == []\n'
          'assert [entry["name"] for entry in relevant({"last_enter_singles": {"share": 1}, '
          '"share_measures": ["share"]})] == ["count_out_of"]\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/library_entries/relevant/what_each_condition_reads_and_its_numbers.py',
               "what each fact means, how the Episode's code works it out, and why each number in the "
               'conditions takes no decision from the Episode'),
              ('statistical_tests/lessons/library_entries/relevant/the_library_puts_its_tests_in_front_of_an_episode_when_they_fit.py',
               'why the tests reach an Episode this way: shown by code only on the go they fit, and no '
               'longer once the Episode has used them, rather than listed in its instructions'),
              ('statistical_tests/lessons/statistical_tests/Test/the_tests_are_options_an_episode_chooses.py',
               'that a test shown stays an option, which runs only when the Episode calls it, and how a '
               'design binds the grader it chooses by name and hands it the numbers its commands printed'))}
