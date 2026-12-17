LESSON = {'topic': 'JevNoulVectorDecision: what nouls gives back, one probability for each question asked',
 'use_when': 'reading the yes/no probabilities a Jev request gave for several named questions over one state',
 'files': ('task.py',),
 'says': 'JevNoulVectorDecision is the frozen result of JevDecisionClient.nouls: probabilities maps each '
         'question name asked to a float in [0, 1], the probability that its answer is yes, and response is '
         'the JevResponse of the one request. Only the questions asked are in probabilities, and every one '
         'is there (nouls raises JevCallError otherwise). A caller reads probabilities[name] and keeps the '
         "response's model and tokens beside it.",
 'shows': 'from function_library.model_exchange.jev_client import JevNoulVectorDecision, JevResponse\n'
          '\n'
          "response = JevResponse(model='jev-1.13.0', answers={'relevant': {'type': 'noul', 'noul': 0.8}},\n"
          '                       input_tokens=120, output_tokens=3, attempts=1)\n'
          "decision = JevNoulVectorDecision(probabilities={'relevant': 0.8}, response=response)\n"
          "assert decision.probabilities['relevant'] == 0.8 and decision.response.attempts == 1\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/jev_client/JevResponse/one_request_as_it_came_back.py',
               'what the response kept beside the probabilities holds: the model that answered, the tokens '
               'and the attempts, so the cost of measuring is on the record'),
              ('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               "how the callers turn these probabilities into a candidate's measure, the highest over its "
               'windows, and show them to the chooser'))}
