LESSON = {'topic': 'When two texts are shown together and the request is refused as too long, cutting the larger of '
          'them',
 'use_when': 'a go shows the model both a record of what is known and a new text to read, such as a part of '
             'a page, and the service refuses them together',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': "The library's example Episode that reads web pages shows each go what is known so far (in windows, "
         'window_at) and the part of a page its last step brought. When the service refuses that request as '
         "too long, its code says what it does: 'the larger of the page's part and what is known so far is "
         "cut in two, and the parts are read in turn. Nothing was read on this go.' If the page's part is at "
         'least as long as the window of what is known and halves can cut it, the go returns nothing_done '
         'with split, the two halves, which the summary reads in turn in place of the part, keeping what the '
         'refusal said with that read; else, if halves can cut the window of what is known, it returns '
         "nothing_done with cut and the summary adds one to that view's depth; else it cuts the page's part "
         'if it can. When neither can be cut, the read is said as failed with the sizes shown, or, with no '
         'page part, the request as refused. halves returns None for a text under two characters, which is '
         'how the go knows a text cannot be cut.',
 'shows': 'from function_library.model_asking.windows import halves\n'
          '\n'
          'part, known = "line one\\nline two\\nline three\\n", "search: found"\n'
          'to_cut = part if len(part) >= len(known) and halves(part) else known\n'
          'assert to_cut == part\n'
          'split = halves(to_cut)\n'
          'assert "".join(split) == part and len(split) == 2',
 'runs': 'python',
 'leads_to': (('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               'the Episode this go belongs to: each go one step, a search, a read of a page from a given '
               'character, or read_on, and nothing cut away'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               'the order of the refusals around this cut: a firewall refusal is never cut, a request too '
               'long is, and a refused answer returns rejected'),
              ('model_asking/lessons/windows/window_at/the_window_holding_a_place.py',
               'how the window of what is known is cut again by adding one to its depth and kept at the same '
               'place'))}
