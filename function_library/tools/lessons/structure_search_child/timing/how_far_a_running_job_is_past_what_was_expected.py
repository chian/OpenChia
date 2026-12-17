LESSON = {'topic': 'How far a running job is past what was expected',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: giving a deciding model the elapsed time and how it stands against the '
             "prediction and the service's own estimate",
 'files': ('task.py',),
 'says': 'timing(facts, now) gives the seconds since the launch, the seconds predicted at launch with their basis, the '
         "service's estimate, and how far past each of those the job is (negative means the job is still before it; "
         'None where the figure is not held). It only states differences of figures held in the rows, and takes no '
         'decision. Use it where an Episode must decide whether to keep waiting, revise its expected remaining time, '
         "or look at a status: the answer to that stays the Episode's."}
