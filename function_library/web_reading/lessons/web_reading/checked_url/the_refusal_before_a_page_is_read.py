LESSON = {'topic': 'checked_url: the refusal of an address that may not be read, before anything leaves the run',
 'use_when': "an Episode's own code takes an address from a page or a search and has to know whether "
             'read_page will refuse it',
 'files': ('task.py',),
 'says': 'checked_url(url) answers url itself when it may be sent to the web tool to read, and raises '
         'ValueError saying why when it may not: it is not text or is empty, it holds what looks like a key, '
         'token or password, it is not an http or https address with a host, it carries a user name, a '
         'password or a credential-named query value, or its port is no number or out of range. Where the '
         'host is reached is learned only when the page is read, and read_page then says so in its error '
         'rather than raising. It is plumbing that read_page already calls first, so an Episode that calls '
         'read_page need not call it; use it only to learn that an address is refused without reading it. An '
         'address copied from a page may carry a credential in its query, so the refusal is a thing an '
         'Episode can meet with addresses it did not write.',
 'leads_to': (('web_reading/lessons/web_reading/read_page/reading_a_long_page_in_parts.py',
               'the read that runs this check first: what read_page answers, and how a page that cannot be '
               'read once the address passes (no such host, a host not on the public internet, a failed '
               'page) comes back as an error to keep with the step rather than raising'),
              ('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               "how an Episode that makes its calls from its model's answers keeps an address refused before "
               "anything is sent as that step's error, and goes on"))}
