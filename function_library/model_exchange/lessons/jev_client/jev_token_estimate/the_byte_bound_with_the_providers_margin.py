LESSON = {'topic': 'jev_token_estimate: the tokens Jev is expected to count for a text or a request',
 'use_when': 'checking whether a request to Jev fits its token budgets before it is sent',
 'files': ('task.py',),
 'says': 'jev_token_estimate(value) is token_bound(value) times JEV_TOKEN_ESTIMATE_MULTIPLIER (1.25), '
         'rounded up: the count to compare with JEV_REQUEST_TOKEN_BUDGET and JEV_EVALUATION_TOKEN_BUDGET. '
         'The multiplier is there because the provider counted 1.153 to 1.225 times the local o200k_base '
         'count on captured requests, so 1.25 keeps the estimate above what the provider counts. It is a '
         "tool's margin under its provider's limit; no decision of an Episode turns on it.",
 'shows': 'from function_library.model_exchange.jev_client import jev_token_estimate\n'
          '\n'
          "assert jev_token_estimate('abcd') == 5   # 4 bytes times 1.25\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/jev_client/token_bound/an_upper_bound_of_tokens_without_a_tokenizer.py',
               'the byte bound this multiplies, and why it is never below the true token count'),
              ('model_exchange/lessons/jev_client/JevDecisionClient/its_key_its_limits_and_its_failures.py',
               'the two budgets this estimate is compared with, the headroom callers leave under them, and '
               'the refusal before sending'),
              ('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               'how callers use the 1.25 when a request is over: the window size narrowed by the overflow '
               'divided by 1.25, which brings the overflow back to bytes of text, and the text cut again'))}
