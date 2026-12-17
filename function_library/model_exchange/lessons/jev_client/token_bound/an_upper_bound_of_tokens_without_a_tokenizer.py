LESSON = {'topic': "token_bound: an upper bound of a text's tokens, its UTF-8 byte length, with no tokenizer "
          'installed',
 'use_when': "sizing a text or a JSON value against a model's token limit without installing the model's "
             'tokenizer',
 'files': ('task.py',),
 'says': 'token_bound(value) gives the UTF-8 byte length of a text, or of a value written as compact JSON. '
         'Every o200k_base token decodes to at least one byte, so the bound is never below the true token '
         'count: a request that fits by it fits the model. It is what the Jev budgets are checked against '
         '(through jev_token_estimate), and the literature code uses it to size windows and to record each '
         "window's count beside a Jev assessment (JEV_TOKEN_BOUND names the bound in that record).",
 'shows': 'from function_library.model_exchange.jev_client import token_bound\n'
          '\n'
          "assert token_bound('h\\u00e9llo') == 6   # the accented letter is two bytes\n"
          'assert token_bound({\'a\': 1}) == 7       # \'{"a":1}\'\n',
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/jev_client/jev_token_estimate/the_byte_bound_with_the_providers_margin.py',
               "the margin multiplied onto this bound for the measuring model's own count, with which a "
               'request is checked against its budgets'),
              ('model_exchange/lessons/jev_client/window_text/cutting_a_text_into_windows_that_fit.py',
               'cutting a text by this bound into windows of at most a byte budget, losing nothing'),
              ('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               'how the measuring units use this bound: a text cut into windows of at most 22,000 bytes, '
               "each request's estimate checked against the budgets less the headroom, and each window's "
               'token count kept in the record'))}
