LESSON = {'topic': 'window_text: a text cut, losing nothing, into consecutive windows of at most a byte budget',
 'use_when': 'a text is too long for one request to a measuring or reading model and has to be cut into '
             'pieces that each fit, with nothing lost between them',
 'files': ('task.py',),
 'says': 'window_text(text, budget=n) cuts text at character boundaries into consecutive pieces of at most n '
         'bytes (token_bound), and checks that the pieces joined give the text back. Empty text gives []; a '
         'budget of 0 or less raises ValueError; a single character wider than the budget makes a piece of '
         "its own. The budget is the caller's: the search parent's measurement cuts a result's text to Jev's "
         'evaluation budget less its headroom, narrowing it while the whole request still does not fit, and '
         "takes the result's probability as the largest over its windows; the page halves a candidate's text "
         'until each piece fits.',
 'shows': 'from function_library.model_exchange.jev_client import window_text\n'
          '\n'
          "assert window_text('abcd\\u00e9', budget=2) == ['ab', 'cd', '\\u00e9']\n"
          "assert window_text('', budget=3) == []\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               'how the callers choose the budget and use the windows: narrowed by the overflow until the '
               'whole request fits, or halved and packed into shared requests, a candidate measured as its '
               'highest window'),
              ('model_asking/lessons/windows/windows/read_in_windows_never_cut.py',
               'the design for when no size can be known ahead: a view shown whole and halved at a line '
               'break each time the service refuses it'))}
