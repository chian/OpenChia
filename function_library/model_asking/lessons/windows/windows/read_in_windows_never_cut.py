LESSON = {'topic': 'A view too long for one ask is read in windows, never cut to fit, and no size is set ahead',
 'use_when': 'what a model must be shown can grow past what the model service takes, such as a growing '
             'record of a run, a long page or a long file',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'A text too long to be taken at once is read in windows, never cut: there is no reason to cut a '
         "text for cutting's sake, and reading in windows is the only reason to cut it at all. With windows "
         'nothing of the text is left out, and every part is shown in turn. No number of characters is set '
         'ahead: depth is how many times the service has refused the view whole, so a text the service takes '
         'is shown whole at depth 0, and each refusal halves every window once more. Each cut is at the line '
         'break nearest the middle, else at the middle, and windows do not overlap: a seam can fall inside a '
         "sentence or an entry, and nothing of it is shown twice. The library's judging reads a handed-in "
         'file in windows of its own, which end at a natural boundary and repeat the unit before the seam, '
         'shown as read already, so that what a seam touches stands whole in one window and is not counted '
         'twice. The example Episodes that read their own view with windows combine the parts by the notes '
         "the model carries on read_on (window_at's lesson).",
 'shows': 'from function_library.model_asking.windows import windows\n'
          '\n'
          'view = "goal G1: nothing_there\\ngoal G2: found, 3 findings\\ngoal G3: not_looked\\n"\n'
          'for depth in range(4):\n'
          '    assert "".join(part for _, part in windows(view, depth)) == view\n'
          'assert len(windows(view, 0)) == 1 and len(windows(view, 2)) > len(windows(view, 1))',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/windows/window_at/the_window_holding_a_place.py',
               'how a go keeps depth and at in its summary and shows the window that holds its place'),
              ('model_asking/lessons/windows/window_at/read_on_and_notes.py',
               'how the parts are combined: the model reads on and carries notes from part to part to its '
               'choice'),
              ('judging/lessons/judging/answers_to/a_long_file_in_windows_seams_overlap_and_combining.py',
               'the variation in judging: windows that end at a natural boundary and repeat the unit before '
               'the seam, so that each answer is counted once'),
              ('episodes/lessons/gene_annotation/never_a_message_cut_at_a_length_or_to_the_first_few.py',
               'the wider rule: no message or view between Episodes is made smaller by a cut at a length or '
               'by keeping the first few, and what is built instead'))}
