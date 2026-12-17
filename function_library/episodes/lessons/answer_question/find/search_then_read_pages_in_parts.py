LESSON = {'topic': 'One step a go: search the web, read a page from a given character, or read on',
 'use_when': 'an Episode looks for passages in web pages or papers that are too long to show a model at once',
 'files': ('task.py', 'episode.py'),
 'says': 'Each go its model reads the part of a page its last step brought, if any, and gives the next step: '
         'search with a query, read with an address (and, when it gives them, how many characters and from '
         'which character), or read_on. The form of an answer and its check are made each go from one '
         "description of the steps, whose pieces are the arguments of the library's search_web and "
         'read_page, so what the model gives is passed to the function as it stands. A page longer than the '
         'part brought goes on after it, and read_on brings the next part from where the last ended; a part '
         'too long for the model service is cut in two and read in turn, and so is the list of what is known '
         'so far. Nothing is cut away: what was left unread is said. A call the function refuses before '
         'anything is sent (an address that is not plain http or https, a number below what it takes) is '
         "kept as that step's error, and the run goes on.",
 'leads_to': (('web_reading/lessons/web_reading/read_page/reading_a_long_page_in_parts.py',
               'the read itself: what read_page hands back (end_character, cut, characters_in_page, error), '
               'how the next part is asked for, and how a failed read is kept and can be asked again'),
              ('web_reading/lessons/web_reading/read_page/one_read_is_one_step_of_a_go.py',
               'why the page and search tools make one call and follow nothing, so that every next part and '
               "every next search is a choice of the Episode's own go"),
              ('model_asking/lessons/model_asking/form_and_check/a_form_made_each_go.py',
               'how the form and its check are rebuilt each go from where the run stands: read_on offered '
               'only while the page goes on, keep only when there is text a quote could come from'),
              ('model_asking/lessons/windows/halves/cutting_the_larger_of_two_texts.py',
               "what the go does when the service refuses the page's part and what is known together: which "
               'of the two is cut in two, and when the read is said as failed'),
              ('episodes/lessons/answer_question/find/what_is_kept_and_what_goes_up.py',
               'what the summary keeps of each search and read from go to go, and how a part of a page left '
               'unread reaches the parent'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'why searching and reading is a child Episode of its own while search_web and read_page stay '
               'tools called one step a go: the line is iteration worth controlling, never what is inside a '
               'tool'))}
