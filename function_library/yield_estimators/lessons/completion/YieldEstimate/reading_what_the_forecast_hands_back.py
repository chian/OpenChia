LESSON = {'topic': 'Reading what the real-time completion forecast hands back: whether it is known, why not when it '
          'is not, and which part of its record says what',
 'use_when': 'a stop rule on a completion or bounded forecast never stops, or its record shows a coded band, '
             'and the designer must find what in the record keeps the forecast unknown; or keeping and '
             'reading the record of such a forecast to see which time unit, binding and limits stood behind '
             'a stop',
 'files': ('yield_estimator.py',),
 'with': ('provenance', 'CompletionYieldEstimator'),
 'says': 'The point. An estimate is a YieldEstimate: turns (the goes fitted), expected_next_gain (a '
         'NumericBand, or a SignedNumericBand after a fall), parameters, diagnostics and an optional '
         'estimator_binding; it decides nothing, and its band is handed to predicted_gain_upper_bound for '
         "the stop. Read ready before the band: ready is true only when the band's status is 0. A forecast "
         'that is not known is a coded band whose value, lower and upper all equal the code, never a zero, '
         'and predicted_gain_upper_bound never stops on it, so a run whose forecast stays unknown goes on '
         'until its credit reaches the most (where the band is exactly 0 whatever the record holds). The one '
         "exception is in yield_control.py's controllers that name a ledger share: there the ledger's "
         'average stands in for an unknown forecast and can stop the run. Why it is not known. The status '
         'says which kind: -1 (STATUS_INSUFFICIENT) when the times are missing or do not fit together, -2 '
         "(STATUS_UNIDENTIFIABLE) when the fit itself failed numerically, the error's name then in "
         "diagnostics['fit_status']. For -1, diagnostics['unavailable_reason'] names what in the record is "
         "wrong, and each asks something of the record: 'progress_time_unavailable' (a go has no receipt in "
         'its context, or its receipt is not of this version or says it is not available without a reason of '
         "its own; with one, that reason is named); 'invalid_progress_clock' and "
         "'invalid_progress_reference_span' (a receipt's clock fields are missing, negative or out of order, "
         "or its span is zero); 'invalid_progress_clock_arithmetic' (a receipt's seconds do not agree with "
         "its nanosecond readings); 'history_time_requires_actual_progress_receipt' (a time point that is "
         "not a progress receipt); 'progress_time_completion_identity_conflict' (a receipt and the "
         'completion evidence beside it name different runs, Episodes or decisions); '
         "'progress_clocks_not_comparable' (receipts of another run, Episode, boot or reference); "
         "'progress_receipt_clock_order_conflict' (receipts out of order); "
         "'forecast_precedes_observed_progress' (a time asked for before the latest receipt). A list of "
         'contexts whose length differs from the scores is no record at all and raises ValueError '
         "('real_time_yield_requires_aligned_contexts'). After a fall the gain part's reason is also put at "
         "the top, and both parts' full records sit in diagnostics['gain_component'] and ['loss_component'] "
         '(the ready rules gather the first reason found there as why_not_known). Before any go there is '
         "nothing to time: the forecast is the prior's alone and known, ready true, "
         "diagnostics['fitting_scope'] 'prior_only' and 'time_binding' 'unobserved_origin_prior_only'. So a "
         'known band at turns 0 is no evidence of anything the Episode did. What the record says, part by '
         "part. diagnostics hold what this fit used: once there are receipts, 'time_scale_source' and "
         "'reference_elapsed_seconds' (the length of one unit in seconds), and in completion.py 'time_unit' "
         "(after a fall these sit inside the 'gain_component' and 'loss_component' records, not at the top); "
         "under a declared most also 'current_credit' and 'remaining_positive_credit' (the headroom), and "
         "from CompletionYieldEstimator 'completion_target' and 'remaining_deliverable_credit'. as_record() "
         "puts under 'provenance' the estimate's own binding where it has one and provenance() where it has "
         'none: estimate_nonnegative_yield and estimate_score_yield give none; estimate_bounded_credit_yield '
         "(and yield_control.py's BoundedQualityYieldEstimator) bind 'bounded_quality_credit_yield' with the "
         "declared range; CompletionYieldEstimator binds 'target_completion_yield' with its target. "
         'provenance() is one fixed description of the base fit and does not look at the settings: it names '
         'the first span as the time scale whatever time_unit was used, so a record made with MEAN_SPAN '
         'still says first span there, and only the diagnostics say the unit really used. Its '
         "'calibrated_confidence_interval' is False, and its 'limitations' are the plain statement of what "
         'the fit does not promise: the band is not coverage calibrated and depends on the working model; a '
         'decline of what a go adds is assumed, so late discoveries can break it; credit units must stay '
         'fixed within an Episode; the forecast conditions on the current time and predicts no finishing '
         'time; no failed go is estimated from completed goes only; the optimiser is local, so bands can '
         "jump between history lengths; before any loss is seen none is assumed. yield_control.py's "
         "provenance() is the same with the source's license added, and its diagnostics carry no "
         "'time_unit', since it reads time one way only.",
 'shows': 'from function_library.yield_estimators.completion import STATUS_INSUFFICIENT, '
          'CompletionYieldEstimator, estimate_nonnegative_yield, provenance\n'
          '\n'
          'untimed = estimate_nonnegative_yield([0.1, 0.2], contexts=[{}, {}])\n'
          'assert untimed.expected_next_gain.status_code == STATUS_INSUFFICIENT and not untimed.ready\n'
          'assert untimed.expected_next_gain.upper == -1.0\n'
          'assert untimed.diagnostics["unavailable_reason"] == "progress_time_unavailable"\n'
          'try:\n'
          '    estimate_nonnegative_yield([0.1, 0.2], contexts=[{}])\n'
          '    raise AssertionError("one context per score")\n'
          'except ValueError:\n'
          '    pass\n'
          'before = estimate_nonnegative_yield([], {"time_unit": "mean_receipt_span"})\n'
          'assert before.ready and before.diagnostics["fitting_scope"] == "prior_only"\n'
          'assert before.as_record()["provenance"] == provenance()\n'
          'assert provenance()["calibrated_confidence_interval"] is False\n'
          'assert provenance()["temporal_prior_scale"] == '
          '"first_measured_episode_start_to_progress_receipt_span"\n'
          'bound = CompletionYieldEstimator(0.0, 2.0).state().as_record()["provenance"]\n'
          'assert bound["kind"] == "target_completion_yield" and bound["completion_target"] == 2.0\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/completion.py',
              'YieldEstimate (ready, as_record), _time_point and _time_operands (every reason a forecast is '
              'not known), estimate_score_yield (the gain and loss parts), provenance(), and the bindings of '
              "estimate_bounded_credit_yield and CompletionYieldEstimator; diagnostics carry 'time_unit'"),
             ('yield_estimators/yield_control.py',
              'the same YieldEstimate, reasons and bindings, with BoundedQualityYieldEstimator binding '
              "'bounded_quality_credit_yield'; provenance() adds 'source_license'; diagnostics have no "
              "'time_unit'; _weighted_decision lets a ledger's average stand in for an unknown forecast"),
             ('yield_estimators/stop_rules.py',
              '_why_not_known gathers the first reason from the estimate and its gain and loss parts as '
              'why_not_known')),
 'leads_to': (('yield_estimators/lessons/completion/estimate_bounded_credit_yield/the_real_time_completion_forecast.py',
               'How the forecast that hands back this estimate is fitted, and what its time unit and alpha '
               'change.'),
              ('yield_estimators/lessons/completion/NumericBand/a_forecast_band_and_an_unknown_that_is_not_zero.py',
               'The band itself: its codes, why an unknown band is never zero, and how every reader tests '
               'its status first.'),
              ('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'Where the band is held against the cost of going on, and why an unknown band never stops a '
               'run short of its most.'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               'The controllers in which the ledger of earlier runs stands in for an unknown forecast and '
               'can stop the run.'))}
