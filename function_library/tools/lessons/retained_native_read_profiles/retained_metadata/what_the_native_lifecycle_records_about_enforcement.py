LESSON = {'topic': 'what_the_native_lifecycle_records_about_enforcement',
 'use_when': 'writing into a retained run record how its memory, scratch and process limits were enforced, so a '
             'reader knows which limits were real',
 'files': ('task.py',),
 'says': 'retained_metadata(value) returns, for an accepted policy, the lifecycle name "durable_systemd_native_job", '
         'the policy, and a statement of how each limit was enforced: memory by a cgroup memory maximum, swap set to '
         'zero, scratch by monitoring allocated bytes in view (with possible overshoot, since it is checked between '
         'steps and not by the system), each file capped at the scratch size by a hard file-size limit, the process '
         'tree held in one control group, and no filesystem sandbox. It raises for any policy but the accepted one. '
         'The statement is part of what a record says honestly about itself: the scratch bound can be passed for a '
         'moment before it is noticed and the filesystem is not confined, and a reader should not assume more.'}
