LESSON = {'topic': 'Reading the time as a recorded tool call',
 'use_when': 'a go weighs how much time is left, or a choice depends on the time now',
 'files': ('task.py', 'episode.py'),
 'says': 'now() returns the seconds since the epoch as a float. An Episode that weighs time binds now in its '
         'TOOLS and calls await tools["now"]() inside a go, rather than reading the clock directly. The call '
         'and its answer are then in the record like any tool call, so a go made again after a cut is '
         'answered with the reading the first attempt had and sees the same time it saw then. It is the '
         "Episode's own file that takes the difference between two readings.",
 'shows': 'from function_library.clock.clock import now\n'
          'first = now()\n'
          'assert isinstance(first, float)\n'
          'assert now() >= first',
 'runs': 'python',
 'leads_to': (('clock/lessons/clock/now/what_the_reading_is_for_and_what_it_is_not.py',
               'whether an Episode needs the clock at all: how long each go took is already measured by the '
               'runner and put on its record entry, so now is bound only when a choice inside a go turns on '
               'the time'),
              ('tools/lessons/structure_search_child/now_text/the_clock_text_the_job_records_use.py',
               'how a time that is written into a record is kept, as one UTC text that seconds_between '
               'subtracts, so it can be compared with the records of an earlier visit'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/what_each_go_is_shown.py',
               'an Episode whose choices turn on how long its job has run: the seconds since the launch are '
               "worked out from the decision's own recorded time and shown as facts, never as a deadline, by "
               'a summary that reads no clock'))}
