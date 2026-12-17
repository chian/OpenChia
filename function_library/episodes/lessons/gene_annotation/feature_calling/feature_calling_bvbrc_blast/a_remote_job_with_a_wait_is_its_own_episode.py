LESSON = {'topic': 'A job at a service that queues it is carried by an Episode of its own from estimate to graded '
          'result; a service that answers at once is a tool that blocks',
 'use_when': 'deciding whether one call to an outside service should be a tool the parent runs in a go or an '
             'Episode of its own that estimates, launches, checks and fetches, and what that Episode decides '
             'and what it leaves to its parent',
 'files': ('goal.py', 'task.py'),
 'says': 'One search at a remote service that queues it and answers later is carried by this Episode alone, '
         'in five defined actions: estimate, launch, monitor, extract and, after a failure, fix. The search '
         'call itself needs no iteration: it is an Episode so that the time of the job is managed apart from '
         "the parent's other work. The line is whether the service has a wait: a service that answers in the "
         'call should not be set up to be detached and monitored; it runs as a tool and blocks until it '
         'returns, and is never resumed. A service with a wait can hand off and then be monitored. The shape '
         'is not chosen from how long a job of the kind takes: the system learns that, so the same Episode '
         'serves a job that ends in seconds and one that runs for hours. It makes no choice of what to '
         "search: the sequence, the program, the database and the service are the parent's, which weighs one "
         'search against its other options; this Episode carries out the one it is given. Its set of '
         'programs (those that take nucleotide letters: blastn, blastx, tblastx) and of databases (the two '
         "genome sets' proteins, and the same sets' genes as DNA) is its own, stated in its task.py and "
         'handed to every library function that looks a database up, so that nothing in this Episode changes '
         'what another Episode that calls the same library sees: each is tuned on its own.',
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the whole path this Episode is one step of: how the parent offers the search, goes on with '
               'other work while it runs, holds its own stop until the job is collected, and how each '
               'measured job teaches the next estimate'),
              ('acquisition/lessons/api_bvbrc/BVBRCDataService/a_search_service_that_answers_at_once_is_one_fixed_path_prepared_whole_sent_as_saved_kept_as_it_came_and_never_asked_twice_for_the_same_page.py',
               'the other side of the line built out: a service that answers in the call, fetched as one '
               'fixed path with no job, no handle and nothing to wait for'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/the_state_of_the_job_offers_the_actions.py',
               'how the five actions are offered each go by the state of the job, and which values the model '
               'fills in each'),
              ('tools/lessons/bvbrc_job_child/JobApplication/JobApplication.py',
               'how a job at another application of the same service gets the same five actions by binding '
               'only its request, its preparation and the reading of its result'),
              ('episodes/lessons/gene_annotation/nest_a_narrower_loop_or_set_kinds_of_work_side_by_side.py',
               'the wider choice this line is one case of: when work stays a tool of the Episode that '
               'decides on it, becomes a child nested under it, or becomes a sister Episode under one '
               'parent'))}
