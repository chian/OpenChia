LESSON = {'topic': 'checked_query: the refusal of a search query that may not be sent out of the run',
 'use_when': "an Episode's own code builds a search query and has to know whether it will be refused before "
             'search_web sends it',
 'files': ('task.py',),
 'says': 'checked_query(query) answers query itself when it may be sent to a search service, and raises '
         'ValueError saying why when it may not: it is not text, it is empty, it holds a NUL character, or '
         'it holds what looks like a key, token or password, as written or percent-decoded. It is plumbing '
         'that search_web already calls before it sends anything, so an Episode that calls search_web need '
         'not call it; the one reason to is to learn that a query is refused without making the search. The '
         "refusal is the calling Episode's own doing, so a query built from text an Episode took in is worth "
         'looking at when this raises.',
 'leads_to': (('web_reading/lessons/web_reading/search_web/finding_pages_by_a_query.py',
               'the call that runs this check itself before it sends anything: what search_web answers, and '
               'that a search that failed comes back as an error for the next go to choose with rather than '
               'raising'),
              ('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               "how an Episode that makes its calls from its model's answers keeps a call refused before "
               "anything is sent as that step's error, and goes on"))}
