LESSON = {'topic': 'Reading a memory size written by the scheduler as bytes, and leaving it unknown when it does not '
          'read',
 'use_when': 'comparing the memory a batch job has used with the limit it was given, where the scheduler '
             "writes sizes as text such as '10gb' or '512mb'",
 'files': ('task.py',),
 'says': 'memory_bytes(value) gives a float count of bytes from text of a number and a unit among b, kb, mb, '
         'gb and tb (any letter case), each unit 1024 times the one before; a missing value gives None, and '
         'so does text that does not fit that form (a unit it does not know, no number). Text that has the '
         "form but whose number is not a number (such as '1.2.3') raises ValueError.\n"
         '\n'
         'It is used for both peak memory used and the memory limit of the request, so that the telemetry '
         'can show memory pressure (used over limit) and the forecast update can raise a resource alarm when '
         'it is high. The alarm is a signal to reconsider, not a calibrated chance of failure. A job whose '
         'memory cannot be read gets no memory pressure, not a zero one.',
 'seen_in': (('jobs/hpc_campaign.py', 'telemetry reads peak memory used and the memory limit through it'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'update: memory_pressure and resource_alarm')),
 'leads_to': (('jobs/lessons/hpc_queue/number/a_scheduler_field_that_cannot_be_read_is_unknown_never_zero.py',
               "the readers of the scheduler's other fields, which give None where this one raises on text "
               'of the right shape, and how a None is carried into the features, the telemetry and the '
               'forecast'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/compare/a_launch_is_priced_and_the_frozen_forecast_conditioned_as_the_job_runs.py',
               'where the update works out memory pressure as peak used over the limit and raises an alarm '
               'at 0.9, which is a reason to look again and stops nothing'),
              ('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               'telemetry, where a look at a job in flight puts the memory used and the memory limit beside '
               'its queue and run times, each None when it cannot be read'))}
