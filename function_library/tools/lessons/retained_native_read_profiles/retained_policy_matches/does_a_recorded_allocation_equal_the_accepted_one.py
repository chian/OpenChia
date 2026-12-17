LESSON = {'topic': 'does_a_recorded_allocation_equal_the_accepted_one',
 'use_when': 'asking whether a recorded memory and scratch allocation is exactly the one the library accepts, as a '
             'yes or no that never raises',
 'files': ('task.py',),
 'says': 'retained_policy_matches(value) returns True only when value is a dict whose canonical encoding (sorted '
         'keys, no NaN, no spaces) is exactly that of the one accepted policy, a memory bound taken from the '
         'environment bounds and a scratch bound of 4294967296 bytes; anything else, including values that cannot be '
         'encoded, gives False. It is the form to use inside a validator that must say "refused" in its own words. '
         'The scratch figure is the allowance recorded with each of these executions and the memory figure follows '
         "the launcher's bound, so a record made under another allocation is not read as if it were made under this "
         'one.'}
