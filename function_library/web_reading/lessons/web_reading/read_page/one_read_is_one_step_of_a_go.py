LESSON = {'topic': "One call, one step: read_page and search_web ask no model and loop over nothing, so the Episode's "
          'own goes do the reading on',
 'use_when': 'deciding how an Episode moves through long web pages and many search results: whether a tool '
             'should read a whole site, follow links or sum a page up by itself, or the Episode should '
             'choose each next part',
 'files': ('task.py', 'episode.py'),
 'says': 'Each call of read_page is one read: one fetch by the web tool and the part asked for; each call of '
         'search_web is one query and its answer. Neither asks a model, follows a link or reads on by '
         "itself. A long page is read on by the Episode's next go calling read_page(url, characters, "
         'end_character), so every part read is a step its own model chose, its record holds, and its credit '
         "and stop rule see. In the library's example find, each go its model reads the part its last step "
         'brought and chooses read_on, a search, or a read of another page; the rest of a page is left '
         'unread only by that choice, and what was left unread is said. They are kept to one step because '
         'moving through pages and results is where iterating has value here: which part to read next, and '
         'which search to try, are worth choosing in the light of what the last step brought, so those '
         "choices are the Episode's own goes. That is the only reason: a tool may be as complicated inside "
         'as it likes, a whole workflow of many steps and model calls, when all that is wanted of it is its '
         "output. Which service answers a search or reads a page is the web tool's setting and the run's "
         "keys, not the Episode's choice.",
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'the line between a tool and an Episode in general, with tools that are whole workflows of '
               'model calls and the child Episodes that iterate on a tool and sum it up'),
              ('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               'the Episode whose goes do the reading on: what its model reads each go and how it chooses a '
               'search, a read of a page from a given character, or read_on'),
              ('episodes/lessons/answer_question/find/credit_by_papers_with_a_bounded_stop.py',
               'what those goes earn and what ends them: each paper counted once at its best finding, and '
               'the stop for a credit that never reaches its most'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/one_pick_a_go_and_everything_else_by_code.py',
               'the shape for the other circumstance, where examining each result is a long child run: code '
               'runs the search and every step that needs no judgement, and the model only picks which '
               'result to examine next'))}
