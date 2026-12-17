LESSON = {'topic': 'A view too long for one ask, as windows read in order with nothing cut',
 'use_when': 'a source or a record is longer than the model service takes at once and must be read all of '
             'it, in turn',
 'files': ('task.py',),
 'with': ('halves', 'window_at'),
 'says': 'windows(text, depth) returns (start, window) pairs after depth cuts: depth 0 is the text whole, '
         'and each further cut halves every window at the line break nearest its middle (see halves). '
         'Together the windows are the text, in order, and start is where in the text a window begins. A '
         'window of one character is not cut, so asking for more cuts than a text allows gives fewer '
         'windows. Use depth for the number of times the service has refused the view whole: start at 0, and '
         'add one each time it is refused. In a go, keep depth and at in the summary and call window_at to '
         'get the window to show now; call windows when you want them all.',
 'shows': 'from function_library.model_asking.windows import windows\n'
          '\n'
          'text = "aa\\nbb\\ncc\\ndd"\n'
          'assert windows(text, 0) == [(0, text)]\n'
          'cut = windows(text, 1)\n'
          'assert len(cut) == 2 and "".join(part for _, part in cut) == text\n'
          'assert all(text[start:].startswith(part) for start, part in cut)',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/windows/window_at/the_window_holding_a_place.py',
               'the window to show on this go, from depth and at kept in the summary, and when the reading '
               'is done'),
              ('model_asking/lessons/windows/windows/read_in_windows_never_cut.py',
               'why a long view is read in windows and never cut to fit, and why no size is set ahead of a '
               'refusal'),
              ('model_exchange/lessons/jev_client/window_text/cutting_a_text_into_windows_that_fit.py',
               'the variation for a measuring model given a byte budget: the text cut into pieces of at most '
               'that budget, checked to join back whole'),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               "the whole path this is one step of: the deciding model's view built dense by what its choice "
               'turns on, and read in windows only when it is still more than the model service takes'))}
