LESSON = {'topic': 'checking_a_run_plan_before_any_run',
 'use_when': 'refusing a plan for running one external command before anything is copied or started, when its '
             'allocation, its operands or its attempt folder are not as required',
 'files': ('task.py',),
 'says': 'validate_preparation_plan(value) checks a plan for one run of a selected preparation command and returns a '
         'copy of it; it executes nothing. The plan must have exactly a version, an identity, the requested job, an '
         'attempt directory and a policy of exactly a memory bound and a scratch bound, both positive whole numbers; '
         'the identity must match the request, and the job must compile to a command. It raises, naming the reason, '
         'when an operand file or the program itself lies inside the attempt directory: the attempt folder is to '
         'hold only what the run copies in and makes, so a supplied file inside it could be changed by the run '
         'itself. Use it first, as the launcher does when it prepares a run, so a plan that cannot be carried out '
         'fails before any byte is staged. It leaves the choice of which command to run, and of the allocation, to '
         'whoever writes the plan.'}
