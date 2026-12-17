LESSON = {'topic': 'A completion stop: the target is the credit the commission can still obtain; the Episode ends at '
          "the target, or earlier once goes that earn nothing bring the forecast's upper bound down to the "
          'cost',
 'use_when': 'an Episode has a finite, known target of credit (a list of steps to tick off), it should end '
             'the moment the target is reached, and a run of goes that earn nothing while it waits on '
             'something slow should end it and hand the rest back rather than hold it',
 'files': ('yield_estimator.py', 'messages/read_from_parent.py', 'credit.py'),
 'says': 'The stop rule is the completion controller (CompletionYieldController, through the shared '
         'completion_controller). Its target is read from the commission: the information and handoff units '
         'unless the commission continues a job launched earlier, plus, for until extracted, the graded unit '
         'and the information unit of the job known ended unless the parent already knew it ended. Its '
         'forecast is a fit of the credit each go added so far against real time, with the upper bound '
         'limited to what is left to the target; the Episode stops when that bound is at or below the cost, '
         "settings['cost'] times the smallest credit unit of the commission. At the target nothing is left, "
         'so it stops at once; a cost at or above the target raises. With until launched the launch reaches '
         'the target, so the Episode ends right after it and the job keeps running at the service. With '
         'until extracted, status checks that show the job still running earn nothing, each lowers the '
         'fitted forecast, and after a few the bound reaches the cost and the Episode ends, handing the job '
         'back parked with its wait notice. That is the intent: a long job is launched and then checked on '
         'now and then, not waited for, and the parent goes on with other work and continues the job later. '
         'A completion rule fits where what can be obtained is known in advance; an accumulation rule is for '
         'open-ended work whose yield is not known beforehand. The settings are tuned for the case and trade '
         'as follows: a larger cost multiple ends a visit after fewer checks that earn nothing (more '
         'parking, more later visits), a smaller one keeps checking longer in one visit; '
         "settings['parameters'] holds the fit's uncertainty_alpha (0.05 unless set), and a smaller alpha "
         'widens the band, so more goes that earn nothing pass before the stop. No ledger share is given to '
         "this controller, so its decision is the plain upper bound of this run's fit.",
 'shows': 'from function_library.yield_estimators.yield_control import CompletionYieldController, '
          'PROGRESS_TIME_VERSION\n'
          '\n'
          'def at(seconds):\n'
          "    # a progress receipt of the run's clock, as the system hands one with each completed unit\n"
          '    ns = 1 + int(seconds * 1e9)\n'
          "    return {'progress_time': {'version': PROGRESS_TIME_VERSION, 'status': 'available', "
          "'point_kind': 'progress_receipt',\n"
          "                              'origin_monotonic_ns': 1, 'reference_observation_monotonic_ns': 1 + "
          'int(20e9),\n'
          "                              'observed_monotonic_ns': ns, 'reference_elapsed_seconds': 20.0,\n"
          "                              'elapsed_seconds': (ns - 1) / 1e9, 'run_id': 'r', 'episode_id': "
          "'e', 'boot_id': 'b'}}\n"
          '\n'
          'def goes(target, cost, steps):\n'
          "    controller = CompletionYieldController('bvbrc_metacats', 0.0, cost, target, "
          "{'uncertainty_alpha': 0.05})\n"
          '    credit, seconds, taken = 0.0, 0.0, []\n'
          '    for name, gain, took in steps:\n'
          '        credit, seconds = credit + gain, seconds + took\n'
          "        step = controller.observe(name, {'credit': credit, 'estimation_context': at(seconds)})\n"
          '        taken.append(name)\n'
          '        if step.stop:\n'
          '            return taken\n'
          '    return taken\n'
          '\n'
          '# until launched (units 1): the target is 2 and the Episode stops right after the launch\n'
          "assert goes(2.0, 0.5, [('estimate', 1.0, 20), ('launch', 1.0, 40), ('monitor', 0.0, 120)]) == "
          "['estimate', 'launch']\n"
          '# until extracted: the target is 4; checks showing the job still running earn nothing and the '
          'stop comes,\n'
          '# sooner with the larger cost\n'
          "running = [('estimate', 1.0, 20), ('launch', 1.0, 40)] + [('monitor', 0.0, 120)] * 10\n"
          'cheap, dear = goes(4.0, 0.1, running), goes(4.0, 0.5, running)\n'
          'assert len(dear) < len(cheap) < len(running)\n'
          "print(cheap.count('monitor'), dear.count('monitor'))\n",
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               "the completion stop in general: the controller's state kept between units, the record each "
               'decision keeps of why the run ended or went on, and the ready rules that make the same stop '
               'in a yield_estimator.py of their own'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how the cost is set for the job Episodes at half the smallest unit, and how many goes that '
               'add nothing other costs allow'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'the stop rules for the other circumstances: an accumulation for open-ended finds and a '
               'forecast for a parent choosing among kinds of step'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               'what the parent does with the job this stop hands back parked'))}
