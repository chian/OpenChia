LESSON = {'topic': 'The wait notice of a launched search, as numbers',
 'use_when': 'a decision that must tell a model how long a launched job has been running against what was estimated, '
             'as facts and not as a deadline',
 'files': ('task.py',),
 'says': 'search_notice(facts, revised_remaining=None) gives {"seconds_since_launch", "estimated_seconds", '
         '"expected_remaining_seconds"}: the seconds since the launch as of the latest contact (the launch or the '
         'latest status request), the estimate recorded with the launch, and the estimate minus the elapsed time, '
         'not below zero, unless a status request came with a revised remaining time, which is the later fact and '
         'stands. Pass facts from search_facts. The result states what is known; nothing in it ends or cancels the '
         'search.'}
