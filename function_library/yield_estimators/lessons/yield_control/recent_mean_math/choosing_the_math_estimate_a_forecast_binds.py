LESSON = {'topic': 'Choosing the math estimate a forecast controller binds: how fast a step that stops paying is '
          'priced out, and how long a fresh step stays on offer',
 'use_when': "choosing how a step's forecast learns from what steps of its kind earned earlier in this run: "
             'dropping fast after a repeat that added nothing, staying on offer while its record is short, '
             'or fitting finds that dwindle with every unit',
 'files': ('yield_estimator.py',),
 'with': ('score_yield_math', 'accumulation_math'),
 'says': "A forecast controller forecasts each offered step from this run's units of the step's kind and "
         "situation, read by the math estimate the Episode binds (open_yield_controller('forecast', ..., "
         'math_estimate=...) in its yield_estimator.py), and from the ledger of earlier runs, weighted in by '
         'weighted_estimate up to ledger_max_share; with no ledger row the forecast is the math alone. The '
         'math estimate is the part an Episode swaps: a function (marks, contexts) -> band, the marks being '
         "this run's rises of that kind, oldest first (for a bounded step each a share of its max potential, "
         'held within 0 to 1, a bounded unit that lost credit raising before any math sees it; for an '
         "UNBOUNDED step the gain itself, which may be negative) and the contexts their units' estimation "
         "contexts. The controller reads only the band's upper end, capped at 1 for a bounded step and then "
         'multiplied by the offered max potential. A coded band (the math has no number yet) leaves the '
         'forecast to the ledger alone; with no ledger row and no prior row the forecast is unknown, and an '
         'unknown forecast never lets the Episode stop. So the math decides two things a run shows: how fast '
         'a step that has stopped paying is priced out, and how long a fresh step stays on offer. The '
         'library makes three.\n'
         '\n'
         'recent_mean_math() is the mean of the marks with the latest at weight 1 and each earlier one at '
         'half the weight of the one after. Its band is exact, so the upper end is the mean itself, and it '
         'has a number from the first unit (coded only with no unit). The forecast learns from what the step '
         'did in this run after its first round, so a step that added nothing a second time is forecast very '
         'low: a step that earned 0.6 and then nothing is forecast at a third of 0.6, and at a seventh after '
         'a second empty repeat. Bind it where kinds of step recur within a run and one that has stopped '
         "paying should give way to the others at once: the library's root (commissions of heads, checks of "
         'claims), organism identification (classifiers taking seconds to minutes) and sequence homology '
         "(local tools beside jobs at a service) bind it. An UNBOUNDED step's mean of mixed signs can be "
         "negative, and its band is then signed. The halving is the formula's weight, a half-life of one "
         'unit.\n'
         '\n'
         'score_yield_math(alpha=0.05) is estimate_score_yield, the real-time fit the bounded-quality and '
         'completion controllers make: every mark fitted against the progress receipt time of its unit and '
         "read at the latest unit's time, as a Laplace band at alpha. It needs every unit's progress "
         'receipt, all on one clock of one run; without them its band is coded and the ledger carries the '
         'forecast. With few units the band is wide, and since the controller reads its upper end the step '
         'stays near its whole max potential: a bounded step that earned 0.3 of its most is forecast at all '
         'of it after one unit, still at most of it after an empty second unit, and at about half after an '
         'empty third; it comes down as the fit narrows. Bind it where each kind of step should stay on '
         'offer until its own record in this run is a few units long rather than be priced out by one empty '
         'result; alpha sets the width, and a smaller alpha keeps steps on offer longer. A fall in an '
         "UNBOUNDED step's gains is fitted as a correction, gains and losses apart. The library's feature "
         'calling Episode binds it, each of its searches (letters, database, program) a situation of its '
         'own.\n'
         '\n'
         "accumulation_math(control) is the accumulation controller's incidence fit, by the marks' rank and "
         "not by time (the contexts are not read), with the Episode's AccumulationControl: its window and "
         'minimum observed units (8 and 4 in ADAPTIVE_CONTROL and FIXED_CONTROL) and its alpha. Until a kind '
         'has that many units in this run and situation its band is coded: the forecast is the ledger alone, '
         'and with no ledger row it is unknown and the Episode cannot stop while the step is offered. After '
         'the window it reads the upper end of the fit of new finds dwindling with rank. Bind it where a '
         "step's gains are new things found that should dwindle as more of the same kind is done, and either "
         'the ledger already holds that kind or the Episode can afford to run each kind through its window '
         "before it can be priced out. A negative mark (a fall in an UNBOUNDED step's gain) raises: the "
         'incidence fit reads only the rises of a credit that never falls. No example Episode of the library '
         'binds it.\n'
         '\n'
         "The halving, alpha, and the control's window, minimum and alpha are settings of a formula inside "
         'automatic code: no decision of an Episode turns on them, and an Episode that wants another '
         'weighting binds another math estimate. Whatever math is bound, a step named in run_alone_actions '
         "is forecast without the ledger's rows (a bounded one still with the Episode's prior rows, if it "
         'sets ledger_prior_rows), a step with max potential 0 is forecast at 0, and a step whose last '
         'attempt in that situation was refused is forecast at 0.',
 'shows': 'from function_library.yield_estimators.yield_control import (ADAPTIVE_CONTROL, '
          'PROGRESS_TIME_VERSION,\n'
          '    ForecastParameters, ForecastYieldEstimate, accumulation_math, recent_mean_math, '
          'score_yield_math)\n'
          '\n'
          'def receipt(place, length=60.0):\n'
          '    first, end = round(length * 1e9), round(length * place * 1e9)\n'
          "    return {'progress_time': {'version': PROGRESS_TIME_VERSION, 'status': 'available',\n"
          "                              'point_kind': 'progress_receipt', 'run_id': 'r', 'episode_id': "
          "'e',\n"
          "                              'boot_id': 'b', 'origin_monotonic_ns': 0, 'observed_monotonic_ns': "
          'end,\n'
          "                              'reference_observation_monotonic_ns': first,\n"
          "                              'reference_elapsed_seconds': first / 1e9, 'elapsed_seconds': end / "
          '1e9}}\n'
          '\n'
          'def forecast(math, gains, ledger=()):\n'
          "    units = tuple({'action_type': 'search', 'max_potential': 2.0, 'gain': gain, 'pending': "
          'False,\n'
          "                   'refused': False, 'context': receipt(i + 1)} for i, gain in enumerate(gains))\n"
          "    parameters = ForecastParameters(definition='d', ledger_max_share=0.1, "
          'ledger_recency_rate=0.1)\n'
          '    estimate = ForecastYieldEstimate(parameters, units, math)\n'
          "    return estimate.expected_gains({'search': 2.0}, {'search': list(ledger)}, None)['search'][0]\n"
          '\n'
          'assert abs(forecast(recent_mean_math(), [0.6, 0.0]) - 0.6 / 3) < 1e-12\n'
          'assert abs(forecast(recent_mean_math(), [0.6, 0.0, 0.0]) - 0.6 / 7) < 1e-12\n'
          'assert forecast(score_yield_math(), [0.6]) == 2.0\n'
          'assert 1.5 < forecast(score_yield_math(), [0.6, 0.0]) < 2.0\n'
          'assert forecast(accumulation_math(ADAPTIVE_CONTROL), [0.6, 0.0, 0.0]) is None\n'
          "row = {'max_potential': 2.0, 'gain': 0.4, 'weight': 1}\n"
          'assert abs(forecast(accumulation_math(ADAPTIVE_CONTROL), [0.6, 0.0, 0.0], [row]) - 0.4) < 1e-12\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/yield_control.py',
              'accumulation_math, score_yield_math and recent_mean_math, side by side above '
              'weighted_estimate, with the comment above them that gives the contract (marks, contexts) -> '
              "band; _run_estimate, where only the band's upper end is read, capped at 1 for a bounded step, "
              'and a coded band becomes no number; _situation_value, where that number is weighted with the '
              'ledger; estimate_score_yield and _AccumulationIncidenceEstimator, the fits two of the three '
              "wrap (by receipt time; by rank, coded below the control's window)"),
             ('episodes/gene_annotation/yield_estimator.py',
              'the root binds recent_mean_math(): commissions of heads and claim checks of about two hours, '
              "an empty check pulling that kind's forecast down at once, the ledger's share of earlier runs' "
              'checks keeping it above 0'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              'recent_mean_math() with one prior row, so a classifier with one empty run in the ledger is '
              'not priced out'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'recent_mean_math() with alignments forecast from this run alone, where the math is the whole '
              'forecast'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'the one Episode that binds score_yield_math(): searches by situation (letters, database, '
              'program), each kept on offer while its fit in this run is wide'),
             ('configuration/yield_declarations.py',
              'open_yield_controller requires math_estimate for the forecast kind and hands it to the '
              'controller; its docstring names accumulation_math(control) as an example')),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               "The controller this math estimate is bound into, and how the math's upper end becomes each "
               "offered step's forecast."),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "What the math's value is weighed with, what the forecast is while the math has no number, "
               'and prior rows that keep a step on offer through the ledger.'),
              ('yield_estimators/lessons/completion/estimate_score_yield/a_fall_read_as_a_correction_or_held_at_the_best.py',
               'How the real-time fit that score_yield_math wraps reads a fall, gains and losses fitted '
               'apart.'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The incidence fit of accumulation_math in its own controller, for an Episode whose every '
               'unit is one kind of search.'))}
