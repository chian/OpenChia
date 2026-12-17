LESSON = {'topic': "extend_context: a decision's context with its optional inputs added, those it does not have left "
          'out, a clash refused',
 'use_when': 'building what a deciding model is shown when some inputs exist only for some decisions '
             "(forecasts, service outages, a revision's origin, tool notes) and must not overwrite a field "
             'already there',
 'files': ('task.py',),
 'says': 'extend_context(context, additions, conflict=code) gives a new context holding every addition whose '
         'value is not None; None marks an input the Episode does not have for this decision, so the model '
         'is not shown that field at all rather than shown a null. An addition named like a field the '
         "context already has raises ValueError('<code>:<names>'), so an optional input can never silently "
         'replace a field the decision was built with. It does not change the context it is given.\n'
         '\n'
         "Each Episode's decide builds its context and then adds its optional inputs through it, with the "
         "code 'initial_binding_context_field_conflict': each Episode that calls it adds 'action_yields', "
         'which its internal summary leaves None until the yield estimator has a state to forecast from; the '
         "sequence homology evidence Episode also 'service_outages' and 'revision_origin', and the "
         "experimental activity evidence Episode 'tool_knowledge' when it has a folder of notes on its "
         'tools.',
 'shows': 'from function_library.model_exchange.presentation import extend_context\n'
          '\n'
          "context = {'goal': 'call the genes', 'tools': []}\n"
          "shown = extend_context(context, {'action_yields': None, 'service_outages': ['blast']},\n"
          "                       conflict='context_field_conflict')\n"
          "assert shown == {'goal': 'call the genes', 'tools': [], 'service_outages': ['blast']}\n"
          'try:\n'
          "    extend_context(context, {'goal': 'other'}, conflict='context_field_conflict')\n"
          "    raise AssertionError('not refused')\n"
          'except ValueError as clash:\n'
          "    assert str(clash) == 'context_field_conflict:goal'\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/presentation/extend_context/showing_a_decider_forecasts_when_its_choice_commits_time.py',
               "when the forecast added as 'action_yields' is worth showing the decider at all"),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               "what stands behind 'service_outages': a service that is down priced out for a period, the "
               'time it is down until shown to the decider'),
              ('records/lessons/construction_records/validate_child_selection/a_proposed_alternative_keeps_the_digest_of_what_it_departs_from_and_starts_nothing.py',
               "what 'revision_origin' is: the record that marks a child as an alternative approach, which "
               'the child shows its decision beside the rest of its context'))}
