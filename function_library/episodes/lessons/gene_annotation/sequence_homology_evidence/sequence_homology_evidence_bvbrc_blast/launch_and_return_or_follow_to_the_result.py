LESSON = {'topic': 'The parent says where a commission ends: launched (estimate, launch, return at once with a wait '
          'notice) or extracted (follow the job to its graded result); a later commission continues a '
          'running job from the records passed back and submits nothing',
 'use_when': 'a job at an outside service waits in a queue or runs for minutes or hours, and the parent '
             'should be able to start it, go on with other work and come back for it later, rather than be '
             'held until it ends',
 'files': ('messages/read_from_parent.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py',
           'task.py'),
 'says': 'The job is a child of its own because following a job that waits is iteration to control '
         '(estimating, status requests again and again, a fix and a relaunch, each go chosen from what the '
         "earlier ones brought), and the time it waits is the parent's to spend on other work: a service "
         'that answers at once should be a tool that runs and blocks until it returns, and only a service '
         "that has a wait is handed off and then monitored. The commission's until says where this "
         'commission ends. With launched the child estimates and launches, and its target is reached the '
         'moment the launch completes: it returns at once, the job keeps running at the service, and what '
         'goes up is a wait notice (parked, the seconds since the launch, the seconds estimated, the seconds '
         'still expected: the estimate less the seconds since the launch, not below zero, or the later '
         'revised figure a status request came with), so the parent can choose what to do next: wait, send '
         'off another tool, or carry the notice further up. With extracted the child follows the job to its '
         'graded result, and that is also how a running job is continued: the parent commissions the same '
         'query, program, database and resource again with until extracted and passes back, in custody, the '
         'handoff, status and closure records the child returned, with whether a status already shows the '
         'end. The child rebuilds its state from those records (the estimate recorded with the launch, the '
         'launch, and the state the latest status shows), so it starts launched or finished, offers only '
         'monitor or extract, and submits nothing; its target leaves out what the passed-back records '
         'already hold, so a continuation earns only what is new. until launched with a passed-back handoff '
         'is refused (read_from_parent raises): a continuation follows the job to its result. The child '
         'holds the handoff and hands it up so that whoever holds it knows the job is still to be waited '
         "for. Which until to give is the parent's choice; this Episode only carries either one out. The "
         'timing is shown to the model as facts (seconds since the launch, how far past the estimate), never '
         'as a deadline, and there is no cancel: a job far past its estimate may still finish.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               "the parent's side: how it goes on with other work while the job is parked, why it does not "
               'stop while one is, and when the system takes the resume'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               "the whole path of a slow job in order, from the parent's decision through the hold on its "
               'stop to the measured duration that teaches the next estimate'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'how the handoff, status and closure rows that carry the job are read, counted once and '
               'passed on with everything they name'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'the line between a tool called in one go and a child Episode, and why a service that answers '
               'in the call is run as a tool instead'))}
