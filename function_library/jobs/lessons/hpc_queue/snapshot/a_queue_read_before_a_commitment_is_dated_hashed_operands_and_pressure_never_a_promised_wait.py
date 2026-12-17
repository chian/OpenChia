LESSON = {'topic': 'A shared batch queue read before a large commitment: kept as dated, hashed operands with a stale '
          'source left unknown, and described as counts and node-hours of comparable jobs, never as a '
          'promised wait',
 'use_when': 'an Episode must decide whether to commit a long job or a large allocation on a shared batch '
             "machine and needs how busy the queue is: turning the scheduler's job and queue listings and a "
             'status page into data a forecast of the wait can use, where the sources are read at different '
             "moments, one may be out of date, and the scheduler's real order is not visible",
 'files': ('task.py',),
 'with': ('features',),
 'says': 'Read the queue once, keep only selected fields with the time and the hash of every source, leave '
         'what a stale source would have said as unknown, and describe the queue to the forecast as pressure '
         '(counts and node-hours of jobs like the one being weighed), never as a number of seconds to wait. '
         'The forecast model then decides what that pressure means; nothing in the reading pretends to know '
         'the dispatch order.\n'
         '\n'
         "snapshot(jobs, queues, activity) reduces three readings, the scheduler's job listing, its queue "
         "listing and the facility's activity page, to one record. For each job: queue, state, node count, "
         "requested and used walltime, PBS priority, the facility's computed score, base score, project "
         "priority, the scheduler's estimated start, its comment and the flags enable_fifo, enable_wfp, "
         'enable_backfill, overburn and score_boost. For each queue: minimum and maximum nodes and walltime, '
         'enabled, started, type, route destinations, assigned nodes, max_run, max_queued, max_run_res and '
         "its defaults. Everything else is left out, other users' environment variables among it. A reading "
         'without the Jobs or Queue objects is refused (ValueError).\n'
         'Three choices carry the design. (1) No single time is made up: the record keeps when the whole '
         'reading was captured and, apart, the time each source says it was sampled, since the sources are '
         'read one after another. (2) The status page is used only while it is fresh: its age is the capture '
         'time less its own update time, and it counts only between -30 and max_status_age seconds. When it '
         "is not fresh, or not there, every job's facility score, the reservations and the maintenance "
         'notice are None, and the record says so in status_scores_usable and status_age_seconds. A score '
         "read from a stale page would look like a fact. (3) The scheduler's PBS Priority and the facility's "
         'computed score are different fields and stay different fields: no rank is asserted as a dispatch '
         "order (the module's docstring). The record keeps the SHA-256 of each source and the page's "
         'address, so a number can be traced to the reading it came from.\n'
         '\n'
         'features(observation, candidate, job_id=None, score=None, priority=None) describes the pressure on '
         'one candidate request (its queue, nodes and wall seconds) or on a job already in the queue (then '
         "that job's own queue, score and priority are used, and it is not counted against itself). In the "
         'same queue it counts: the queued jobs; the comparable ones, queued with a node count and a '
         "walltime each within a factor of two of the candidate's; the queued jobs with a higher facility "
         'score, with the equal score and with an unknown score, each apart; the queued jobs with a higher '
         'PBS priority; the node-hours queued and the node-hours of the jobs ahead; the running jobs and '
         'their nodes; the nodes of running jobs whose requested end (requested less used walltime) falls '
         "within 15 minutes and within an hour; the queue's assigned nodes and its node cap (read from "
         "max_run_res, which the queue's listing must hold: a queue that has no max_run_res makes features "
         'raise AttributeError, and a queue the listing does not name gives no rules and no cap); the nodes '
         "reserved now, the nodes reserved to start within the candidate's walltime and the time to the next "
         'reservation; and the held, waiting or suspended jobs, counted apart and never among those ahead. A '
         "job in the queue also gets the scheduler's own estimated start, passed on as a field. The result "
         'carries the capture time (sample_at), the hash of the whole snapshot (source_hash) and its own '
         "'interpretation': relative pressure, not dispatch rank; backfill, eligibility and reservations "
         'matter. The sums of nodes and node-hours are pressure, not waiting-time arithmetic (the '
         'docstring). Routing queues need a concrete destination (the docstring), so the candidate names the '
         'execution queue it would land in.\n'
         '\n'
         'How the unknown is read. A request not yet submitted has no score, so the ahead-counts are None '
         'unless a score is given. A job in the queue whose score is unknown gets None for them too. When a '
         "score is given but the page was stale, every queued job's score is unknown: the ahead-counts come "
         'out 0 and unknown_score_jobs counts every queued job, so a zero ahead is read beside the unknown '
         'count. The reserved-node counts are None when the reservations were not usable. Sums leave out '
         'jobs whose size or walltime could not be read.\n'
         '\n'
         'What a designer does with it. Use this where the decision commits a large amount of node-hours and '
         'waiting time that the Episode must decide to deploy or save: there a forecast of the wait is what '
         'the decision turns on, and it should rest on honest, dated, partly unknown pressure. The forecast '
         'model weighs these features; only the features its specification names act, each with its '
         'transform (log1p for large counts, or identity) and its scale, and a None goes in as a missing '
         'value with an indicator of its own. So collecting a queue field is not enough: name it in the '
         "model's feature list.\n"
         'Fixed numbers. The factor of two that makes a job comparable and the 15-minute and one-hour '
         'horizons define the measures; the -30 and 180 seconds (max_status_age is an argument) are a '
         'practical test of whether an outside page can still be trusted. No decision of an Episode turns on '
         "any of them: which features matter, and how much, is the forecast model's, learned from measured "
         'cases.',
 'shows': 'from function_library.jobs.hpc_queue import snapshot, features\n'
          '\n'
          "jobs = {'Jobs': {\n"
          "    '1.s': {'queue': 'prod', 'job_state': 'Q', 'Resource_List': {'nodect': '10', 'walltime': "
          "'02:00:00'}},\n"
          "    '2.s': {'queue': 'prod', 'job_state': 'Q', 'Resource_List': {'select': '40:ncpus=1', "
          "'walltime': '06:00:00'}},\n"
          "    '3.s': {'queue': 'prod', 'job_state': 'R', 'Resource_List': {'nodect': 8, 'walltime': "
          "'01:00:00'},\n"
          "            'resources_used': {'walltime': '00:50:00'}},\n"
          "    '4.s': {'queue': 'prod', 'job_state': 'H', 'Resource_List': {'nodect': 8}}}, 'timestamp': "
          '1000}\n'
          "queues = {'Queue': {'prod': {'enabled': 'True', 'started': 'True', 'resources_assigned': "
          "{'nodect': 8},\n"
          "                             'max_run_res': {'nodect': '[o:PBS_ALL=100]'}}}, 'timestamp': 1000}\n"
          "page = {'updated': 400, 'queued': [{'jobid': '1.s', 'score': 50}], 'reservation': []}\n"
          '\n'
          'stale = snapshot(jobs, queues, page, captured_at=1000)\n'
          "assert stale['status_scores_usable'] is False and stale['status_age_seconds'] == 600\n"
          "assert stale['reservations'] is None and all(row['scheduler_score'] is None for row in "
          "stale['jobs'])\n"
          "pressure = features(stale, {'queue': 'prod', 'nodes': 16, 'wall_seconds': 7200}, score=10)\n"
          "assert pressure['higher_score_jobs'] == 0 and pressure['unknown_score_jobs'] == 2\n"
          "assert pressure['active_reserved_nodes'] is None and pressure['held_or_waiting_jobs'] == 1\n"
          "assert pressure['comparable_jobs'] == 1 and pressure['queued_node_hours'] == 260.0 and "
          "pressure['queue_node_cap'] == 100\n"
          '\n'
          "fresh = snapshot(jobs, queues, {**page, 'updated': 990}, captured_at=1000)\n"
          "pressure = features(fresh, {'queue': 'prod', 'nodes': 16, 'wall_seconds': 7200}, score=10)\n"
          "assert pressure['higher_score_jobs'] == 1 and pressure['unknown_score_jobs'] == 1\n"
          "assert pressure['running_nodes_requested_end_within_15min'] == 8 and "
          "pressure['active_reserved_nodes'] == 0\n"
          "assert features(fresh, {'queue': 'prod', 'nodes': 16, 'wall_seconds': 7200})['higher_score_jobs'] "
          'is None\n',
 'runs': 'python',
 'seen_in': (('jobs/hpc_queue.py',
              '`snapshot`: the selected fields, the separate sample times, the freshness test of the status '
              'page with everything it gives left None when stale, PBS priority and facility score kept '
              'apart, the hash of each source; `features`: the counts and node-hours in the same queue, '
              'comparables within a factor of two, unknown scores counted apart, held jobs never ahead, and '
              "the 'interpretation' field; `observe` takes the one read-only reading both work on"),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              '`vector`: only the features the model specification names act, each transformed and scaled, a '
              'None given as a missing value with its own indicator; `predict` lists a feature outside the '
              'range it was trained on; `update` takes a refreshed queue distribution while the job waits'),
             ('jobs/sequence_homology_evidence_hpc_prediction.py',
              'the same code, kept for the other kind of evidence'),
             ('jobs/hpc_campaign.py',
              '`validate_commission` requires queue_max_age_seconds, a positive number, among the '
              "commission's limits; nothing in the library passes it to snapshot, whose own limit is "
              'max_status_age')),
 'leads_to': (('jobs/lessons/hpc_queue/observe/reading_the_queue_before_committing_to_a_job.py',
               'the whole path this is a step of: the one read-only reading, the failures that come back as '
               'data, and the forecast that takes these features'),
              ('jobs/lessons/hpc_queue/number/a_scheduler_field_that_cannot_be_read_is_unknown_never_zero.py',
               'how each number, duration and node count of the reading is read so that what cannot be read '
               'stays None'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'what the forecast built from these features is for: pricing a launch and conditioning it '
               'while the job runs'))}
