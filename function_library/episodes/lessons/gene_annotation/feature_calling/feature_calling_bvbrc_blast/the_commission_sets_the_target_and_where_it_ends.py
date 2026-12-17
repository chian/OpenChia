LESSON = {'topic': 'The commission says where the Episode ends (launched or extracted) and code sets the finite '
          'target from it and from the records passed back, so one Episode both parks a job and resumes it',
 'use_when': 'a parent should be able to start a long job and get the child back at once, or wait for its '
             "result, and later continue the same job, while the child's stop stays exact in every case",
 'files': ('messages/read_from_parent.py', 'credit.py', 'yield_estimator.py'),
 'says': 'The parent commissions one search with until: launched (estimate and launch, then end at once '
         'while the job runs on at the service) or extracted (follow the search to its graded result). The '
         'target is computed here, as the units still obtainable: the estimate and the launch unless a '
         'handoff is passed back, plus, for extracted, the graded result and the search known ended unless a '
         'passed-back status already shows the end. So a commission that parks has the target of two units '
         'and ends the moment the launch completes; a commission that resumes is given back, in custody, the '
         'handoff, status and closure records the earlier one returned, rebuilds the state of the search '
         'from them (launched or finished, where only monitor or extract is offered), is told not to '
         'estimate or launch, and ends the moment the result is graded; a commission that runs in one loop '
         'has all four. Because the target counts only what is obtainable and the credit counts only what '
         'the target counts, the controller stops exactly at the target with no further goes, and it raises '
         'if the credit ever passed it. The commission is controlled values and record references only, read '
         "in this one place: three positive finite units, a program and a database of the Episode's set that "
         'agree in letters, a resource (whether it is bound is checked when a launch names it), until, and '
         'the passed-back records. A wrong commission raises and the run fails, nothing repairs it; a '
         'resuming commission with until launched is wrong by its own terms, since a continuation follows '
         'the search to its result.',
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/commissioning_the_search_child.py',
               "the parent's side: how code builds this commission from its model's choice, which records it "
               'passes in custody, and how it reads the return'),
              ('tools/lessons/bvbrc_blast_search/check_commission/what_it_gives_and_when.py',
               'the check a parent makes before any child exists, including that an outstanding search can '
               'only be continued with the same program, database and resource'),
              ('tools/lessons/bvbrc_blast_search/resumed_rows/what_it_gives_and_when.py',
               'how the records passed back become unit rows that the state is walked over as if this '
               'Episode had estimated and launched the search itself'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/what_goes_up_densified_and_what_comes_back_to_resume.py',
               'which records the return hands up, closed under naming, so that a later commission can pass '
               'them back'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the whole path that parking and resuming serve: how the parent goes on with other work while '
               'the search runs, holds its own stop while it is out, and takes the continuation once the '
               'estimate has passed'))}
