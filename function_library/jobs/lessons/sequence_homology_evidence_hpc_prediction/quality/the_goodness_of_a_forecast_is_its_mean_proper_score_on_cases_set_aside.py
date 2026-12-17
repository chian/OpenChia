LESSON = {'topic': 'How good a forecast is, measured on fixed measured cases kept out of training and scored by a '
          'proper score, so that being right about time and resources can earn credit',
 'use_when': 'measuring whether a time or resource forecast is any good, so that the quality of the '
             'prediction itself can be credited as progress and a model can be compared before and after '
             'more attempts',
 'files': ('credit.py',),
 'says': 'quality(model, held_out) is the mean, over fixed measured cases, of a score for each case: for '
         'every phase the case measured and the model forecasts, the proper log score of the measured '
         'seconds (a lower-bound measurement scored by the chance of lasting that long), plus the log of the '
         "probability the model gave to the case's actual outcome, success or failure, when the case says "
         "which; a case's terms are averaged, and the cases are averaged. Failures are included in the set. "
         'It refuses an empty set, a case whose id was used in training, and a set none of whose cases has a '
         'measured outcome. The result is a number, higher being better; the function awards no credit, and '
         'the credit that rewards a good prediction is built by the caller from it.\n'
         'Why it is measured: being right about how long a job will take, and about the resources it needs '
         'before anything is launched, is progress, because a good forecast lets other work go on while a '
         'job waits and keeps jobs that are unlikely to be fruitful from being launched. The score is '
         'proper, so the best expected score belongs to the honest distribution. The cases are fixed and '
         'disjoint from training: the function refuses an overlap, and jobs/hpc_campaign.py '
         '`validate_commission` requires the validation ids to be among the measured rows given and the '
         'credit scale given to the model to stay below the scale given to the validation.',
 'seen_in': (('jobs/hpc_campaign.py',
              '`validate_commission`: validation ids, validation slots by phase (planned, queued or running) '
              'and metric, and the two credit scales'),),
 'leads_to': (('jobs/lessons/hpc_campaign/validate_commission/a_commission_fixes_before_the_work_what_counts_and_what_forecasts_are_paid_against_and_holds_no_cap.py',
               'how this score becomes credit: the validation cases named beforehand, the rise over the '
               'starting model at its own scale, and the slots that pay each frozen forecast against a '
               'reference'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/log_score/a_job_still_waiting_is_a_lower_bound_and_a_forecast_is_of_what_remains.py',
               'the proper score each case is given, for a job that finished and for one that had only '
               'lasted so long'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'the whole path of the forecast this score judges'))}
