LESSON = {'topic': 'JevDecisionClient: calibrated yes/no probabilities from a classification model, shown to the '
          'deciding model as measurements',
 'use_when': 'checking many candidates (search results, windows of a page) for relevance to what an Episode '
             'is after, cheaply and once, so that the model that plans the next step can see which are '
             'likely worth opening; a relevance check that is a classification, not reasoning or extraction',
 'files': ('task.py',),
 'says': 'JevDecisionClient asks Jev, a classification model, for the probability that the answer to each '
         "named yes/no question (a 'noul') is yes, over one shared state. Await nouls(state=..., "
         "questions={name: {'instructions': ..., 'criteria': {'true': ..., 'false': ...}}}) (criteria "
         'optional): one request carries every question, and the JevNoulVectorDecision it gives back holds a '
         'probability in [0, 1] for each question asked and the response. The client returns probabilities '
         'and never routes, selects or credits.\n'
         '\n'
         'Relevance checking is a classification call, and that is where Jev is used: a unit of the Episode '
         'measures each candidate once, before its deciding model plans, and the Episode keeps the '
         'measurement as a record. In the literature Episodes it is used in two places: the search parent '
         'measures each returned result against its search goal, to help choose which page to open next, and '
         'the page measures each window of its candidates against each information need, to help choose '
         'which chunk or table goes to which leaf. Only candidates not yet used are shown: in the search '
         "parent each result's probability beside its provider rank, its description and the outcomes of "
         'earlier page children; in the page the best-measured needs of each table and the best chunks for '
         "each need. They are measurements for the deciding model's planning, not a rule that the largest "
         'must be taken; the model still chooses. Extraction is done by a model filling a form and the stop '
         'by the yield estimator; Jev does neither. A check need not be a form: sometimes it is just a Jev '
         'relevance check, sometimes one model check; the model is used sparingly, not never.',
 'shows': 'from function_library.model_exchange.jev_client import JevDecisionClient\n'
          '\n'
          "jev = JevDecisionClient(api_key='not-a-real-key')\n"
          "questions = {'relevant': {'instructions': 'Does `text` report a measured value for `goal`?',\n"
          "                          'criteria': {'true': 'it reports one', 'false': 'it does not'}}}\n"
          "state = {'goal': 'ParB binding constant', 'text': 'ParB bound parS with Kd 10 nM.'}\n"
          'assert jev.nouls_request_token_count(state=state, questions=questions) > 0\n'
          "assert 'not-a-real-key' not in repr(jev)\n"
          '# decision = await jev.nouls(state=state, questions=questions); '
          "decision.probabilities['relevant']\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               'the whole path it is used in: the yes/no question worded to measure a possible contribution '
               'and not the topic, long texts cut into windows, requests packed to the limits, and the views '
               'the chooser is shown'),
              ('model_exchange/lessons/jev_client/JevDecisionClient/its_key_its_limits_and_its_failures.py',
               'where the key is read from, the two token budgets past which a request is refused before '
               'sending, and what raises'),
              ('model_exchange/lessons/jev_client/JevNoulVectorDecision/the_probabilities_of_the_questions_asked.py',
               'what nouls gives back, and how a caller reads one probability per question with the response '
               'kept beside it'))}
