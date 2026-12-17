LESSON = {'topic': 'How long a job will take is learned, not set: one ledger row per launch across every run, '
          "resolved with the service's own measured duration, read back as a short trend and a curve against "
          "the job's size",
 'use_when': 'an Episode launches jobs whose duration varies and is not known in advance, and the estimate '
             'shown before a launch should improve as more jobs of the same kind are measured, in this run '
             'and in all earlier runs',
 'files': ('task.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': 'No one sets how long a job takes: the system learns it. A ledger that outlasts every run holds one '
         'row per launch, written by the launch just before submission with the estimate, its basis and the '
         "job's facts (service, program, database, query length), under a kind made of the service, database "
         "and program. The first status that shows the job ended resolves that row with the service's own "
         'duration (its completion time less its submission time), keeping beside it the seconds to that '
         'status, which depend on when it was asked. A revised remaining time given at a status request '
         "stays in that unit's outcome, and an estimate made again writes nothing, so the ledger holds one "
         'expectation per launch. Each decision is shown, for every program and database the Episode offers, '
         'what the ledger has learned (learned_statistics): how many jobs were measured, their typical and '
         'latest seconds, the curve of seconds against query length they make, with its seconds for this '
         "query, and the ledger's estimate: the curve's figure when there is a curve, else the median of the "
         'measured jobs, else a fixed first figure of 120 seconds when none was measured. The curve starts '
         'from seconds = 10 + scale x length and fits only the scale until the measured jobs have enough '
         'distinct lengths to fit every number, rows weighted by their age. The model is told to state the '
         "estimate and its basis exactly as the ledger gives them; this folder's check does not refuse "
         "another figure within the schema's range. At each status request the model gives its revised "
         'seconds still expected, and the seconds since the launch and how far past the estimate the job is '
         'are shown as facts. The parent receives the estimated and observed seconds and their difference. '
         'This answers jobs whose time is not known in advance: the system is built to learn how long things '
         'take, and the ledger, across all runs, makes the estimate more accurate as time goes on. The first '
         'figure is where that learning starts; the first measured job of a kind replaces it.',
 'leads_to': (('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               'how the curve is fitted from the ledger rows, how old jobs fade, what counts as a measured '
               'duration, and when a line or a median is enough instead'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'how much model a commitment of time needs, from a median to this curve to a full regression, '
               "and how the estimate this Episode hands up reaches the parent's choice of when to collect "
               'the job and its stop'))}
