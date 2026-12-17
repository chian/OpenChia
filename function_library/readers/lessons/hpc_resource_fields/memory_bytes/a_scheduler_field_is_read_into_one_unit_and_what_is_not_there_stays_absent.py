LESSON = {'topic': "A batch scheduler's memory sizes and times are read, at the reading, into one unit (bytes, "
          'seconds since the epoch); what the scheduler did not report stays None and is never a zero',
 'use_when': "turning the fields of a batch scheduler's job record (memory used, memory limit, queued, "
             'started, ended, observed) into numbers in one unit that later steps subtract, compare and '
             'train a forecast on, where some fields are not there yet because the job has not reached that '
             'stage, or the scheduler did not report them',
 'files': ('task.py',),
 'with': ('timestamp',),
 'says': 'Read each field of the scheduler into one fixed unit as it comes in, and keep a field that is not '
         'there as None. Every later step then works in bytes and in seconds on one clock, nothing '
         'downstream has to know how the scheduler wrote a field, and a figure that was not reported is '
         'never mistaken for a zero.\n'
         'memory_bytes(value) reads a text of a number followed by b, kb, mb, gb or tb, in any case, and '
         'gives bytes as a float, each unit 1024 times the one before. The whole text must have that form: a '
         'missing or empty value, a number with no unit, a unit it does not know, a space or a sign gives '
         "None. A size given as a plain number (1024, not '1024b') also gives None, so a source that already "
         "writes bytes as a number is not read by it. A text of the form whose number is not one ('1.2.3gb') "
         'raises ValueError.\n'
         'timestamp(value) gives seconds since the epoch as a float. A number goes through as it is (0 gives '
         '0.0, not None). An empty value (None, an empty text) gives None: a time the scheduler has not '
         'reported yet, such as the start of a job still queued, stays None. A text is read first as an ISO '
         "date-time (a zone written in it is kept; one with no zone is read in the machine's own zone, as "
         "Python reads a bare date-time), and otherwise as the scheduler's own printed form (weekday, month, "
         "day, clock, year), which carries no zone and is read as UTC. The code's comment gives the reason: "
         "the scheduler's observations are acquired with the time zone set to UTC. The reader relies on that "
         'and does not check it. A text in neither form raises ValueError.\n'
         'The two differ on text they cannot read: a size that does not read gives None, a time that does '
         'not read raises. They also differ on a plain number: a time takes it, a size does not.\n'
         'How the callers use the absence. pbs_resource_metrics leaves a metric out of its result when the '
         'size gives None, so an unreported figure never becomes a measurement of zero, and it takes the '
         "scheduler's end time of a finished job, falling back to the observation's own time when the end "
         'time is not there. While the start is None, telemetry counts the queue time from the queued time '
         'up to now (0 when the queued time is not there either), gives no allocation time left, and counts '
         "no work time from the scheduler (the runner's own status, when there is one, gives it). The "
         'forecast update computes memory pressure (used over limit) only when both sizes were read, and '
         'otherwise keeps it None rather than zero, so no resource alarm is raised from a size that was not '
         'read.\n'
         'The same two functions, with the same code, are defined again in jobs/hpc_campaign.py, and one of '
         'the two resource-prediction modules imports them from there; they are one reader.\n'
         "Fixed numbers: the factor 1024 per unit step and the scheduler's printed date form are the "
         'conversion of these readers; reading the printed form as UTC follows how the observations are '
         'made. No decision of an Episode turns on any of them.',
 'shows': 'from function_library.readers.hpc_resource_fields import memory_bytes, timestamp\n'
          '\n'
          "assert memory_bytes('2048kb') == 2 * 1024**2 and memory_bytes('1GB') == 1024**3\n"
          "assert memory_bytes(None) is None and memory_bytes('12') is None and memory_bytes(1024) is None "
          "and memory_bytes('lots') is None\n"
          'assert timestamp(12) == 12.0 and timestamp(0) == 0.0 and timestamp(None) is None and '
          "timestamp('') is None\n"
          "assert timestamp('Mon Jan  5 10:00:00 2026') == timestamp('2026-01-05T10:00:00+00:00')\n",
 'runs': 'python',
 'seen_in': (('readers/hpc_resource_fields.py',
              '`memory_bytes` and `timestamp`: the two readers; None for a size that does not read, '
              'ValueError for a time that does not read, and the comment on why the printed date form is '
              'read as UTC'),
             ('jobs/hpc_campaign.py',
              'its own `timestamp` and `memory_bytes` hold the same code; `telemetry` reads qtime, stime and '
              'the observation time with them, so a start that is None gives no allocation time left, and '
              'reads peak memory used and the memory limit, keeping None in those fields when a size does '
              'not read'),
             ('jobs/sequence_homology_evidence_hpc_resource_prediction.py',
              '`pbs_resource_metrics` imports both from this file: it skips a metric whose size gives None, '
              "and takes the end time (obittime) of a finished job, else the observation's time"),
             ('jobs/evolutionary_history_evidence_hpc_resource_prediction.py',
              '`pbs_resource_metrics` is the same function, importing the two readers from '
              'jobs/hpc_campaign.py instead'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              '`update`: memory pressure is used over limit only when both sizes were read, else None, and '
              'the resource alarm is raised only from a pressure that was computed')),
 'leads_to': (('jobs/lessons/hpc_queue/number/a_scheduler_field_that_cannot_be_read_is_unknown_never_zero.py',
               "The readers of the scheduler's other fields (plain numbers, durations in either shape, node "
               'counts), which give None for a field that does not read where timestamp raises, and how each '
               "unknown is carried into the queue features and the forecast's inputs."),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/fit/a_job_forecast_learns_from_a_stated_prior_and_measurements_that_say_what_they_are.py',
               'What the sizes and times become: measurements the job forecast learns from, each with its '
               'unit, scope and source, marked as a lower bound while the job still runs, with a figure the '
               'scheduler did not report left out.'),
              ('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               'Where these readers turn one status reading of a job in flight into its queue time, time '
               "run, memory used and allocation time left, beside what the plan's own runner reports."),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'The whole forecast path these readings feed: kept attempts become a model, its frozen '
               "forecast prices a launch and is conditioned on the scheduler's readings while the job runs, "
               'and it is scored on cases set aside.'))}
