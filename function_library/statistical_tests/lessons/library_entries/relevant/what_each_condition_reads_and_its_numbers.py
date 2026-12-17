LESSON = {'topic': 'What the conditions of relevant read, and why each of their numbers takes no decision from the '
          'Episode',
 'use_when': "working out the facts an Episode's code hands relevant, or writing the condition of a new "
             'entry so it is shown on the go after the thing it bears on and on no other',
 'files': ('task.py',),
 'with': ('Entry',),
 'says': 'Every fact a condition reads is about what the Episode already holds as evidence or was handed in '
         'a report, and about its last go, so an entry stands in front of the Episode on the go after the '
         'thing it bears on happened and on no other. No fact reads what a command printed, because a guess '
         'at what printed numbers are shows the wrong tests: tests of repeats for the repeated keys of a '
         "search tool's output, and a test of shares for a measure that is a count. Every fact is optional "
         '(a missing one is read as empty), and a key FACTS does not name changes nothing. Its numbers: (1) '
         'Two. The three tests of several measurements of one thing are shown when the last go, an enter, '
         'left a measure holding two or more single measurements, or when a report held two or more numbers '
         'together that were not taken as evidence. Those tests give a range only from two or more values '
         '(with one, the sheet says there is no spread to measure its uncertainty from), so two is where '
         'what they measure is defined. (2) From 0 to 1. count_out_of is shown when a measure whose value '
         "without work and target both lie from 0 to 1 was just given one number, since that test's value is "
         'count / tried, a share from 0 to 1, and a measure whose ends lie outside that range cannot be such '
         "a share; for a measure that is itself a count, the entry's own words say the count is the "
         'measurement and this test does not fit. (3) A pick by position. When several measures or reports '
         'fit, the reason names the first measure in order of name, or the first report in the order the '
         'facts list them; the entry shown is the same whichever is named, so this decides only the wording '
         'of shown_because. (4) Once used, left out: an entry whose name is in used is not shown again, '
         "since the Episode's own record shows the use. (5) The numbers in each entry's example (0.23, the "
         'five scores or values, 6 out of 20) only show the form an enter through that test takes; nothing '
         'reads them. None of these takes a decision from the Episode: they decide only whether a '
         "description is shown, and whether to enter through a test, and which, stays the Episode's choice. "
         "single_measurement's condition is never met, since an Episode that enters at all already uses it. "
         'These lines run as written:',
 'shows': 'from function_library.statistical_tests.library_entries import relevant\n'
          '\n'
          'assert relevant({"last_enter_singles": {"error": 1}}) == []\n'
          'both = relevant({"last_enter_singles": {"loss": 2, "error": 2}})\n'
          'assert all(\'the measure "error"\' in entry["shown_because"] for entry in both)\n'
          'assert relevant({"last_report_unused": [{"episode": "fit", "numbers": 1}]}) == []\n'
          'assert relevant({"last_report_unused": [{"episode": "fit", "numbers": '
          '5}]})[0]["shown_because"].startswith("the report of fit")\n'
          'assert relevant({"last_enter_singles": {"files": 1}, "share_measures": []}) == []\n'
          'assert relevant({"last_enter_singles": {"error": 2}, "printed": [0.2, 0.3]}) == '
          'relevant({"last_enter_singles": {"error": 2}})\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/library_entries/Entry/one_thing_the_library_says_of_itself.py',
               'the parts of an entry a new condition sits in: its words, its grader and the measurements it '
               'takes'),)}
