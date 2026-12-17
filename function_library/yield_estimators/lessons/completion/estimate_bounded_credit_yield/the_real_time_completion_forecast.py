LESSON = {'topic': 'The real-time completion forecast: every change of credit fitted against the real time it was '
          'received, over the whole history, cold each time, limited by what is left below the declared '
          'most; and the one adjustment between its two copies, the unit time is read in',
 'use_when': 'stopping an Episode whose credit runs toward a known most (a finish, a list to get through, a '
             'quality with a declared best), deciding what a stop rule counts as time and as an observation, '
             'choosing what of such a forecast to tune, or Episodes whose goes differ much in length (a '
             "short first read before long writes, a child's run of an hour)",
 'files': ('yield_estimator.py', 'credit.py'),
 'with': ('estimate_nonnegative_yield', 'CompletionYieldEstimator', 'YieldParameters'),
 'says': 'The point. estimate_bounded_credit_yield(scores, parameters, contexts=, initial_credit=, '
         'maximum_credit=) forecasts what the next go will add to a credit that runs from 0 to a declared '
         "most. It fits each go's raw change of credit (never divided by time) against the real time that "
         "go's result was received, over every go from the first, starting cold from the prior each time, "
         'and gives back a band (expected_next_gain) whose upper end is cut to what is left below the most '
         'and which is exactly 0 at the most. A stop rule then stops when that upper end is at or below the '
         'cost of going on. So a job that reaches its most stops on the go that reaches it, with no '
         'wind-down goes, and a job that stalls short of it stops once the fitted gains have fallen so far '
         'that even the favourable end of the next go is not worth its cost. The circumstance. It is for '
         'credit with a most known beforehand: a finish (pieces of a job, requirements to check off, the '
         'units a commission put into its target), where credit above the target is an error; or a quality '
         'whose definition declares the best it can be, which a run may never reach. Where nobody knows '
         'beforehand how much there is to find (a search, a reading for facts), there is no most to declare '
         'and the accumulation forecast is the one. The other way round, an open-search forecast, which '
         'expects of the next go the average gain per go so far, ends a checklist that runs from 0 to 1 at '
         'about a fixed count of goes whatever it is doing, since each go adds only a small share of the '
         'way. A built Episode does not call this function: it binds the ready rule finite_target or '
         'bounded_quality, which run it on the record. How time is read, and why. A go that ran and failed '
         'adds the progress it made, zero included; a request refused before it ran is no observation; '
         "children's work that overlaps is counted once, by subtracting timestamps; a late result counts at "
         'the time the parent received it, since credit stands for the evidence the parent has just '
         'received. Time is a dimensionless coordinate, (t - t_first) / unit, so multiplying every time by '
         'one factor leaves the forecast unchanged, and the forecast is credit expected of the next go at '
         'the time of the latest receipt (this function takes no evaluation_time), not a rate per second. '
         'Because each change sits at its real time, a go that adds nothing after a long wait pulls the '
         'forecast down more than one after a short wait. Missing times, receipts of another run, Episode or '
         'boot, a zero span or receipts out of order leave the forecast not known (a coded band, never a '
         'zero), with no fallback to ranks, invented durations or the current clock. Every history length is '
         'fitted at once: no window, no minimum number of goes, no subsample; before any go the forecast is '
         "the prior's alone (value about 1.65, upper about 21 at alpha 0.05, whatever the credit's units), "
         'cut to the distance left, so a cost at or above the distance left stops a controller before its '
         'first unit (a ready rule makes no fit before a go, so it stops after its first). Each fit starts '
         "at the prior's mode with the prior's curvature, so the same history always gives the same "
         'forecast. The model assumes what a go adds declines with time; late discoveries can break it. The '
         'most limits the forecast, never the credit. A non-negative band has its upper cut to the headroom '
         '(the most less the credit now); a band after a fall is signed, its upper cut to the headroom and '
         'its lower kept at or above minus the credit now, and a fall lowers the credit now, so the headroom '
         'reopens. At the most the band is exactly 0 even when no go carries a receipt, so reaching the most '
         'ends the work: declare as the most the best the credit can be, not what you expect to reach. Short '
         'of the most an unknown band stays unknown. A credit now below 0 or above the most raises '
         'ValueError, with no tolerance for rounding (the ready rules read a credit within a billionth of '
         'the most as the edge before they call this function); only the credit now is checked, so a path '
         'that left the range and came back passes this function, while CompletionYieldEstimator (which '
         'refits the whole history at each observe) checks every step. CompletionYieldEstimator is this '
         'function with the target as the most, which also refuses a target not above 0 and credit past the '
         'target in its own words; each observe costs one whole fit, so a stop rule handed the whole record '
         'at each go calls this function once instead. What a designer tunes, and the fixed numbers. Two '
         "things only: uncertainty_alpha (0.05 unless set), the band's certainty, where a smaller alpha "
         "draws a wider band, a higher upper end and a later stop; and the cost of going on, in the credit's "
         'own units. Both are settings that trade how long a run goes on without gain against stopping on '
         'goes that would still have added; goes that add nothing before the stop are how the forecast '
         'learns where to stop, and replaying recorded runs is how the two are set. Nothing else of the fit '
         "is tuned. Its numbers are inside the scoring code and none is an Episode's decision: the kernel is "
         'log expected mark = beta - exp(log_delta) * x + a latent term integrated over 15 fixed quadrature '
         'points; the priors (beta mean 0 variance 36; log_delta mean log(0.05) variance 4, a decay per unit '
         'of time, not per second; an observation intercept of variance 36 held by its prior; a coupling of '
         'variance 9 held at 0, since with completed goes only there is no failure model to identify it) are '
         'what the fit stands on before the marks say more; the box of each parameter (beta and the '
         'intercept -20 to 20, log_delta -12 to 3), the clamp of the exponent to -50..50 and the lgamma term '
         '(constant in the parameters, a numerical offset that changes no fit) keep the arithmetic finite; '
         "the optimiser's at most 100 steps, a gradient of 1e-6 counted as flat, the 1e-4 "
         'sufficient-decrease test, steps halved down to 2^-20, a curvature below 1e-10 resetting its matrix '
         'and difference widths of 1e-4 x (1 + |value|) are guards on a loop and tolerances, and the '
         "optimiser has no global optimum, so bands can jump between history lengths; a receipt's seconds "
         'must agree with its nanosecond readings to a relative 1e-12, a tolerance for rounding. A history '
         'with a fall splits alpha in two (a Bonferroni split), alpha/2 for the gains and alpha/2 for the '
         'losses, and subtracts the two bands into one signed band, which, like every band here, is not '
         'coverage calibrated. The variation: two copies, one adjustment. completion.py is the real-time '
         'section of yield_control.py with one change: YieldParameters gains time_unit, which says what one '
         "unit of the coordinate is. FIRST_SPAN ('first_receipt_span', the default and yield_control.py's "
         "only unit) is the span from the Episode's start to its first receipt, fixed once. MEAN_SPAN "
         "('mean_receipt_span') is the span from the start to the latest receipt divided by the number of "
         'receipts, the mean real time of one go, measured again at every fit. With goes of equal length the '
         'two are the same unit and the forecasts are identical, and under FIRST_SPAN the two copies give '
         'the same forecast for the same history. Take MEAN_SPAN whenever goes differ much in length: when '
         'the first go is far shorter than the rest, FIRST_SPAN makes every later go many units long, the '
         'fitted decay wears the forecast down in a few goes, and an Episode is stopped on goes that still '
         'gain (a design whose first go is a read of a second and whose writes take a minute each can be '
         "stopped on the go of its largest gain); and an Episode whose later goes include a child's run of "
         'an hour is stopped under FIRST_SPAN after the second flat hour when its first go takes 10 seconds, '
         'and not even after the fifth when it takes 600, so the unit should not rest on the first go. Under '
         'MEAN_SPAN a long go that adds nothing also lengthens the unit, so it pulls the forecast down less '
         'than under FIRST_SPAN; the ready rules make up for that by handing a long go as several marks, one '
         'per typical go it lasted, before they read time in MEAN_SPAN. The ready rules finite_target and '
         "bounded_quality pass MEAN_SPAN themselves, and read a go's real seconds only when the task names a "
         'time limit (time_limit_seconds); without one they hand every go as one mark of the same length, '
         'and the two units agree. yield_control.py has no time_unit: a settings dict carrying one is '
         "refused there ('Unknown yield settings'), its records name the unit only under time_scale_source, "
         "and its provenance also carries the source's license. yield_control.py also holds "
         'BoundedQualityYieldEstimator, the same keeper of a history as CompletionYieldEstimator for a most '
         "the run may never reach: no target of its own, its record bound as 'bounded_quality_credit_yield', "
         "a range not valid or credit outside it refused in the function's words; and it wraps both "
         'estimators in controllers, whose completion controller refuses a cost at or above the target, '
         'while neither estimator refuses any cost, so keep the cost below the distance left yourself.',
 'shows': 'from function_library.yield_estimators.completion import FIRST_SPAN, MEAN_SPAN, '
          'PROGRESS_TIME_VERSION, estimate_bounded_credit_yield\n'
          'from function_library.yield_estimators import yield_control\n'
          '\n'
          'def receipts(seconds):\n'
          '    ends, now = [], 0.0\n'
          '    for length in seconds:\n'
          '        now += length\n'
          '        ends.append(round(now * 1e9))\n'
          '    return [{"progress_time": {"version": PROGRESS_TIME_VERSION, "status": "available",\n'
          '                              "point_kind": "progress_receipt", "run_id": "r", "episode_id": '
          '"e",\n'
          '                              "boot_id": "b", "origin_monotonic_ns": 0, "observed_monotonic_ns": '
          'end,\n'
          '                              "reference_observation_monotonic_ns": ends[0],\n'
          '                              "reference_elapsed_seconds": ends[0] / 1e9, "elapsed_seconds": end '
          '/ 1e9}}\n'
          '            for end in ends]\n'
          '\n'
          'seconds = [1.0] + [60.0] * 11          # a one-second read, then eleven writes of a minute\n'
          'gains = [1 / 30] * 12                  # every go adds a thirtieth of the way\n'
          'def forecast(unit, spans=seconds):\n'
          '    return estimate_bounded_credit_yield(gains, {"time_unit": unit}, contexts=receipts(spans),\n'
          '                                         initial_credit=0.0, '
          'maximum_credit=1.0).expected_next_gain\n'
          'assert forecast(FIRST_SPAN).upper < 0.025 < forecast(MEAN_SPAN).upper\n'
          'assert forecast(FIRST_SPAN, [60.0] * 12) == forecast(MEAN_SPAN, [60.0] * 12)\n'
          '\n'
          'plain = yield_control.estimate_bounded_credit_yield(gains, None, contexts=receipts(seconds),\n'
          '                                                    initial_credit=0.0, maximum_credit=1.0)\n'
          'assert plain.expected_next_gain.as_record() == forecast(FIRST_SPAN).as_record()\n'
          '\n'
          'at_most = estimate_bounded_credit_yield([0.5, 0.5], initial_credit=0.0, maximum_credit=1.0)\n'
          'assert at_most.expected_next_gain.upper == 0.0 and at_most.ready\n'
          'try:\n'
          '    yield_control.estimate_bounded_credit_yield([], {"time_unit": MEAN_SPAN}, initial_credit=0.0, '
          'maximum_credit=1.0)\n'
          '    raise AssertionError("the copy without a time unit refuses one")\n'
          'except ValueError:\n'
          '    pass\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/completion.py',
              'estimate_nonnegative_yield, estimate_score_yield and estimate_bounded_credit_yield are the '
              "forecast; _time_operands reads the receipts and holds the one adjustment (MEAN_SPAN's scale); "
              'YieldParameters carries time_unit; CompletionYieldEstimator keeps a history toward a target; '
              "the module's docstring gives the reason for the time unit"),
             ('yield_estimators/yield_control.py',
              'the same forecast in its first section, with FIRST_SPAN only and no time_unit setting; '
              'BoundedQualityYieldEstimator beside CompletionYieldEstimator; the controllers that wrap them '
              '(a completion controller refuses a cost at or above its target; a controller that names a '
              "ledger share weighs the ledger into the decision); the source's license in the header and in "
              'provenance()'),
             ('yield_estimators/stop_rules.py',
              'finite_target and bounded_quality call estimate_bounded_credit_yield with MEAN_SPAN on the '
              'share of the most, after handing a long go as several marks')),
 'leads_to': (('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'Which ready rule a built Episode binds to run this forecast, chosen by what credit.py '
               'counts.'),
              ('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               "The stop that holds this forecast's upper end against the cost of going on, in its two "
               'builds: the ready rules finite_target and bounded_quality, and the controllers that keep '
               'state unit by unit.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               "How to set the cost of going on for an Episode's own credit, and how many goes that add "
               'nothing each cost allows.'),
              ('yield_estimators/lessons/completion/YieldEstimate/reading_what_the_forecast_hands_back.py',
               'What in the record keeps this forecast unknown, reason by reason, and which part of its '
               'record says which time unit was used.'),
              ('yield_estimators/lessons/completion/estimate_score_yield/a_fall_read_as_a_correction_or_held_at_the_best.py',
               'When a fall of credit should be read as the signed correction this forecast fits, and when '
               'credit.py should keep the best so far instead.'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The forecast for the other circumstance, where nobody knows beforehand how much credit there '
               'is to earn.'))}
