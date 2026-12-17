LESSON = {'topic': 'Which model ask_model asks: the transport and the model slot the run supplies, never a choice of '
          'the Episode',
 'use_when': 'binding a model to an Episode, or wondering how a step picks which model or which kind of '
             'model it asks',
 'files': ('episode.py', 'task.py'),
 'says': 'ask_model asks through the model transport the run supplies to every Episode '
         "(supplied('model_transport')), and names the model slot the run's settings give as model_type, or "
         "'reasoning' (DEFAULT_MODEL_TYPE) when they give none; what a slot means is the transport's "
         'business. role only names the ask in the record. An Episode binds ask_model in the TOOLS of '
         "episode.py and calls it in task.py as tools['ask_model'](role, instructions, text, admit, form); "
         "nothing in that call picks a model. This carries the project's rule that the model is a swappable "
         "transport, never a design decision. DEFAULT_MODEL_TYPE is the default of a run's setting: no "
         'decision of an Episode turns on it. The model is asked once and admit is called once on its '
         'answer, so the Rejection raised is the one admit raised (kept as caught[0], the only one there can '
         'be), or, when the answer was empty or not JSON or admit raised another error, one made from the '
         "call's failure (empty_answer, not_json or unusable_answer); no choice is made by that pick. Called "
         'outside a run of an Episode folder, where nothing is supplied, ask_model raises LookupError; given '
         'a form that is not a dict, it raises TypeError before it looks for anything.',
 'shows': 'import asyncio\n'
          '\n'
          'from function_library.model_asking.model_asking import ask_model\n'
          '\n'
          'try:\n'
          '    asyncio.run(ask_model("chooses the next step", "Answer in JSON.", "what is shown", lambda '
          'value: value, {"type": "object"}))\n'
          'except LookupError as missing:\n'
          '    assert "model_transport" in str(missing)\n'
          'else:\n'
          '    raise AssertionError("a model was asked outside a run")\n'
          'try:\n'
          '    asyncio.run(ask_model("chooses the next step", "Answer in JSON.", "what is shown", lambda '
          'value: value, None))\n'
          'except TypeError:\n'
          '    pass\n'
          'else:\n'
          '    raise AssertionError("a form that is not a dict was taken")',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/model_asking/ask_model/asking_with_a_form_and_a_check.py',
               'how a task asks with the call: one description giving the form and its check, the answers '
               'written out in the words, and what the go returns when the answer is refused'),
              ('model_asking/lessons/model_asking/ModelUnavailable/the_model_cannot_be_reached.py',
               'what ask_model raises when the model the run supplies cannot be reached, and why that ends '
               'the run instead of being caught and asked again'))}
