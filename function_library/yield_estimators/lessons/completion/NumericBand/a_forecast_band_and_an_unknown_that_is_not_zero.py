LESSON = {'topic': 'A forecast band: a value with the interval it is believed to lie in, a stop that reads its upper '
          'end, an unknown forecast kept apart from zero, and an interval drawn evenly above a floor',
 'use_when': 'putting an interval on a forecast of what the next go will bring or what is still to be found, '
             'reading one in a stop rule, or deciding what a forecast says when the record cannot give one',
 'files': ('yield_estimator.py',),
 'says': 'The estimators of completion and yield_control hand back their forecasts as bands: a value, the '
         'interval it is believed to lie in, and the alpha the interval is drawn at. A stop reads the upper '
         'end, the most the next go could plausibly bring, so it stops only when even that is not worth '
         'going on for: predicted_gain_upper_bound stops when upper is at or below the cost, the '
         'accumulation controller calls a unit flat when the upper end of the expected next credit is at or '
         'below its threshold (and, when its stop comes, names it convergence rather than saturation when '
         'the upper end of what remains is at or below rho), and a ledger is weighted with the upper end. So '
         'the upper end is the end whose width decides when a run stops. A forecast the record cannot give '
         'is unknown, and unknown is never zero: an Episode that has not been able to fit its record has '
         'learned nothing about whether more goes would bring anything, and the code says so in its own '
         'comment, "numerical non-identifiability is a prediction status, never a zero yield". The library '
         'keeps an unknown forecast as a coded band (NumericBand in completion and yield_control, the same '
         'class in both): NumericBand.coded gives status_code -1 (STATUS_INSUFFICIENT: what the fit needs is '
         'missing, such as progress-time receipts, or in the accumulation estimator fewer goes than its '
         'window_size or subsample_size) or -2 (STATUS_UNIDENTIFIABLE: the fit failed numerically), with '
         'value, lower and upper all equal to the code and alpha -1, so the band is still a band that can be '
         "recorded with as_record(); in the completion fit the reason is in the estimate's diagnostics "
         '(unavailable_reason or fit_status). Its upper end is negative, below every cost, so a reader that '
         'compares upper without looking at status_code first would stop on it without a word; every reader '
         'in the library tests status_code == 0 first (predicted_gain_upper_bound, the accumulation verdict, '
         "the ledger weighting, the ready rules' fit, which also reports why_not_known). What is made from "
         'an unknown band is unknown: the combined band takes STATUS_UNIDENTIFIABLE if any part has it and '
         "STATUS_INSUFFICIENT otherwise (estimate_score_yield's gain and loss parts, the accumulation "
         "estimator's _coded_of). An unknown forecast stops nothing by itself; an Episode with an unknown "
         'forecast is still ended by what else its stop rule reads: an accumulation Episode by its empty '
         "list of items, and an Episode that names a ledger share by the ledger's average, which stands in "
         'for the missing forecast and can stop it. A known zero is a different band: at the target, '
         'estimate_bounded_credit_yield gives NumericBand.exact(0) (alpha 0, lower = upper = 0) before it '
         'looks at whether the fit is known, so a finished job stops whatever its fit. When an estimator '
         'says unknown is part of its formula: the completion fit has no minimum record and is coded -1 only '
         'when the times cannot place the history; the accumulation estimator in yield_control is coded -1 '
         'until the record holds both its window_size and its subsample_size of goes. The amounts forecast '
         "cannot go below a floor: zero for the next go's yield and for what remains, the results already "
         'found for the expected total. The even band is value plus or minus the normal z of 1 - alpha/2 '
         'times the standard deviation, with the lower end clamped at the floor and the upper end left as it '
         "is: NumericBand.laplace (floor 0) in completion and yield_control, and yield_control's private "
         '_laplace_band, with which the accumulation estimator draws next discoveries and remaining at floor '
         '0 and the expected total at the floor of what was found. Where several bands make one joint '
         'statement the alpha is shared among them (Bonferroni): estimate_score_yield draws the gain and the '
         'loss bands at alpha / 2 each before subtracting them, and the subtracted band records the full '
         "alpha. yield_control's accumulation estimator draws each of its bands at the full alpha, each band "
         'a statement of its own. NumericBand refuses a status or uncertainty code it does not know, a coded '
         'band whose numbers are not its code, a normal band that is negative or out of order, an exact band '
         'whose alpha is not 0 and a Laplace band whose alpha is not between 0 and 1. None of this changes '
         'how a band is read. Fixed numbers: -1 and -2 are codes, not amounts, and alpha -1 and 0 mark a '
         'coded and an exact band; the z of 1 - alpha/2 is what makes the band two-sided at alpha; the share '
         'alpha / 2 is what makes two bands hold together at alpha. alpha itself is a setting the caller '
         'passes (DEFAULT_ALPHA 0.05 in completion and yield_control), tuned to how sure a stop must be. No '
         'decision of an Episode turns on any of these.',
 'shows': 'from function_library.yield_estimators.completion import (\n'
          '    NumericBand, STATUS_INSUFFICIENT, STATUS_NORMAL, estimate_bounded_credit_yield, '
          'predicted_gain_upper_bound)\n'
          '\n'
          'unknown = NumericBand.coded(STATUS_INSUFFICIENT)\n'
          'assert unknown.upper == -1.0 and unknown.upper <= 0.05\n'
          'assert predicted_gain_upper_bound(unknown, 0.05).stop is False\n'
          'at_target = estimate_bounded_credit_yield([], initial_credit=1.0, '
          'maximum_credit=1.0).expected_next_gain\n'
          'assert at_target.status_code == STATUS_NORMAL and at_target.upper == 0.0 and at_target.alpha == '
          '0.0\n'
          'even = NumericBand.laplace(1.0, 1.0, 0.05)\n'
          'assert even.lower == 0.0 and even.upper - even.value > even.value - even.lower\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/completion.py',
              'NumericBand with exact, coded and the even laplace (floor 0); estimate_nonnegative_yield '
              'codes -1 with unavailable_reason when the receipts cannot place the history and -2 with '
              'fit_status when the fit fails; estimate_score_yield draws gain and loss at alpha / 2 and '
              'codes the whole when either part is unknown; estimate_bounded_credit_yield gives exact(0) at '
              'the target before it looks at the status; predicted_gain_upper_bound stops only on a normal '
              'band whose upper is at or below the cost'),
             ('yield_estimators/yield_control.py',
              'the same NumericBand and the same completion and bounded-quality path; particular here: '
              '_laplace_band, the even band clamped at a floor, which the accumulation estimator uses for '
              'the expected total at the floor of what was found; that estimator codes -1 until the window '
              'of goes is there; _coded_of combines codes; the accumulation verdict reads remaining.upper '
              "and the expected next credit's upper only when normal and records 'insufficient' otherwise; "
              '_weighted_decision and _weighted let the ledger stand in for an unknown forecast'),
             ('yield_estimators/stop_rules.py',
              "_completion_fit: the ready rules' reading of a coded band, fitted and stop only when the "
              'status is normal, with why_not_known taken from the diagnostics')),
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               "The stop that reads a band's upper end against the cost of going on, and the ready rules and "
               'controllers built on it.'),
              ('yield_estimators/lessons/completion/YieldEstimate/reading_what_the_forecast_hands_back.py',
               'What each reason for an unknown forecast says is wrong in the record, so a designer can find '
               'why a band stays coded.'),
              ('yield_estimators/lessons/completion/estimate_score_yield/a_fall_read_as_a_correction_or_held_at_the_best.py',
               'The signed band a forecast becomes after a fall, whose value and lower end may lie below '
               'zero.'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "How the ledger of earlier runs becomes the whole forecast while this run's band is unknown, "
               'which is how a controller with a ledger share can still stop.'))}
