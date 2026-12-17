LESSON = {'topic': 'The duration of a job is estimated before launch from a ledger of earlier jobs of the same kind, '
          "resolved with the service's own measured duration, and revised at each status request after a "
          'wait the model chooses',
 'use_when': 'an Episode launches jobs whose run time is not known and should be learned across runs, and '
             'checks on them at a service that limits how often it may be asked',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': "A kind of job is the service, the database and the program. Its estimate is the ledger's: the "
         'curve of seconds against the length of the searched sequence that its measured jobs make (declared '
         'as 10 seconds plus a scale times the length; the scale alone is fitted until the jobs cover enough '
         'lengths to fit all three numbers, each job weighted by its age), else the median of the measured '
         'jobs, else a fixed first figure of 120 seconds, which the first measured job replaces: the system '
         'starts somewhere and learns. The model is shown that figure and its basis for every kind and is '
         'told to state them as given. The ledger gets one expectation per launch, written just before the '
         'submission, so an estimate revised or made when no launch follows leaves no row. The first status '
         "that shows the job ended resolves the row with the service's own duration, from its submission to "
         'its completion time; the seconds from the launch to that observation are kept beside it and are '
         'not the duration, since they depend on when the Episode asked. A failed submission resolves the '
         'row with that outcome. A monitor waits the seconds the model chose, at most 1,800, then makes one '
         "status request. The model is shown the fewest seconds the service's spacing between requests still "
         'needs (plus a second of margin, rounded up) and told to wait at least that; code does not hold the '
         'wait to it, and a request the service refuses as too soon is recorded as the one failure that can '
         'be retried, the search staying launched. With the request the model gives the seconds it still '
         'expects, kept with that unit while the job has not ended, and the latest such figure is the '
         'expected remaining time of a wait notice. The wait is a step the model sizes, never a deadline on '
         'the job.',
 'leads_to': (('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               'how the curve is fitted (the scale alone until the jobs cover enough lengths, then every '
               'number, old jobs fading) and when a median, a straight line or an exact class of runs fits '
               'better'),
              ('jobs/lessons/job_wait/wait_for_job/waiting_on_a_job_one_read_by_time_or_by_its_exit_event.py',
               "the other design of the wait, where code waits exactly the service's spacing and the model "
               "only revises the time it still expects, and a wait that wakes on the job's exit event"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'how much of a time model a commitment needs, from a median to a full regression for a queued '
               'machine, and how the parent prices a search and decides when to collect it from this '
               'estimate'))}
