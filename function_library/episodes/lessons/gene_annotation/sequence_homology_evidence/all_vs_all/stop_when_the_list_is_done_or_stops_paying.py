LESSON = {'topic': 'A completion stop: the target is the sum of the units, the run stops at once when it is reached, '
          'and goes that add nothing end it short of the target at a cost set as a multiple of the smallest '
          'unit',
 'use_when': 'an Episode works through a known list of products and should stop the moment the list is '
             'complete, but also stop when steps keep bringing nothing, with one setting for how much '
             'fruitless work it allows',
 'files': ('yield_estimator.py', 'credit.py', 'messages/read_from_parent.py'),
 'says': "Only the library's completion stop rule ends the run. Its target is what the commission can bring, "
         'the sum of the three units. After each go it fits the rises so far against their real times, takes '
         'the upper bound of the band of the next rise, and limits it to the credit still obtainable; the '
         'run stops when that bound is at or below the cost. At the target nothing is left to obtain, so the '
         'run stops on the go that reaches it, the commit. Short of it, goes that add nothing (tries, holds, '
         'failed steps) bring the fitted bound down, so a run whose chain is broken, or whose model keeps '
         'trying tunings without committing, ends with its list unfinished. Two settings are tuned for the '
         'case. The cost is a setting times the smallest unit, so it scales with the units the parent chose; '
         'a higher cost allows fewer goes that add nothing before the stop, a lower one more. The '
         'uncertainty alpha sets the band: a smaller alpha widens it and stops later. A cost at or above the '
         'target raises, and a credit above the target raises. No ledger of past runs is read: each '
         "commission's forecast comes from its own goes. This rule fits a known list whose completion is the "
         'goal, as checking off a list of requirements does. Where the gains have no declared end, an '
         "accumulation stop fits; where each step's most possible gain can be proved and steps differ "
         'greatly in time, the forecast stop of the parent fits.',
 'shows': 'from '
          'function_library.episodes.gene_annotation.sequence_homology_evidence.all_vs_all.yield_estimator '
          'import yield_controller\n'
          'from function_library.yield_estimators.yield_control import PROGRESS_TIME_VERSION\n'
          '\n'
          "units = {'handoff_unit': 1.0, 'information_unit': 1.0, 'graded_unit': 1.0}\n"
          "parent = {'units': units, 'target': 3.0}\n"
          '\n'
          'def go(seconds, credit):\n'
          '    # the credit after a go, with the progress receipt each go hands the stop rule\n'
          '    origin = 10 ** 9\n'
          "    receipt = {'version': PROGRESS_TIME_VERSION, 'status': 'available', 'point_kind': "
          "'progress_receipt',\n"
          "               'run_id': 'r', 'episode_id': 'e', 'boot_id': 'b', 'origin_monotonic_ns': origin,\n"
          "               'reference_observation_monotonic_ns': origin + 10 * 10 ** 9, "
          "'reference_elapsed_seconds': 10.0,\n"
          "               'observed_monotonic_ns': origin + seconds * 10 ** 9, 'elapsed_seconds': "
          'float(seconds)}\n'
          "    return {'credit': credit, 'estimation_context': {'progress_time': receipt}}\n"
          '\n'
          '# The database, the matrix, then the commit: the credit reaches the target and the run stops on '
          'that go.\n'
          "c = yield_controller(0.0, {'cost': 0.001, 'parameters': {'uncertainty_alpha': 0.05}}, parent)\n"
          "print([c.observe('u', go(10 * k, credit)).stop for k, credit in enumerate((1.0, 2.0, 3.0), 1)])  "
          '# [False, False, True]\n'
          '\n'
          '# The database and the matrix, then goes ten seconds apart that add nothing: the cost sets how '
          'many the run allows.\n'
          'for cost in (0.001, 0.01, 0.1):\n'
          "    c = yield_controller(0.0, {'cost': cost, 'parameters': {'uncertainty_alpha': 0.05}}, parent)\n"
          "    steps = [c.observe('u', go(10 * k, credit)) for k, credit in enumerate([1.0, 2.0] + [2.0] * "
          '20, 1)]\n'
          "    print(cost, next(k for k, step in enumerate(steps) if step.stop) - 1, 'goes that add "
          "nothing')  # 13, 10, 6\n"
          '\n'
          'try:\n'
          "    yield_controller(0.0, {'cost': 3.0, 'parameters': None}, parent)\n"
          'except ValueError as error:\n'
          '    print(error)  # completion_cutoff_must_be_below_target\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'the completion controller in full: how the upper bound of the next rise is held against the '
               'cost, what its decision records, and how it differs from the ready rules finite_target and '
               'bounded_quality'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how to choose the cost, the one number that sets how many goes that add nothing a run '
               'allows, with what each value buys'),
              ('yield_estimators/lessons/yield_control/CompletionYieldController/weighing_the_ledger_into_a_target_or_a_maximum.py',
               'the variation of the same controller that also weighs a ledger of earlier runs into its '
               'decision, for an Episode run again and again on like work'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'the other stop rules of the tree side by side, picked by what the credit counts and what one '
               'go is, for work that is not a known list'))}
