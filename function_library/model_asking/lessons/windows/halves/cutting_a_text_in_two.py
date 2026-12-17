LESSON = {'topic': 'Cutting a text in two at the line break nearest its middle',
 'use_when': 'a text was refused as too long and must be read in two parts, or a window must be cut again '
             'without losing anything',
 'files': ('task.py',),
 'says': 'halves(text) returns two parts read in turn, which together are the text whole. The cut is at the '
         'line break nearest the middle, kept at the end of the first part, else at the middle; a text of '
         'fewer than two characters cannot be cut and gives None, so test for None before using the parts. '
         'For reading a long view in turn across goes, use window_at, which keeps track of where a window '
         'starts; halves is for cutting one text you hold.',
 'shows': 'from function_library.model_asking.windows import halves\n'
          '\n'
          'assert halves("aa\\nbb\\ncc\\ndd") == ["aa\\nbb\\n", "cc\\ndd"]\n'
          'assert halves("abcd") == ["ab", "cd"]\n'
          'assert halves("a") is None',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/windows/window_at/the_window_holding_a_place.py',
               'for reading a long view in turn across goes: window_at keeps where a window starts and how '
               'many times the view was refused'),
              ('model_asking/lessons/windows/halves/cutting_the_larger_of_two_texts.py',
               'how the example Episode that reads pages uses halves when two texts shown together are '
               'refused, and what None tells it'))}
