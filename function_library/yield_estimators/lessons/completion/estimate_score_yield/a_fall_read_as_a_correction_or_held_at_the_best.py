LESSON = {'topic': 'A record that can fall: read the fall as a correction that reopens the distance left, or hold the '
          'best so far',
 'use_when': 'the credit or score a stop rule reads can be lower after a go than before it (a regrade that '
             "finds less, a grader's answer left out, a worse attempt replacing a better one), and the "
             'designer must decide what a fall means before choosing how the stop rule reads it',
 'files': ('credit.py', 'yield_estimator.py'),
 'with': ('SignedNumericBand', 'estimate_bounded_credit_yield'),
 'says': 'Decide first what a fall is, because the library reads a fall in two ways and the wrong one keeps '
         'a run going. A correction, where what was counted is put right downward (a regrade that finds '
         "less, a grader's answer that cannot be used and is left out), is read as the signed change it is: "
         'estimate_score_yield fits the gains and the losses apart and forecasts their difference, which may '
         'be negative, and under a declared most the fall reopens the distance left. A worse attempt that '
         'replaces a better one (a table filled again, a model retrained, an answer rewritten) is no '
         'progress at all: what counts is the best held so far, so ground won back is no new gain and the '
         'goes it took are still time spent.\n'
         '\n'
         'The correction. estimate_score_yield takes signed marginal credits, one per go, each with a '
         'context holding its progress-time receipt. A yield_estimator.py usually binds a ready rule '
         '(finite_target or bounded_quality), which calls it through estimate_bounded_credit_yield; a '
         'designer calls it directly only to write an estimator of their own. With no fall it is '
         'estimate_nonnegative_yield. With a fall it builds two series of the same length at the same '
         "receipt times, the gains (each go's rise, 0 where it fell) and the losses (each go's fall, 0 where "
         'it rose): a 0 is the other sign of a real go, never an invented observation. Each is fitted at '
         'alpha/2, so the two bands together hold at alpha, and the forecast is the gain band less the loss '
         'band, a SignedNumericBand: value g - l, lower g.lower - l.upper, upper g.upper - l.lower. Its '
         'diagnostics give negative_action_count and both components, and say the interval is not coverage '
         'calibrated; provenance() says that before any observed loss the model assumes zero loss. If either '
         'half cannot be forecast, the whole forecast is a coded NumericBand; without receipts it is not '
         'known, never zero. A SignedNumericBand is always available (an unknown forecast is a coded '
         'NumericBand), holds lower <= value <= upper or raises ValueError, and is either a Laplace band (0 '
         "< alpha < 1) or exact (alpha 0: yield_control's recent_mean_math builds one when its "
         'recency-weighted mean is negative). predicted_gain_upper_bound reads its upper exactly as a '
         "NumericBand's, so a correction that leaves the upper bound above the cost keeps the Episode going. "
         'Under a declared most (estimate_bounded_credit_yield, and so the ready rules finite_target and '
         "bounded_quality, which hand it each go's signed change of the share held) the upper is cut to the "
         'headroom and the lower kept at or above minus the credit now; a fall lowers the credit now, so the '
         'headroom grows again, and a later rise is fitted as gain like any other. This is the circumstance '
         'the completion controller of yield_control.py names: it goes on "until credit reaches the '
         'commission\'s finite target or is revised below it". A single correction followed by goes that add '
         'nothing still stops: the distance is offered again, and once nothing comes the forecast falls '
         'below the cost (the lines shown).\n'
         '\n'
         'The best held so far. Do not hand a worse attempt to the signed reading: on a record that swings '
         '(0.6, 0.83, 0.6, 0.83, ...) each climb back is fitted as new gain and each fall as a loss, the net '
         'value hovers near 0 but the upper bound stays far above the cost, and neither finite_target (the '
         'lines shown) nor bounded_quality, which reads the record the same way, stops. Hold the best '
         'instead, in one of two places. In credit.py itself: credit counts progress and never falls, so a '
         'worse attempt earns nothing and takes nothing away, no fall reaches any stop rule, and any ready '
         'rule can read the credit (the answer_question root keeps the best report handed in, and its credit '
         'is what that report earns). Or inside the stop rule, over a record that may still fall: '
         'accumulation_curve(record) takes the score before the first go and after each and gives back a '
         'tuple of the same length whose every place is the most held so far (the first as it is, each later '
         'one the larger of it and the place before; an empty record raises ValueError; no fixed number). '
         'open_search fits its gain from this curve, so a swinging record ends once its time spent passes '
         'what the gain held allows. The accumulation formula itself refuses a fall: accumulation_yield '
         "raises ValueError on a record that decreases, and yield_control's AccumulationYieldController and "
         'accumulation_math raise too, so a credit that counts new things found is given to them as the held '
         'curve, never as the raw record.\n'
         '\n'
         'The two copies of estimate_score_yield and SignedNumericBand, in completion.py and '
         'yield_control.py, are the same code but for one adjustment: the completion.py copy passes '
         'YieldParameters.time_unit on to both halves and to the reading of time, so a fit can read time in '
         'the mean span of one go (MEAN_SPAN, which the ready rules use) rather than the span to the first '
         'receipt, the only unit of the yield_control.py copy. A designer wants the completion.py copy when '
         'goes differ much in length, since with the first span a run whose first go was short is stopped '
         'after fewer flat hours than one whose first go was long. The yield_control.py copy is what its '
         'bounded-quality and completion controllers read every unit through and what score_yield_math hands '
         'its forecast controller. The alpha/2 split is the allocation that makes the two bands hold '
         'together at alpha, inside the fit; alpha itself is a setting (uncertainty_alpha) that sets the '
         'certainty of the band the stop reads. No decision of an Episode turns on either.',
 'shows': 'from function_library.yield_estimators.accumulation import accumulation_curve\n'
          'from function_library.yield_estimators.completion import (SignedNumericBand, '
          'STATUS_INSUFFICIENT,\n'
          '    estimate_score_yield, predicted_gain_upper_bound)\n'
          'from function_library.yield_estimators.stop_rules import finite_target, open_search\n'
          '\n'
          'def record(credits):\n'
          '    return [{"credit_before": a, "credit_after": b, "seconds": 10.0, "outcome": {}}\n'
          '            for a, b in zip(credits, credits[1:])]\n'
          '\n'
          '# A worse attempt replaces a better one, again and again.\n'
          'swinging = [0.0, 0.6] + [0.83, 0.6] * 30\n'
          'corrected = finite_target(target=1.0)\n'
          'read_as_signed = corrected.fit(record(swinging), dict(corrected.SETTINGS))\n'
          'assert read_as_signed["expected_next_gain"] < 0.0 < 0.3 < read_as_signed["upper"]\n'
          'assert not read_as_signed["stop"]\n'
          'held = open_search(initial_expectation=1.0, score_resolution=0.035)\n'
          'read_as_best = held.fit(record(swinging), dict(held.SETTINGS))\n'
          'assert read_as_best["gained"] == 0.83 and held.should_stop(read_as_best, held.SETTINGS)\n'
          'assert accumulation_curve([0.0, 0.6, 0.83, 0.6]) == (0.0, 0.6, 0.83, 0.83)\n'
          '\n'
          '# One correction, then nothing more: the distance reopens, and the run still ends.\n'
          'revised = [0.0, 0.6, 0.83, 0.5]\n'
          'assert not corrected.fit(record(revised), dict(corrected.SETTINGS))["stop"]\n'
          'assert corrected.fit(record(revised + [0.5] * 12), dict(corrected.SETTINGS))["stop"]\n'
          '\n'
          "# The net band may lie below zero; its upper bound is read as any band's.\n"
          'band = SignedNumericBand(-0.1, -0.3, 0.2)\n'
          'assert predicted_gain_upper_bound(band, 0.25).stop and not predicted_gain_upper_bound(band, '
          '0.1).stop\n'
          'assert estimate_score_yield([0.5, -0.2]).expected_next_gain.status_code == STATUS_INSUFFICIENT\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/completion.py',
              'estimate_score_yield: the gains and losses split at the same receipt times and their bands '
              "subtracted; SignedNumericBand's checks; estimate_bounded_credit_yield, where a signed band is "
              'cut to the headroom and a fall reopens it; provenance(), which says the zero-loss assumption; '
              'here time_unit is passed on to both halves'),
             ('yield_estimators/yield_control.py',
              'the same estimate_score_yield and SignedNumericBand, reading time only in the first span; '
              "CompletionYieldController ('or is revised below it') and BoundedQualityYieldController hand "
              "it each unit's signed change; score_yield_math hands it to the forecast controller; "
              'recent_mean_math builds an exact SignedNumericBand; AccumulationYieldController and '
              'accumulation_math raise on a fall'),
             ('yield_estimators/accumulation.py',
              'accumulation_curve, the most held so far; accumulation_yield, which refuses a record that '
              'decreases'),
             ('yield_estimators/stop_rules.py',
              "finite_target and bounded_quality hand the completion estimator each go's signed change of "
              "the share held (_marks), so a fall is a correction there; open_search's fit takes its gain "
              'from accumulation_curve'),
             ('episodes/answer_question/messages/internal_summary.py',
              'the best held in the credit itself: a report handed in is kept as the best only when it earns '
              'at least as much as the best before it'),
             ('episodes/answer_question/credit.py',
              'credit is what the best report handed in earns, so it never falls and the stop rule sees no '
              'fall')),
 'leads_to': (('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'Which ready rule to bind once it is settled what a fall is, chosen by what credit.py '
               'counts.'),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'The question that settles which kind of fall a design has, whether a new result replaces '
               'what is held or adds to it, worked through for both example trees.'),
              ('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               'A credit.py that holds the best itself: every report is scored, the best is kept and written '
               'back, and credit moves only when a report beats it.'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The open_search rule and the other forms of the open-ended stop in full, for a stop that '
               'fits its gain from the best held so far.'))}
