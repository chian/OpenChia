LESSON = {'topic': 'search_web: when an Episode reaches its sources through the public web, and why its numbers take '
          'no choice from it',
 'use_when': 'an Episode has to find sources (papers, pages, documents) on the public web because the task '
             'gives no search of its own, or a designer weighs the web against a search tool the task '
             'provides',
 'files': ('episode.py', 'task.py'),
 'says': 'search_web, with read_page, is how an Episode of the library reaches pages of the public web: one '
         'query sent, then the pages it chooses read. Where a task gives a search of its own over its '
         'sources, that is the search the task is meant to be worked with: a tool the task provides is meant '
         'to be used. Whether a run may reach the network at all is the business of the sandbox around it, '
         'not of these functions. Its numbers take no decision from an Episode: RESULTS_AT_ONCE, 5, is only '
         'what a search answers with when the call names no number, and each call may name its own results '
         '(find hands results to its model as an optional piece of a search and tells it the 5); 100 is the '
         "web tool's own most, given however many are asked for. A search that worked and found nothing "
         'answers an empty found with error None; one that failed answers error saying why; neither raises. '
         "What raises ValueError, before anything is sent, is the caller's own wrong call.",
 'shows': 'import asyncio\n'
          '\n'
          'from function_library.web_reading.web_reading import search_web\n'
          '\n'
          '# Refused before anything leaves the run: an empty query, and a number of results below 1.\n'
          'for query, results in (("   ", 5), ("attention in transformers", 0)):\n'
          '    try:\n'
          '        asyncio.run(search_web(query, results))\n'
          '        raise AssertionError("a wrong call is refused")\n'
          '    except ValueError:\n'
          '        pass\n',
 'runs': 'python',
 'leads_to': (('web_reading/lessons/web_reading/search_web/finding_pages_by_a_query.py',
               'the call itself: what search_web answers, how it is bound in episode.py and called in '
               'task.py, and how a description it gives may be quoted'),
              ('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               "the test behind 'its numbers take no decision': a default the model may override and a "
               "tool's own limit among the kinds of fixed number that settle nothing an Episode should "
               'decide'),
              ('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               'an Episode that reaches its sources this way: each go its model chooses a search, a read or '
               'read_on, with the arguments of search_web and read_page as the pieces of its answer'),
              ('episodes/lessons/gene_annotation/organism_identification/each_option_said_plainly_by_what_it_can_and_cannot_do.py',
               'how the model choosing a search or a read is told of them: what each brings back and does '
               'not, its default it may set otherwise, and the most results the service gives, said beside '
               'the option'))}
