LESSON = {'topic': "A completion stop fitted to the commission's target: it ends the moment the milestones asked for "
          'are reached, and winds down by goes that earn nothing when the job fails or keeps running, '
          'returning it still running',
 'use_when': 'stopping an Episode commissioned to see one outside job through to a stated point, which must '
             'end at once when that point is reached and must not sit waiting on a long job when its parent '
             'could be doing other work',
 'files': ('yield_estimator.py', 'messages/read_from_parent.py', 'credit.py'),
 'says': "yield_controller builds a CompletionYieldController with the commission's target and a cost. The "
         'target is set by read_from_parent from what the commission asks: until launched, the estimate and '
         'the launch; until extracted, all four milestones, less the estimate and the launch when a handoff '
         'is passed back and less the ended milestone when a passed-back status already shows the end. At '
         'the target the credit still obtainable is exactly zero and the Episode stops at once, with no '
         'further go: a commission that only launches returns the moment the launch completes, and one that '
         'extracts returns at the extract. Before the target the controller fits the rises of the goes so '
         'far at their real times and stops when the upper bound of the next rise is at or below the cost. '
         'So when the target is out of reach (the job failed at the service, and the fix, the new estimate '
         'and the relaunch earn nothing until a result is graded; or status requests keep showing it '
         'running) a few goes that earn nothing pull the forecast under the cost and the Episode ends. A job '
         'still running is then returned parked to the parent, with the wait notice, and the parent comes '
         'back to it later; the model is told it need not wait for it. A job that is launched and then '
         'checked periodically is let go and come back to, not waited on in full when the wait is long, so '
         "the parent goes on with other work meanwhile. The cost is settings['cost'] (0.5) times the "
         'smallest unit of the commission: half a unit, always below the target (the controller requires it) '
         'and below the whole unit still missing before the target, so the Episode never stops while a '
         'milestone is still forecast to come. It is a setting: a larger share winds a stalled or running '
         'job down after fewer empty goes and hands it back to the parent sooner, a smaller one keeps asking '
         "longer; settings['parameters'] (the band's uncertainty_alpha) sets how sure the forecast must be. "
         "No ledger share is named, so the stop reads this run's goes alone. This is the controller for a "
         'known list of things to check off; open-ended work, whose credit has no target, takes the '
         'accumulation or forecast controller, as the parent does.',
 'leads_to': (('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'how to choose among a completion, a bounded quality, an accumulation and a forecast stop '
               'from what the credit counts and what one go is'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how the cost of going on is set from the smallest unit or tuned on records of runs, and what '
               'raising or lowering it does'),
              ('yield_estimators/lessons/yield_control/CompletionYieldController/weighing_the_ledger_into_a_target_or_a_maximum.py',
               'the same controller adjusted to weigh the rises of earlier runs into its forecast, for an '
               'Episode that runs again and again on like work'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/stop_when_no_step_is_worth_its_seconds.py',
               "the stop for the parent's open credit: each offered step forecast against its expected "
               'seconds, held while a job this Episode returned is parked'))}
