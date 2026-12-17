LESSON = {'topic': "Reading a time from a scheduler reading as seconds since the epoch, with the scheduler's own date "
          'text taken as UTC',
 'use_when': 'putting queue, start and observation times of a batch job on one numeric clock, where they '
             "arrive as numbers, as ISO text or as the scheduler's own date text",
 'files': ('task.py',),
 'says': 'timestamp(value) gives seconds since the epoch as a float. A number is passed on as a float; an '
         'empty value gives None (unknown); ISO text is read by the standard parser; and any other text is '
         "read as the scheduler's date form (weekday, month, day, time and year) and taken to be UTC. The "
         "UTC reading is justified by how the observation was made: the scheduler's text is acquired with "
         'the time zone set to UTC, so that a date without a zone is not read in the local zone. Text that '
         'fits neither form raises ValueError, and does not become a guess.\n'
         '\n'
         'Use it so that every time of a job (queued, started, observed, sampled) is subtracted on one '
         'clock; the queue time, the run time and the allocation time left in telemetry are all differences '
         'of these.',
 'seen_in': (('jobs/hpc_campaign.py', 'telemetry reads qtime, stime and the observation time through it'),),
 'leads_to': (('jobs/lessons/hpc_queue/number/a_scheduler_field_that_cannot_be_read_is_unknown_never_zero.py',
               "the readers of the scheduler's other fields, which leave a field that does not read as None "
               'where this one raises, and how a None is carried into what is built from the reading'),
              ('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               'where these times are subtracted into the queue time, the run time and the allocation time '
               'left, and what each is before the scheduler reports a start'))}
