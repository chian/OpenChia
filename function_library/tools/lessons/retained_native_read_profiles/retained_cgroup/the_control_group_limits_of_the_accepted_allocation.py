LESSON = {'topic': 'the_control_group_limits_of_the_accepted_allocation',
 'use_when': 'getting the control-group limits that carry out the accepted memory allocation of a native job',
 'files': ('task.py',),
 'says': 'retained_cgroup(value) returns, for the accepted policy, the memory maximum equal to its memory bound, a '
         'swap maximum of 0, the kill mode "control-group" (the whole process tree is stopped together) and the '
         'out-of-memory policy "kill". It raises for any other policy. These are the settings a job launcher '
         'applies; swap is zero so that a job cannot exceed its memory by swapping, which would hide the overrun '
         'from the bound.'}
