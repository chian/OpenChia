LESSON = {'topic': 'JevResponse: one Jev request as it came back, with what it cost in tokens',
 'use_when': 'keeping on the record which model answered a measurement and how many tokens it took',
 'files': ('task.py',),
 'says': 'JevResponse is the frozen record evaluate gives back for one request: model (the model the answer '
         "names, else the client's), answers (each answer the provider gave, keyed by question name), "
         "input_tokens and output_tokens (from the answer's usage, 0 where it gives none) and attempts, "
         "always 1 because the client retries nothing. The search parent's measurement adds up a result's "
         "tokens and attempts over its windows and keeps the model names; the page's measurement keeps each "
         "request's model, tokens and attempts; both in the assessment they hold, so the cost of measuring "
         'is on the record.',
 'shows': 'from function_library.model_exchange.jev_client import JevResponse\n'
          '\n'
          "response = JevResponse(model='jev-1.13.0', answers={'relevant': {'type': 'noul', 'noul': 0.8}},\n"
          '                       input_tokens=120, output_tokens=3, attempts=1)\n'
          "assert response.answers['relevant']['noul'] == 0.8\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/jev_client/JevNoulVectorDecision/the_probabilities_of_the_questions_asked.py',
               'the result that carries this record beside the probability of each question asked'),
              ('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               "how the measuring units keep each request's model, tokens and attempts in the one record of "
               "a measurement that the chooser's views are built from"))}
