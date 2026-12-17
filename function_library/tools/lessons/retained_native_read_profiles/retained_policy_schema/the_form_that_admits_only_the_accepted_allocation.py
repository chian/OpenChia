LESSON = {'topic': 'the_form_that_admits_only_the_accepted_allocation',
 'use_when': 'putting into a form a rule that the allocation in a plan must be exactly the accepted one and nothing '
             'else',
 'files': ('task.py',),
 'says': 'retained_policy_schema() returns a form (a JSON-schema-style record) for the policy field of a run plan: '
         'an object with exactly the memory and scratch bounds, each required to equal its accepted value, and no '
         "other field. It is the same rule retained_policy_matches checks, kept as a form so that a plan's shape and "
         'its allocation are checked together; put it in the form of every plan whose runs are to be recorded under '
         'this allocation.'}
