LESSON = {'topic': 'A completion controller stops the Episode at once at its target, and winds it down when goes that '
          'earn nothing pull the forecast of the next rise below a cost of half the smallest unit',
 'use_when': 'an Episode with a finite target must end the moment the target is met, and must also end on '
             'its own when the target cannot be met (the job failed with nothing left to change, or it keeps '
             'running), with no counter of empty goes',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': 'The stop is the completion controller fitted on the record: the rise of each go is a mark at its '
         'real time, the fit gives a band for the next rise, the band is capped at the credit still '
         "obtainable, and the Episode stops when the band's upper end is at or below the cost. At the target "
         'the credit still obtainable is exactly zero, so it stops at once. Before it, the credit left is at '
         'least one unit, above the cost, so it stops only when goes that earn nothing (a status still '
         'running, a failure with no other resource) have pulled the fitted band below the cost; while the '
         'fit is unknown it does not stop. A search still running at that point is returned parked with its '
         "wait notice, and the parent's continuation follows it later. The settings are tuned for the case. "
         "cost is a fraction of the smallest unit of the commission, 0.5 (half a unit), so the parent's "
         'scale of units cancels and the cost is always below the target, as the controller requires: a '
         'higher cost ends a stalled or failed search after fewer empty goes and hands it back sooner, a '
         "lower one waits on it longer inside this commission. parameters is the controller's "
         'uncertainty_alpha (0.05 unless set), the width of the band the stop reads: a smaller alpha widens '
         'the band and keeps the Episode going for more empty goes. A stop never comes from a count of empty '
         'goes or from the model saying it is done: the controller can be made more or less eager only '
         'through these settings.',
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'the completion controller itself: the state it keeps, why it stops before the first unit '
               'when commissioned at its target, why it refuses a cost at or above the target, and how it '
               'differs from the ready rules'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how many goes that earn nothing a given cost allows, and how to set it from the smallest '
               'step the credit can take or tune it on records of runs'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'the stop rules for the other circumstances, among them the forecast stop of the parent that '
               'commissions this Episode'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'what becomes of a search this stop hands back still running: the parent holds its own stop '
               'and takes the continuation once the estimate has passed'))}
