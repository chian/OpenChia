LESSON = {'topic': 'A job that has not finished is a lower bound, never a duration: forecast the time remaining given '
          'the time already lasted, and score a still-running job by the chance of lasting that long',
 'use_when': 'forecasting or scoring a wait or a run that may already have lasted some time, or learning '
             'from jobs some of which have not ended, so that unfinished jobs neither vanish nor pass as '
             'finished',
 'files': ('yield_estimator.py', 'task.py'),
 'says': 'A time is a lognormal: log(1 + seconds) is normal with mean mu and spread sigma. `distribution` '
         'adds `elapsed`, the seconds the job has already lasted, and refuses a value that is not finite, a '
         'non-positive sigma or a negative elapsed. Everything read from it is about the seconds remaining '
         'from now, conditioned on having lasted that long: `probability_within(value, seconds)` is the '
         'chance it ends within that many more seconds (0 for zero or fewer seconds), `quantile` the '
         'remaining seconds at a probability, found by bisecting the conditional survival (the upper end is '
         'doubled until it passes the target, up to 1e12, and halved 64 times), and `summary` the 10th, 50th '
         'and 90th percentiles of what remains. So a job that has queued for a long time is forecast by how '
         'much longer such a job is likely to take, not by its first estimate.\n'
         '`log_score(value, observed, censored)` is the proper score of the seconds that remained at issue '
         'time: the log density of the measured remainder when the job finished, and the log of the chance '
         'that it lasts at least that long when it had only reached that point (censored). A score is '
         'proper, so the honest distribution gets the best expected score; this is what `quality` averages, '
         'and it is why a job still waiting can be scored at all. In training the same censoring enters '
         '`fit` as a truncated-normal update, and the shared record marks each phase finished or lower '
         'bound, so that an unfinished job tells the model that the time is at least this long and never '
         'that it was this long.\n'
         '`log_survival` is the log of the chance a standard normal exceeds z: below z = 8 from the '
         "complementary error function floored at 1e-300, above it by Mills' expansion, which avoids "
         'underflow when conditioning on a very long wait. The 8, the floor, the cap and the 64 halvings are '
         'numerical limits of the calculation; no decision of an Episode turns on them.',
 'with': ('log_survival', 'distribution', 'probability_within', 'quantile', 'summary'),
 'seen_in': (('jobs/sequence_homology_evidence_hpc_resource_prediction.py',
              '`pbs_resource_metrics` marks cpu and memory read from a running job as lower bounds, and '
              '`resource_summary` reads memory fit from the conditional distribution'),
             ('jobs/hpc_monitoring.py',
              '`choose_schedule` reads `probability_within` and `quantile` of the phase the job is in')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_hpc_prediction/fit/a_job_forecast_learns_from_a_stated_prior_and_measurements_that_say_what_they_are.py',
               'how the same lower bound enters training, as a truncated-normal update, so an unfinished job '
               'raises the forecast without being given an end'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/quality/the_goodness_of_a_forecast_is_its_mean_proper_score_on_cases_set_aside.py',
               'where these scores are averaged over measured cases set aside to say how good a forecast is'),
              ('jobs/lessons/hpc_monitoring/choose_schedule/when_to_look_again_is_chosen_by_what_a_look_is_worth_and_the_episode_is_parked_between_looks.py',
               'how the chance of ending within a wait and the percentiles of what remains choose when to '
               'look at a job again'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'the whole path of the forecast these distributions belong to'))}
