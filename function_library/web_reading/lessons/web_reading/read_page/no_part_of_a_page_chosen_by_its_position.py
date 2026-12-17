LESSON = {'topic': "read_page's numbers: how much a read gives is the caller's to name, no part of a page is cut away "
          "by its position, and the web tool's own limits",
 'use_when': 'deciding how much of a web page a go reads at once, what happens to a very long page, and '
             'whether any of a page is left out without the Episode choosing it',
 'files': ('task.py',),
 'says': 'read_page never chooses for an Episode which part of a page it sees: it asks the web tool for as '
         "much as the tool gives at once (500,000 characters, the tool's own ceiling), and a page longer "
         'than that, which the tool would hand back as its beginning and end with a note, is read whole from '
         'the copy the tool keeps, then given in parts from where the caller says. Too much at once is '
         "answered by passing the parts needed, never by a blind cut that drops a page's middle. Its fixed "
         'numbers take no decision from an Episode: PAGE_AT_ONCE, 15,000 characters, is only what a read '
         "gives when the call names no number, the same as the web tool's own default, and each call may "
         "name its own characters and first_character (the library's example Episode find hands both to its "
         'model as optional pieces of a read and tells it the default). The web tool cuts the copy it keeps '
         'at 2,000,000 characters, its own guard so that a page of many megabytes does not write unbounded '
         "bytes on every read; it is a tool's own limit, and no decision of an Episode turns on it. So for a "
         "page longer than that the text read is the first 2,000,000 characters followed by the tool's note "
         '"[... stored copy truncated at 2,000,000 chars of N; re-extract a more specific URL for the rest '
         '...]", characters_in_page is the length of that copy, and its last part comes with cut False; the '
         'note in the text is what says the page went on. When the kept copy cannot be read, or the tool '
         'kept none, the read answers with text "" and an error that says so, and a page that is a binary '
         "file answers with the tool's error naming its kind. One address is sent to the web tool at a time, "
         'so the first page of its answer that has text is the page asked for; and an address that names no '
         'port is looked up at 443 for https and 80 for http, the ports those addresses mean. No decision of '
         'an Episode turns on either.',
 'leads_to': (('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'the test these numbers pass, for any number of an Episode or a function it binds: name the '
               "decision it settles, and the kinds of number (a default the model may override, a tool's own "
               'limit, a page size) that take none'),
              ('web_reading/lessons/web_reading/read_page/reading_a_long_page_in_parts.py',
               'how a caller reads on: what each read hands back, and the next part asked for from '
               'end_character while cut is True'),
              ('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               'an Episode that hands how many characters to read, and from which, to its model as its own '
               'choice each go, with read_on for the next part'),
              ('episodes/lessons/gene_annotation/never_a_message_cut_at_a_length_or_to_the_first_few.py',
               'the same rule for what passes between Episodes and what a deciding model is shown: made '
               'smaller by meaning, never by a cut at a length, with a page size that loses nothing as the '
               'one exception'))}
