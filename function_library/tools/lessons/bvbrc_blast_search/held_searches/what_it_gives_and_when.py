LESSON = {'topic': 'The searches a parent holds, and which are still outstanding',
 'use_when': 'a parent Episode that commissions long jobs and must decide whether a new commission should continue a '
             'job that is still running or not yet fetched',
 'files': ('task.py',),
 'says': 'held_searches(reader, sequences, searched_types=("input",)) gives one row for each handoff of a service '
         'job of this module: its request, its query, the latest state a check showed ("submitted" before any), '
         'whether it is graded, whether it is outstanding (no closure held and not shown failed or lost), whether it '
         'is known to have ended, when it was launched, the estimate recorded with it and the seconds known since '
         'launch. check_commission reads these rows: an outstanding search of a query is continued, not submitted '
         'again. By default only searches of input records are found; pass the record types of derived sequences '
         '(translations, extracted stretches) for a parent that searches those too.'}
