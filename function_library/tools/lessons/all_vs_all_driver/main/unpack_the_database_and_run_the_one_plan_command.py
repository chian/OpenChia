LESSON = {'topic': 'The program a job runs to unpack a prepared database and run one planned command',
 'use_when': 'a job on a resource must run one search command against a database that was prepared earlier and handed '
             'over as a single archive, with nothing on the resource but the standard library and what was staged',
 'files': ('task.py',),
 'says': 'main(argv) is the entry of a small program started as python driver.py plan.json. The plan is a JSON file '
         'with two entries: archive, the name of a TAR staged beside it, and argv, the one command to run. It unpacks '
         'the archive into the job\'s own directory, using the standard library\'s "data" extraction filter, which '
         'refuses members that would land outside that directory or are special files, then runs the plan\'s command '
         'with no input and no shell, and returns that command\'s exit status. Its output is the command\'s own report '
         'file, written where the command was told to write it; the program writes and judges nothing else. It '
         'returns 2 when it is not given exactly one argument; a plan that is not valid JSON or lacks an entry, or an '
         'archive that cannot be unpacked, ends the program with an error instead. It uses only the standard library '
         'so that it runs with whatever Python the resource has: the staging tool sends the source of this file '
         'itself, beside the plan, the query set and the archive. Use it when the Episode\'s tool decides the command '
         'and builds the plan, and the resource only carries it out; the decision of what to run and the reading of '
         'its report stay with the tool and the Episode. Nothing in it is a number an Episode would choose: it has '
         'no time limit or retry, so how long the job may run and whether to run it again belong to the job that '
         'starts it.'}
