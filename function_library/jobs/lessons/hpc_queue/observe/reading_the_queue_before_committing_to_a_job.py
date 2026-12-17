LESSON = {'topic': 'The path from asking the scheduler to a queue forecast: one read-only reading, then reduced, then '
          'given to the model',
 'use_when': "an Episode must decide whether to deploy a long job on a shared cluster and needs the queue's "
             'state first: how the reading is taken, what comes back when it fails, and what has to be true '
             'for the forecast to use it',
 'files': ('task.py',),
 'says': 'The path has four steps, each in its own file. (1) observe takes one reading, as one login command '
         "on the resource through the run's job access (hpc_remote.command): the scheduler's job listing and "
         "queue listing as JSON, and the facility's activity page by one fetch that may fail without failing "
         'the reading (the activity page is optional; if it is empty the reading says '
         "'activity_status_unavailable'). It writes no job and submits nothing. (2) snapshot reduces the "
         'three files to dated, hashed fields (see snapshot). (3) features describes queue pressure for one '
         "candidate (see features). (4) The forecast model's predict takes those numbers as named features "
         'of its specification.\n'
         '\n'
         "Two failures come back as data to the calling unit and are not raised: {'status': 'failed', "
         "'failure': {'code', 'detail'}}. They are a route that could not make the request "
         '(hpc_remote.command) and a scheduler that did not answer (a non-zero return code, with the '
         "command's error text kept); the Episode can see and decide on both. Output that arrives but cannot "
         'be read is not turned into a failure record: a file that is not JSON, or JSON without the Jobs and '
         'Queue objects, raises (JSONDecodeError, ValueError) out of observe.\n'
         '\n'
         'Use the pattern when the decision is large (a commitment of node-hours and waiting time that must '
         'be deployed or saved), since there the forecast of the wait is what the decision turns on, and the '
         'same reading refreshed during monitoring (see choose_schedule and telemetry) keeps the forecast '
         'current.',
 'seen_in': (('jobs/hpc_remote.py',
              'command: one login command, waited for, whose files come back; a request the route could not '
              'make is a failure outcome'),
             ('jobs/hpc_queue.py', 'snapshot and features reduce and describe what observe read'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'vector, predict and update: the queue features act only if named in the model specification, '
              'and update can take a refreshed queue distribution')),
 'leads_to': (('jobs/lessons/hpc_queue/snapshot/a_queue_read_before_a_commitment_is_dated_hashed_operands_and_pressure_never_a_promised_wait.py',
               'steps two and three: which fields of the reading are kept, how a stale status page is left '
               'unknown, and the pressure described for one candidate'),
              ('jobs/lessons/hpc_queue/number/a_scheduler_field_that_cannot_be_read_is_unknown_never_zero.py',
               'how every number, duration and node count of the reading is put into one unit, and left None '
               'when it cannot be read'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/fit/a_job_forecast_learns_from_a_stated_prior_and_measurements_that_say_what_they_are.py',
               'step four: how the forecast model takes only the features its specification names, a missing '
               'one entering with its own flag'),
              ('jobs/lessons/hpc_monitoring/choose_schedule/when_to_look_again_is_chosen_by_what_a_look_is_worth_and_the_episode_is_parked_between_looks.py',
               'how the same reading, refreshed when a look is due, keeps the forecast of a job already '
               'handed off current'))}
