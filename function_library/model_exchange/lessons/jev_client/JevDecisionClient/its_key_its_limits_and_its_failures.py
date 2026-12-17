LESSON = {'topic': 'JevDecisionClient: where its key comes from, the request limits it refuses past, and how a '
          'failure shows',
 'use_when': "calling Jev from an Episode's unit: reading the key, packing a request so it fits, and knowing "
             'what raises',
 'files': ('task.py',),
 'says': "JevDecisionClient.from_repository_env() reads TYPESAFE_API_KEY at run time from the repository's "
         '.env file (JEV_KEY_FILE); a missing file, or a file without exactly one non-empty '
         'TYPESAFE_API_KEY= line, raises JevCallError naming what is missing, never a value. The key is held '
         'inside the client, sent only in the Authorization header, and left out of repr and of every '
         'error.\n'
         '\n'
         'evaluate (which nouls runs off the event loop) refuses with ValueError before sending when the '
         'estimated request passes JEV_REQUEST_TOKEN_BUDGET (64,000) or the shared state plus the longest '
         "question passes JEV_EVALUATION_TOKEN_BUDGET (32,000): Jev's own limits for a whole request and for "
         'one state and question. nouls_request_token_count gives the same two estimates '
         '(largest_evaluation=True for the second) so a caller packs its windows before asking; the callers '
         "pack to each budget less JEV_TOKEN_HEADROOM (10,000), room left for the provider's serialization "
         'and tokenizer. Every answer is checked before anything returns: an HTTP error, a body that is not '
         'JSON, a missing answer or a probability outside [0, 1] raises JevCallError (an HTTP error keeps '
         'the first 2,000 characters of the body). It retries nothing and sets no time limit; the callers '
         "let the error fail the unit. These numbers are the provider's limits and a margin under them, and "
         'how much of an error is kept: no decision of an Episode turns on them.',
 'shows': 'from function_library.model_exchange.jev_client import JevCallError, JevDecisionClient\n'
          '\n'
          "jev = JevDecisionClient(api_key='not-a-real-key')\n"
          "questions = {'relevant': {'type': 'noul', 'instructions': 'Is `text` about `goal`?'}}\n"
          'try:\n'
          "    jev.evaluate(state={'goal': 'g', 'text': 'x' * 40000}, questions=questions)   # refused "
          'before sending\n'
          "    raise AssertionError('not refused')\n"
          'except ValueError as refused:\n'
          "    assert str(refused).startswith('jev_request_exceeds_budget')\n"
          'try:\n'
          "    JevDecisionClient(api_key=' ')\n"
          'except JevCallError as error:\n'
          "    assert str(error) == 'jev_api_key_empty'\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/jev_client/jev_token_estimate/the_byte_bound_with_the_providers_margin.py',
               'how the estimate compared with the two budgets is made, and why its margin is 1.25'),
              ('model_exchange/lessons/jev_client/window_text/cutting_a_text_into_windows_that_fit.py',
               'how a caller cuts a long text into windows under a byte budget with nothing lost'),
              ('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               'how the callers pack to the budgets less the headroom: a window narrowed by the overflow, or '
               'parts halved and many windows packed into one shared request'))}
