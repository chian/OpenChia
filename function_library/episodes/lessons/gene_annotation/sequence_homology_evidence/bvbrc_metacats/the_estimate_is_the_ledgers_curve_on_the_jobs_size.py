LESSON = {'topic': "The job's expected seconds come from a ledger of earlier jobs of its kind, by a curve on the "
          "job's size; the launch records the expectation and the first status that shows the end records "
          "the service's own duration",
 'use_when': "an outside job's duration grows steeply with its size and must be estimated before launch from "
             'what earlier jobs of the same kind took, with each finished job teaching the next estimate',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'Each go the decision shows what the shared ledger has learned of this kind of job (one kind per '
         'service and application): how many were measured, their median, the duration curve they make with '
         'its seconds for this job, and the estimate the ledger gives. The curve is seconds = constant + '
         'scale x groups^3 x columns, from starting values of 10 s and those powers: the time is not linear '
         "in the job's size, and the constant holds the small end. The measured jobs, each weighted by its "
         'age, refit the constant, the scale and the powers once they hold at least four distinct sizes, and '
         "only the scale before that. A duration that ignores the job's size prices large jobs far too low. "
         'With no curve the estimate is the median of the measured jobs; with none at all, a first figure of '
         '120 s, since one has to start somewhere and the ledger improves as jobs finish. The model is told '
         "to state the ledger's figure and basis exactly; the estimate it states is recorded at the launch "
         "as the job's expectation, keyed by the job, with the job's size. The first status that shows the "
         "job ended resolves that row with the service's own measured duration (else the time to that "
         "status), which later estimates learn from. Each status check also takes the model's revised "
         'remaining seconds, which go into the wait notice the parent sees. The parent prices a commission '
         'of this Episode by the same curve at the size the commission plans: the cost of a step is a '
         'function of its own, kept apart from what the step can earn, and only the cost needs the size.',
 'leads_to': (('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               'how the curve is fitted from rows weighted by age, the scale first and all its numbers once '
               'enough sizes are measured, and when a line or a median is enough instead'),
              ('tools/lessons/bvbrc_job_child/ledger_estimate/ledger_estimate.py',
               'the one figure the model must state, its rounding and range, so that the figure shown is the '
               'figure the check requires'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'how much model a commitment of time needs, and how the parent prices a commission of this '
               'Episode by the same curve'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the whole path the estimate is the hinge of: shown before the launch, kept with it, resolved '
               'by the measured end and read by the next job'))}
