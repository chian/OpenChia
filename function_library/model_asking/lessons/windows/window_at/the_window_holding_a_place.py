LESSON = {'topic': 'Showing the window of a long view that holds the place the go has reached',
 'use_when': 'a go reads a long view one window at a time and the summary must say how far the reading has '
             'come',
 'files': ('task.py', 'messages/internal_summary.py'),
 'with': ('halves', 'windows'),
 'says': 'window_at(text, depth, at) returns {"number", "of", "text", "end"}: the window after depth cuts '
         'that holds place at, its number counted from 1, how many windows there are, and where it ends. At '
         'or past the end of the text it gives the last window. Keep depth and at in the summary: show the '
         "window's text, then set at to its end for the next go, so the next window starts where the last "
         'one ended; when the service refuses a window, add one to depth and keep at, and the window cut '
         'again is shown from the same place. The reading is done when end reaches the length of the text '
         'with number equal to of. Nothing of the view is cut.',
 'shows': 'from function_library.model_asking.windows import window_at\n'
          '\n'
          'text = "aa\\nbb\\ncc\\ndd"\n'
          'first = window_at(text, 1, 0)\n'
          'assert (first["number"], first["of"]) == (1, 2)\n'
          'second = window_at(text, 1, first["end"])\n'
          'assert second["number"] == 2 and first["text"] + second["text"] == text\n'
          'assert window_at(text, 1, 999)["number"] == 2',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/windows/window_at/read_on_and_notes.py',
               'how a go offers read_on while the window is not the last, carries notes to the parts after, '
               'and sets at back to 0 when it acts'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               'how a go tells a window refused as too long from the other refusals, and returns cut so the '
               'summary adds one to depth'))}
