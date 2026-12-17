LESSON = {'topic': 'A chosen portfolio is frozen into one hashed plan that is launched once, and what is known of the '
          "job in flight is read back from the scheduler and from the status the plan's own runner "
          'publishes; progress the work writes is believed only when bound to this plan and the unit now '
          'running',
 'use_when': 'turning the alternative an Episode chose into a job launched once on a shared cluster, with '
             'every byte it depends on fixed and hashed and the launching Episode free to choose its own '
             'scripts; then coming back to that job with facts about it (how long it queued and has run, how '
             'much is done, memory used, allocation time left) that no model can make up',
 'files': ('task.py', 'credit.py'),
 'with': ('telemetry', 'bind_progress', 'incorporate_progress'),
 'says': 'The point. What is chosen is frozen at one point and named by its content; what is learned of it '
         "afterwards is read only from the scheduler and from files the frozen plan's own runner writes, "
         'each reading tied to its time. So a repeat of a launch finds the original instead of making a '
         'second, and a forecast of the job is moved only by real readings, never by a statement of a model. '
         'The path has three steps, and their files are written for each other: the plan writes what the '
         'runner checks, the runner writes what telemetry reads.\n'
         '\n'
         "1. Freezing: build_plan(commission, candidate, configuration, owner, ordinal). The plan's identity "
         'is the digest of the owner, the candidate and the ordinal, so the same choice always names the '
         'same plan and the same workspace (<workspace>/hpc/<plan_id>). The placeholder '
         '{allocation_workspace} is replaced by that workspace in the units, the files and the preparation. '
         'The manifest (plan id, workspace, wall seconds, result size limit, units) is hashed, and the hash '
         "is handed to the runner as an argument. The files staged are the runner's own text, the manifest "
         "and the candidate's files, each with its SHA-256. What goes to the launching Episode is one closed "
         'assignment, named by the plan id: the command that runs the runner on the manifest and its hash, '
         'the workspace, the account, the queue and the scheduler resources (node count, the walltime '
         'written HH:MM:SS from wall_seconds, and any resources the configuration requires), allowed on this '
         'one resource and kind only. Its one fact of progress is that the job was handed to the scheduler '
         "('handoff', a requested_job_handoff predicate, credit 1, the only requirement, so it sets the "
         "scale of the launching Episode's credit and no choice turns on it). Whether the work was useful is "
         "not part of it: that stays with the commission's predicates and the frozen manifest. The supplied "
         'files and preparation are reference inputs, not a required recipe; the launching Episode chooses '
         'the scripts and the environment, and the handoff is its endpoint.\n'
         '\n'
         '2. Running: jobs/hpc/hpc_allocation.py, a standalone file staged into the allocation, which is why '
         'it carries its own canonical and digest and imports nothing of the library. It refuses to run '
         'outside a real scheduler allocation (no local fallback), refuses a manifest whose hash is not the '
         'one it was given, refuses a workspace outside the one project folder written into it (a designer '
         'who copies it writes their own), and takes an exclusive lock; if its status file already exists it '
         'refuses to start again, so an allocation started once is never started twice and an interrupted '
         'unit is never repeated on restart. It runs the units one after another, each in a fresh directory '
         'of its own with its temporary and cache paths inside it, its own stdout and stderr, and '
         "HPC_PLAN_ID, HPC_UNIT_ID and HPC_UNIT_DIRECTORY in its environment; a unit's intent reaches disk "
         'before its command can begin. It waits for each command with no timer; exit 0 is complete, '
         "anything else failed. A unit's result is only the result.json in its own directory: if present and "
         "within the size limit its path, its size in bytes and its hash go into the unit's receipt, and the "
         'file stays where the unit wrote it (a result written elsewhere does not count). The status file '
         '(started_at, updated_at, state, units with their state, current_unit_id) is republished after each '
         'change, each write made whole on disk before it replaces the old one, so a reader never sees half '
         'a file. The owning Episode may reorder the units not yet begun, at a unit boundary, through a '
         'control file carrying the same manifest hash; the new order may hold only manifest units and must '
         'keep every unit not yet begun, so work is reordered but never added or dropped, which keeps the '
         "forecast's work intact; changing the workload needs a new plan. When the order is used up the "
         'runner exits rather than hold an idle allocation, so a plan should carry enough worthwhile work to '
         'use what it asks for.\n'
         '\n'
         '3. Reading back: telemetry(observation, allocation, candidate) turns one status reading of the job '
         "(the scheduler's fields with the job's state, from hpc_remote.job_status) and, when there is one, "
         "the runner's status into one record: the state ('submitted' read as queued, 'completed' as "
         "complete), the scheduler's phase letter, queued and started times, the queue time so far, the time "
         "run, the allocation time left (the requested wall seconds less the time since the scheduler's "
         "start, never below 0), memory and CPU used and the memory limit. From the runner's status: the "
         "units complete or failed, the completed fraction by the caller's effort (a failed unit counts as "
         "done), the unit now running, the time of the runner's last write, and the work time counted from "
         "the runner's own start, which replaces the scheduler's, while the allocation time left is still "
         "counted from the scheduler's start. Memory used, CPU used and the memory limit that cannot be read "
         'stay None, never zero; the queue and work times are 0 until the scheduler gives the time each is '
         'counted from, and the allocation time left is absent until the job has started. The forecast '
         'update recomputes from the frozen original forecast each time, so repeated samples do not make it '
         'more certain than one measurement does.\n'
         '\n'
         '4. Progress the work writes, optional: a unit that declares reports_progress may write a progress '
         'document in its own directory (plan and unit ids, observed_at, completed_fraction, optional phase '
         'and peak memory). bind_progress(progress, plan_id) takes the ids under the plain keys or the '
         "runner's environment spellings HPC_PLAN_ID and HPC_UNIT_ID; if both are there and disagree it "
         "raises and does not choose; a missing id or another plan's id raises; the numbers must be finite "
         'and not negative, the fraction at most 1; the raw bytes are left as they are and only the checked '
         'copy is used. incorporate_progress(current, progress, candidate) then takes it only for the unit '
         'now running and no more than 5 seconds later than the observation it is added to; it adds the '
         "unit's share of the effort times its fraction to the completed fraction, replaces the phase with "
         "the unit's own (None if it reports none, so the scheduler's letter is not kept), keeps the "
         "sample's time and its age (the forecast update widens its noise in proportion to that age over the "
         'work time, so a marker written long ago does not count as fresh), and lets a reported peak memory '
         "replace the scheduler's. A missing or malformed report is unavailable progress, not no progress "
         "and not good progress: the forecast goes on from elapsed time and the scheduler's fields, and "
         'elapsed time alone is not taken as evidence of useful work.\n'
         '\n'
         'Fixed numbers. The 5 seconds is how far ahead of the observation a progress time may lie and still '
         'be taken, a check on which marker is accepted; the credit 1 of the handoff is the only '
         "requirement's weight; the list of temporary and cache variables the runner points into each unit's "
         'directory is housekeeping. No decision of an Episode turns on any of them.',
 'shows': 'from function_library.jobs.hpc_campaign import telemetry, bind_progress, incorporate_progress\n'
          '\n'
          "candidate = {'wall_seconds': 3600, 'units': [{'unit_id': 'u1', 'effort': 1.0}, {'unit_id': 'u2', "
          "'effort': 3.0}]}\n"
          "observation = {'observed_at': 1000.0, 'state': 'running', 'native': {'pbs_fields': {\n"
          "    'qtime': 100.0, 'stime': 400.0, 'job_state': 'R',\n"
          "    'resources_used': {'mem': '2gb'}, 'Resource_List': {'mem': '4gb'}}}}\n"
          "runner_status = {'units': [{'unit_id': 'u1', 'state': 'complete'}, {'unit_id': 'u2', 'state': "
          "'running'}],\n"
          "                 'current_unit_id': 'u2', 'updated_at': 990.0, 'started_at': 450.0}\n"
          'record = telemetry(observation, runner_status, candidate)\n'
          "assert record['queue_elapsed_seconds'] == 300.0 and record['work_elapsed_seconds'] == 550.0   # "
          "work time from the runner's start\n"
          "assert record['completed_fraction'] == 0.25 and record['cpu_seconds'] is None                 # "
          'unread stays None\n'
          "progress = bind_progress({'HPC_PLAN_ID': 'plan1', 'HPC_UNIT_ID': 'u2', 'observed_at': 980.0,\n"
          "                          'completed_fraction': 0.5}, 'plan1')\n"
          'moved = incorporate_progress(record, progress, candidate)\n'
          "assert moved['completed_fraction'] == 0.625 and moved['progress_age_seconds'] == 20.0\n"
          'try:\n'
          "    bind_progress({'plan_id': 'plan1', 'HPC_PLAN_ID': 'other', 'unit_id': 'u2',\n"
          "                   'observed_at': 1.0, 'completed_fraction': 0.1}, 'plan1')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'conflicting_original_progress_identity'",
 'runs': 'python',
 'seen_in': (('jobs/hpc_campaign.py',
              'build_plan freezes the plan and writes the launch assignment; telemetry, bind_progress and '
              'incorporate_progress read the job back'),
             ('jobs/hpc/hpc_allocation.py',
              'the runner the plan stages: checks the manifest hash, runs the units one by one in their own '
              'directories, keeps intents, receipts and result hashes, publishes the status file and takes a '
              'reorder only of units not yet begun'),
             ('jobs/hpc_queue.py', 'canonical and digest give the plan id and the manifest hash'),
             ('jobs/hpc_remote.py',
              'job_status: the one status reading whose scheduler fields telemetry reads'),
             ('readers/hpc_resource_fields.py',
              "the readers of the scheduler's times and memory sizes; hpc_campaign.py holds the same two "
              'functions'),
             ('records/practical_execution_records.py',
              'validate_assignment: the closed assignment build_plan writes for the launching Episode, and '
              'the requested_job_handoff fact'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'update conditions the forecast on the telemetry and widens its noise by progress_age_seconds; '
              'compare reads the completed units and the allocation time left')),
 'leads_to': (('jobs/lessons/hpc_campaign/validate_commission/a_commission_fixes_before_the_work_what_counts_and_what_forecasts_are_paid_against_and_holds_no_cap.py',
               'what the candidate and its units were checked against before the plan is built, and how a '
               "result the runner keeps is accepted by the obligation's predicates"),
              ('jobs/lessons/hpc_monitoring/choose_schedule/when_to_look_again_is_chosen_by_what_a_look_is_worth_and_the_episode_is_parked_between_looks.py',
               'when the job is looked at again, which is when telemetry is read, and how the Episode is '
               'parked between looks'),
              ('records/lessons/practical_execution_records/assess_validations/a_commissioned_job_is_judged_by_code_from_what_each_action_left_against_the_facts_its_assignment_names.py',
               'the closed assignment handed to the launching Episode, and how code judges from what each '
               'action left the handoff that is its one fact of progress'),
              ('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'the one status reading telemetry is made from, and why a request that could not be made is '
               'never read as a state of the job'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/compare/a_launch_is_priced_and_the_frozen_forecast_conditioned_as_the_job_runs.py',
               'what the forecast does with the record telemetry makes: conditioned on what was seen and '
               'priced again for what remains'),
              ('jobs/lessons/hpc_queue/number/a_scheduler_field_that_cannot_be_read_is_unknown_never_zero.py',
               'how each scheduler field telemetry reads is put into one unit or left None, and which '
               'readers raise instead'))}
