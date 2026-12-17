LESSON = {'topic': 'A completion stop: the target is the units still obtainable under the commission, the Episode '
          "stops at once on reaching it, and stops earlier when the next gain's upper bound falls to a cost "
          'set as a share of the smallest unit',
 'use_when': 'what a commission can earn is known before the work starts, as a finite sum of fixed units, '
             'and the Episode should end the moment the sum is reached, or soon after its steps stop earning',
 'files': ('yield_estimator.py', 'credit.py', 'messages/read_from_parent.py'),
 'says': 'Only the completion controller ends the Episode; the task never does, and no action means done. '
         "Its target is read_from_parent's: the units still obtainable under until (the estimate and the "
         'launch unless the job is passed back; the known end, unless already known, and the graded result '
         "for extracted). After each unit the controller fits the credit's rises against the real time they "
         'arrived, forecasts the next rise as a band limited to the distance left to the target, and stops '
         "when the band's upper bound is at or below the cost. At the target the distance is 0, so it stops "
         'at once with no further units: a launched commission ends the moment the launch completes, an '
         'extracted one the moment the result is graded. Before the target, units that earn nothing (status '
         'requests on a job still running) bring the bound down until it meets the cost, and the Episode '
         'ends with the job parked. The circumstance: the controller fits work whose whole worth is known a '
         'priori; where what the work will find is not known ahead, an accumulation controller fits, and the '
         'parent above, whose credit has no maximum, stops by a forecast against seconds. Two settings: cost '
         "is settings['cost'] times the smallest credit unit of the commission, taken as a share of a unit "
         'so that it stays below the target and below the credit left before it (the controller raises if '
         'the cost reaches the target); a higher share gives up sooner on a job that shows nothing new and '
         'hands it back parked, a lower one keeps asking longer. parameters set uncertainty_alpha, the '
         'certainty of the band: a smaller alpha widens it and keeps the Episode going longer before it '
         'stops on a run of zeros. Both are settings tuned for the case, not decisions taken from the '
         'Episode.',
 'leads_to': (('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               "the test of the band's upper bound against the cost in full, how a falling credit and a "
               'forecast that cannot be made are taken, and the two builds of this stop'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how to set the cost of going on, and how many goes that add nothing each cost lets pass'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'which stop rule fits which Episode, from what its credit counts and what one go is'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/stop_when_no_step_is_worth_its_seconds.py',
               "the parent's stop, the design for credit with no maximum: each offered step's forecast "
               'weighed against its expected seconds'))}
