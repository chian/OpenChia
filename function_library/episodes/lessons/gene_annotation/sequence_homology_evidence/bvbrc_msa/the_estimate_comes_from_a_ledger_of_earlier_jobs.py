LESSON = {'topic': "Before a launch the job's seconds are estimated from a ledger of earlier jobs of the same kind, "
          "fitted against the job's size, and the measured end of each job goes back into that ledger",
 'use_when': "a job's duration must be known before it is launched, the system should learn how long such "
             "jobs take across all runs rather than be told, and the duration depends on the job's size",
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'The system learns how long jobs take from the jobs it has measured, and the model is told to state '
         'the learned figure rather than guess one. One ledger is shared by every run, and each launch '
         "writes one row under the job's kind (the Episode, the service and the application settings, here "
         "the alignment application with its aligner on protein) with the job's size facts known before it "
         'runs: sequences, residues and the longest sequence. The first status request that shows the job '
         "ended resolves the row with the service's own measured duration (or, when the service names none, "
         'the seconds to that status). Before the next launch the model is shown what the ledger learned '
         '(learned_durations): how many jobs of the kind were measured, their median and latest, a duration '
         'curve seconds = constant + scale x residues ** power (all three fitted once the ledger holds '
         'enough distinct sizes, only the scale before; each row weighted by its age, so old rows fade), its '
         "seconds for this job's planned size, and ledger_estimate: the curve's seconds when it exists, else "
         'the median, else a fixed first figure while nothing is measured. The estimate action states those '
         'seconds and their basis, and the instructions tell the model to state them exactly as the ledger '
         "gives them. Nothing in this Episode compares what the model states with the ledger's figure: the "
         "seconds it gives (within the schema's 1 to 604,800) and the basis it names are what is recorded. "
         'The duration is a different function from the credit and its forecast. The estimate is then the '
         "job's expectation on the ledger and is shown to the parent in the wait notice. Use this where a "
         "job's cost grows with its size and many runs will launch jobs of the kind; where a step answers at "
         'once there is nothing to estimate.',
 'leads_to': (('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               'how the curve is fitted and old jobs faded, what counts as a measured job, and when a median '
               'is enough'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'how much model a choice that spends time needs, and how the estimate is carried up and '
               'priced by the parent'),
              ('tools/lessons/bvbrc_msa_alignment/planned_size/what_it_does.py',
               "the job's size facts the ledger row records and the curve reads, worked out from the plan "
               'before the job runs'),
              ('tools/lessons/bvbrc_job_child/estimate_problems/estimate_problems.py',
               "the variation that holds the model to the ledger's figure: a check that names the one basis "
               'and the seconds to give when the estimate differs'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the path this estimate is the hinge of: what the parent is told to expect, when the job is '
               'due to be collected, and the measured duration that resolves the ledger row the next '
               'estimate reads'))}
