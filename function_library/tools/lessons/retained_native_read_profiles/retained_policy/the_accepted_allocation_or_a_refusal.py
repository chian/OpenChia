LESSON = {'topic': 'the_accepted_allocation_or_a_refusal',
 'use_when': 'getting a copy of the one accepted memory and scratch allocation after checking a recorded one equals '
             'it',
 'files': ('task.py',),
 'says': 'retained_policy(value) returns a fresh copy of the accepted policy when value equals it exactly and raises '
         'ValueError("unsupported_retained_native_policy") otherwise. Use it where a recorded allocation must be '
         'both checked and replaced by the accepted one, as the two functions that build the retained metadata and '
         'the control-group limits do; use retained_policy_matches where a plain yes or no is wanted.'}
