LESSON = {'topic': 'Seconds between two recorded times',
 'use_when': 'measuring how long a job has run or how long since the last contact from two stored time texts',
 'files': ('task.py',),
 'says': 'seconds_between(earlier, later) gives the seconds from one ISO 8601 text to another (later minus earlier; '
         'negative if they are given the wrong way round). It is how the launch time and a check time become the '
         'observed seconds of a job, and how the spacing since the last contact is found. It reads only the texts it '
         'is given, so it gives the same answer on a later visit as on the first.'}
