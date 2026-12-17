LESSON = {'topic': 'Letting the model read on through a long view, and carrying what it noted to the parts after',
 'use_when': 'a model must take in a view shown in parts before it chooses, and what it saw in one part must '
             'reach its choice in a later part',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': "In the library's example Episode that answers a research question, and in its child that thinks "
         'the question through, while window_at gives a number below of, the go adds a read_on step to its '
         "choices, beside the others, with an optional piece notes: 'what in this part your choice needs, "
         "carried to the parts after it'. A read_on go returns nothing_done with read_on: {at: the window's "
         'end, notes}; the summary sets at to that end and adds the notes to a list, and the next view says '
         "it is part number of of and lists 'What you noted from the parts before'. When a go acts instead "
         '(an answer given, a report handed in, children commissioned), the summary sets at back to 0 and '
         'empties the notes; depth is kept, so a view the service refused whole stays cut for the rest of '
         'the run. On the last part read_on is not offered. Every part is shown in turn only if the model '
         'chooses read_on: it may act on any part. The child that reads pages offers read_on the same way, '
         'without notes: what it keeps from a part goes into its findings at once.',
 'shows': 'from function_library.model_asking.windows import window_at\n'
          '\n'
          'view = "aa\\nbb\\ncc\\ndd"\n'
          'summary = {"depth": 1, "at": 0, "notes": []}\n'
          'window = window_at(view, summary["depth"], summary["at"])\n'
          'offered = ["think", "find"] + (["read_on"] if window["number"] < window["of"] else [])\n'
          'assert offered[-1] == "read_on"\n'
          'summary = {**summary, "at": window["end"], "notes": summary["notes"] + ["G2 has a finding"]}\n'
          'last = window_at(view, summary["depth"], summary["at"])\n'
          'assert last["number"] == last["of"] and window["text"] + last["text"] == view',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/model_asking/form_and_check/a_form_made_each_go.py',
               'how read_on is put among the choices only while more parts are to come, by a form made each '
               'go'),
              ('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'why a go that only read on is marked nothing_done and left out of the stop rule, and why one '
               'that also made something is not'),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'the whole path this is one step of: what a deciding model is shown each go, made dense by '
               'what the choice turns on, and read in windows only when still too long'),
              ('judging/lessons/judging/answers_to/a_long_file_in_windows_seams_overlap_and_combining.py',
               'the variation for answers that must be combined across windows: windows end at a natural '
               'boundary, repeat the unit before the seam, and each answer is settled or so far'))}
