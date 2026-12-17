LESSON = {'topic': 'Running slow work: a job at a service that queues it is carried by a child Episode of its own, '
          'estimated from the jobs measured so far before it is launched, launched and left while the parent '
          "does other work, held against the parent's stop until it is collected, graded in the go that "
          'fetches it, and its measured duration teaches the next estimate',
 'use_when': 'some steps of a task are jobs at an outside service that wait in a queue and run for minutes '
             'or hours while other steps answer at once; deciding which steps become a child Episode and '
             'which stay a tool of the parent, how the parent can start a slow job, go on with other work '
             'and come back for it, what keeps the parent from ending with a job still out, how the result '
             'comes to count, and how the time a job takes is estimated before it is launched and learned '
             'from every job that ends',
 'files': ('task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/msg_to_child.py',
           'messages/read_from_child.py',
           'messages/read_from_parent.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py'),
 'says': 'The point. A step that is a job at a service with a wait is given to a child Episode that carries '
         "that one job from estimate to graded result, so that the job's time is managed apart from the "
         "parent's other work; the job needs no iteration of its own, the child exists to allocate time and "
         'resources. A step that answers in the call, or a quick local run, is a tool of the parent that '
         'runs, is graded and is kept inside one go, and blocks until it returns. The estimate is the hinge '
         'of the whole path: made before the launch from what earlier jobs of the kind measured, it is what '
         'the parent is told to expect, what says when the job is due to be collected, and it is written on '
         "the ledger row that the job's measured duration later resolves, the row the next estimate is read "
         'from. No one sets how long a job takes beyond a first figure for a kind never measured: the system '
         'learns it from every job that ends, so the estimate grows more accurate as time goes on.\n'
         'The path, in the order it runs.\n'
         "1. The decision (the parent's task.py). The parent offers only what can run now. A commission of "
         'the job child names the job (here the searched sequence, program, database and service) and until: '
         'launched (the child estimates, launches and returns at once; the job keeps running at the service) '
         "or extracted (the child follows the job to its graded result). Which one is the parent's choice: a "
         'waiting notice comes back with about how long to expect, so the parent can wait, send off another '
         'tool, or carry the notice further up. While a job of a sequence runs, the only offer for that '
         "sequence is the job's own commission again with until extracted, which continues it and sends "
         'nothing new. The decision is shown, for each job out, the seconds since its launch and the seconds '
         'still expected (the estimate recorded with the launch less those seconds, not below zero), as '
         "facts and never as a deadline, and each action's forecast against its expected seconds: a forecast "
         'helps a decider whose choice commits a large amount of time. That is all the decision needs of a '
         'job: what job it is (sequence, program, database, service), its state, whether it is out and '
         'whether it is graded, its estimate, the two times, and its handoff record by reference.\n'
         "2. The child carries the job. Each go the state, walked by code from the child's own units, offers "
         'only the actions it allows: estimate; estimate again or launch; monitor; extract; fix after a '
         'failure. A launch is offered only once an estimate is held, so an expectation of every job exists '
         "before it starts. The model is shown what the ledger of earlier jobs has learned of the job's kind "
         "(how many were measured, their typical and latest seconds, the curve of seconds against the job's "
         "size with its figure for this job, and the ledger's estimate) and is told to state that estimate "
         "and its basis. The launch writes that expectation on the ledger, one row per launch with the job's "
         'size, just before the submission. A monitor is a wait and then one status request, with the '
         "model's revised seconds still expected. Extract fetches the result and grades it in the same go. "
         "The child's credit counts milestones of this commission, each once (an estimate held, the job "
         'launched, the job known ended, the graded result), and its target is read from until, so its '
         'completion controller ends it the moment the launch completes under launched, or at the graded '
         'result under extracted. When the job keeps running, goes that earn nothing wind the child down and '
         'it returns the job parked.\n'
         '3. Up to the parent, dense. The child returns its credit and a finding of controlled facts: the '
         "job's state, parked or not, the seconds since the launch and still expected, the estimated and "
         "observed seconds, the last failure code, and, once graded, the result's counts and features; never "
         'the result itself. Its records come by reference, by kind (handoff, status, closure, graded), each '
         'list closed under naming, so the parent holds everything the rows name and can pass them back. The '
         "parent's summary marks that commission parked and reads the jobs it holds from the job rows: which "
         'are out, when each was launched, the estimate kept with it.\n'
         '4. What holds the parent. A commission that came back parked is pending: its rise and its seconds '
         "measure nothing of the job yet, so the parent's forecast learns from neither, and the commission "
         'that continues the job is the observation. While a job is out the parent owes its return '
         '(resume_action), and its forecast controller does not stop, whatever the forecasts: work it '
         'started must be finished. Once the job is due (the seconds since the launch have reached the '
         'estimate) its continuation is the only action offered and the system takes it without asking the '
         'model; before then the model may take other work worth its cost, and when none is worth it the '
         'continuation is taken where the parent would have stopped. The earliest launched is taken first, '
         'which only orders work already started.\n'
         "5. Coming back. The continuation is the job's own commission again with until extracted. The "
         "parent's code passes back, in custody, the job's handoff, status and closure records and whether a "
         'status already showed the end. The child rebuilds its state from them (the estimate and launch '
         'they record, the latest status), starts at monitor or extract, submits nothing, and its target '
         'holds only what is still new, so nothing is earned twice; a continuation commissioned with until '
         'launched is refused.\n'
         '6. Graded on extraction. The go that fetches the result grades it and keeps what it bears on (here '
         "the claims a search's hits make), and the parent's credit reads those graded records with no model "
         "step between: the result counts on the go it arrives, and whether grading runs is no one's "
         'choice.\n'
         '7. The measured duration teaches the next estimate. The first status that shows the job ended '
         "resolves its ledger row with the service's own duration (its submission to its completion), "
         'keeping beside it the seconds to that status, which depend on when it was asked; a failed '
         'submission resolves the row with that outcome. The next estimate of the kind reads the resolved '
         "rows of this run and of earlier runs: the curve of seconds on the job's size that the measured "
         "jobs make, each weighing less with its age (only the curve's scale is fitted until the jobs cover "
         'enough sizes to fit all its numbers), else, when no measured job gives the curve a scale, their '
         'median, else a first figure the first measured job replaces. The parent prices the commission from '
         'measurements on its own side: the expected seconds of a step are the measured seconds of earlier '
         "commissions of that action that were not pending, or, where a job's time grows steeply with its "
         'size, a formula on the size fitted to the measured jobs, at the size the commission plans; and '
         'they are kept apart from what the step can earn.\n'
         'When the other choice is right. A service that answers in the call has no wait to manage: it is '
         'not handed off and monitored but run as a tool that blocks, and is never resumed. Quick local runs '
         'stay tools of the parent. A child that exists for iteration rather than for time (a chain of local '
         'steps whose tuning the child chooses) waits for and closes its own local jobs inside its units, '
         'returns only graded records, and leaves its parent owing nothing. until extracted is the choice '
         "when nothing else is worth doing while the job runs; launched when other work is. The parent's "
         'hold is unconditional because work it started must be finished, and what is out is a job already '
         'running at a service; where the unfinished work is a step code makes on the very next go (a '
         'written report not yet handed in), the stop is held only while that step could add more than a go '
         'is worth. The same hold repeats one level up: a parent that launches a whole child Episode in '
         'flight on one item and goes on cannot stop while one is in flight, owes a return to a child that '
         'reports a job still out, and treats that commission as pending; a child that leaves no job running '
         'is commissioned and waited on.\n'
         'Fixed numbers. The path adds none of its own: due compares the estimate recorded at the launch '
         'with the seconds since it, and the earliest-launched order only sequences work already started. '
         "The first figure of an unmeasured kind, the range of a wait, the child's stop cost and the "
         "parent's price of a second are settings, taught with the pieces that hold them.",
 'seen_in': [('episodes/gene_annotation/feature_calling/task.py',
              'the decision: search_options offers a new search with until launched or extracted, or only '
              'the continuation of a search left running; searches_view shows seconds since launch and still '
              'expected; resume_action owes the continuation and marks it due; resume_commission is the same '
              'commission with until extracted; the quick tools (Prodigal, cmscan) run, grade and keep '
              'inside one go'),
             ('episodes/gene_annotation/feature_calling/messages/msg_to_child.py',
              'the commission: controlled values only; _continued passes back the handoff, status and '
              'closure records in custody with known_ended when the search is still running'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/read_from_parent.py',
              'the target read from until (estimate and launch; the end and the graded result under '
              'extracted, less what the passed-back records hold); a continuation with until launched '
              'raises'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              "output_schema offers only the actions the job's state allows, launch only with an estimate "
              'held; decide shows learned_durations, timing and the minimum wait; extract fetches, grades '
              'and keeps the claims in one go'),
             ('tools/bvbrc_blast_search.py',
              "learned_statistics reads the ledger of the job's kind; launch_search writes the one "
              'expectation per launch just before the submission; monitor_search resolves it with the '
              "service's own duration at the first status that shows the end; fetch_and_grade_search grades "
              'in the fetching go; held_searches, search_notice and resumed_rows are what the parent and a '
              'continuation read the job from'),
             ('tools/bvbrc_job_child.py',
              'the same path for any application of the service: ledger_estimate (curve, else median, else '
              'the first figure), launch_job, monitor_job, job_notice, read_common (the target from until), '
              'bounded_credit and completion_controller'),
             ('jobs/duration_trend.py',
              'duration_trend: how many jobs of a kind were measured, their band and the latest, the short '
              'trend an estimate is read from'),
             ('jobs/duration_curve.py',
              "the curve of seconds on the job's size that the measured jobs fit, each weighted by its age"),
             ('jobs/job_wait.py',
              'wait_for_job: a monitor is a timed wait and then one status request, never a block on the '
              'job'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/credit.py',
              'four milestones of this commission, each once and only where the target holds it; a status '
              'still running earns nothing'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/yield_estimator.py',
              "the completion controller at the commission's target: it stops at once at the launch under "
              'launched, and winds down a job that keeps running'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/internal_summary.py',
              'the wait notice from the latest status, the state rebuilt from passed-back rows, and the '
              'record lists closed under naming'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/final_to_parent.py',
              'what goes up: state, parked, seconds since launch and still expected, estimated and observed '
              'seconds, the failure code and the graded counts; records only by reference'),
             ('jobs/job_records.py',
              'job_rows and returned_with_names: the job is read from the rows an Episode holds, and what a '
              'child returns carries everything it names'),
             ('episodes/gene_annotation/feature_calling/messages/read_from_child.py',
              'what the parent takes: the credit, the finding and the references by kind'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              "the unit marked parked from the child's finding; the searches read from the job rows "
              '(outstanding, launch time, estimate); the job rows returned up so a later commission holds '
              'them'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'outcome_pending keeps a parked commission out of the forecast; max_potential keeps a running '
              "search's continuation priced until its result is graded, and best_arguments names that "
              'continuation as the commission the price stands for; the credit reads the graded sheets with '
              'no model step'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'the forecast controller prices a commission by the measured seconds of earlier ones (no job '
              'kinds named)'),
             ('yield_estimators/yield_control.py',
              "the forecast controller's rules: a pending unit gives its kind no share, gain or seconds; "
              'must_continue holds the stop while a return is owed; expected_seconds_from_history prices a '
              'step'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'the same hold over three job children: parked_jobs, resume_action and resume_commission, and '
              'what the model is told of a parked job'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              '_continues: a commission that continues a running job is given until extracted by code, not '
              "asked; _continued passes the job's records back"),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'outcome_pending for the three job children, and situations that state the planned size of an '
              'alignment or a report job'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'expected_seconds: an alignment and a report job are priced at the size the commission plans, '
              'from the measured jobs'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_m*/task.py',
              'the job children built on the shared path; here the wait before a status request is the '
              "service's minimum, made by code"),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/task.py',
              'the third job child of that head, the search child built again on the search functions; here '
              "too the wait before a status request is the service's minimum, made by code"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              "the jobs still waiting and the count of handoffs out, as the parent's parent is told them"),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/final_to_parent.py',
              'the other choice: a child that waits for and closes its own local jobs inside its units and '
              'returns only graded records'),
             ('episodes/gene_annotation/task.py',
              'one level up: IN_FLIGHT_SLOTS launches a head on one item and goes on; resume_action owes a '
              'return to a head that reports a job out'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'OUTSTANDING_JOBS: how many jobs a head left running is read from its own finding (the count '
              'of handoffs out), which is what the hold one level up turns on'),
             ('episodes/gene_annotation/credit.py',
              'outcome_pending one level up: a commission of a head that left a job running measures nothing '
              'yet'),
             ('episodes/answer_question/yield_estimator.py',
              'the priced hold: unhanded and fit hold the stop only while handing in a written report could '
              'add more than a go is worth, since code makes that step on the next go')],
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/the_commission_sets_the_target_and_where_it_ends.py',
               'Steps 1 and 5 seen from the child: how until and the records passed back set the finite '
               'target, so a commission parks at the launch and a continuation ends at the graded result.'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/durations_learned_by_kind_and_waits_set_by_the_model.py',
               'Step 7 in the child: what a kind of job is, the curve, median and first figure of its '
               "estimate, and how the model sizes each wait against the service's spacing."),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/what_goes_up_densified_and_what_comes_back_to_resume.py',
               'Step 3 in full: every field of the finding that goes up, and how a hit never asked about is '
               'kept apart from one asked and missing.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               "Step 4 in the forecast controller's own rules: must_continue, the continuation taken when "
               'due or where the Episode would have stopped, and a pending unit teaching nothing.'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'How a job left running is known only by the rows held and passed on closed under naming, and '
               'which jobs a parent should count as owed a return.'))}
