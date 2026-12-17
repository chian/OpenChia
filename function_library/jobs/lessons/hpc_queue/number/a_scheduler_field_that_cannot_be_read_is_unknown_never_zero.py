LESSON = {'topic': "A batch scheduler's field that cannot be read (a number, a duration in either of its shapes, a "
          'node count, a memory size, a time) is unknown, never zero; each kind of field has one reader that '
          'turns it into one unit',
 'use_when': "turning the fields of a batch scheduler's output (job and queue listings, a job's accounting: "
             'counts, priorities, walltimes, CPU time, node requests, memory sizes, times of day) into '
             'numbers that later steps add, compare and train a forecast on, where a field may be missing, '
             'written in more than one shape, or not a number at all',
 'files': ('task.py',),
 'with': ('seconds', 'nodes'),
 'says': 'Read every field of the scheduler through one reader for its kind, which gives the value in one '
         'fixed unit or None when it cannot be read, and keep that None as unknown in everything built on '
         "it. A zero would say 'nothing there' about a field that was never read: a job with no jobs ahead, "
         'a job that used no memory, a job that started at the beginning of time. And since the unit is '
         'fixed at the reading, no later step has to know how the scheduler wrote the field.\n'
         '\n'
         'number(value) gives a finite float, or None for a missing value, text that is not a number, a '
         'value that is not finite, or a bool (True would otherwise pass as 1). seconds(value) reads a '
         "duration in the scheduler's two shapes: clock text of three parts (hours, minutes, seconds) or "
         'four (days first), each a non-negative number, and anything without colons through number, so '
         "'600', 600 and 600.0 all give 600.0; clock text with another count of parts, a negative part or a "
         'part that is not a number gives None, while a bare negative number goes through as it is. '
         'nodes(resources) takes the node count the scheduler states (nodect) when it reads as a number, and '
         'otherwise adds up the chunks of the select string, each by the count it begins with (a chunk '
         "without one is one node, as the code's comment says); with neither it gives None. None of the "
         'three raises on a bad field, so one field that does not read loses only itself and the rest of the '
         'reading is kept.\n'
         '\n'
         'How the unknown is carried. In features, a job whose node count or walltime is None is never '
         'comparable and is left out of the node-hour sums and of the nodes ending soon; the counts of jobs '
         'ahead are None when the score they are measured against is None; a feature that is None reaches '
         "the forecast model's vector as a missing value: 0 in its place with an indicator of 1 beside it, "
         "so the model can tell it from a measured 0. In a running job's telemetry, peak memory, the memory "
         'limit and the CPU seconds stay None when they do not read, while the time spent queued '
         '(queue_elapsed_seconds) is given as 0 when the queue time does not read: that one field of '
         'telemetry is a zero for an unknown. The forecast update computes memory pressure (used over limit) '
         'only when both sizes were read, so no resource alarm comes from a size that was not. The resource '
         'measurements of a finished or running job leave a metric out when its reader gives None.\n'
         '\n'
         "The variation: memory_bytes and timestamp. Two more readers of the scheduler's fields make the "
         'same point with two adjustments. memory_bytes(value) reads a number followed by b, kb, mb, gb or '
         'tb (any case) as bytes, each unit 1024 times the one before; anything not of that whole form gives '
         "None, and so does a bare number (1024, not '1024b'), so a source that already writes bytes as a "
         'number is not read by it. timestamp(value) gives seconds since the epoch: a number goes through as '
         'it is (0 gives 0.0), an empty value gives None (a start the scheduler has not reported, for a job '
         "still queued, stays None), text is read as ISO first and otherwise as the scheduler's printed date "
         "(weekday, month, day, clock, year) taken as UTC, because, as the code's comment says, the "
         "scheduler's observations are acquired with the time zone set to UTC. The adjustment that matters: "
         "these two raise ValueError on text in the right shape that will not parse ('1.2.3gb') or on a time "
         'in neither form, where number, seconds and nodes give None. So in a reading made with them, a time '
         'of no known form stops the reading instead of leaving one field unknown. A designer copies the '
         'None form where one bad field must not lose the rest of a reading (a listing of every job in a '
         'queue), and should know that copying timestamp or memory_bytes brings the raising form with it.\n'
         '\n'
         'Fixed numbers: the three or four clock parts with their factors (86400, 3600, 60, 1), the 1024 per '
         'unit step and the printed date form are the conversions of these readers. No decision of an '
         'Episode turns on them.',
 'shows': 'from function_library.jobs.hpc_queue import number, seconds, nodes\n'
          'from function_library.readers.hpc_resource_fields import memory_bytes, timestamp\n'
          '\n'
          "assert number('1e3') == 1000.0 and number(True) is None and number('nan') is None and number('x') "
          'is None\n'
          "assert seconds('01:30:00') == 5400.0 and seconds('1:00:00:00') == 86400.0 and seconds('600') == "
          '600.0\n'
          "assert seconds('1:00') is None and seconds('-1:00:00') is None and seconds('a:00:00') is None\n"
          "assert nodes({'nodect': '4'}) == 4.0 and nodes({'select': '2:ncpus=64+1:ncpus=8'}) == 3\n"
          "assert nodes({'select': 'ncpus=64'}) == 1 and nodes({}) is None\n"
          '\n'
          "assert memory_bytes('2048kb') == 2 * 1024**2 and memory_bytes('12') is None and "
          'memory_bytes(1024) is None\n'
          "assert timestamp(0) == 0.0 and timestamp('') is None\n"
          "assert timestamp('Mon Jan  5 10:00:00 2026') == timestamp('2026-01-05T10:00:00+00:00')\n"
          "for unreadable, reader in (('1.2.3gb', memory_bytes), ('soon', timestamp)):\n"
          '    try:\n'
          '        reader(unreadable)\n'
          "        raise AssertionError('read')\n"
          '    except ValueError:\n'
          '        pass\n',
 'runs': 'python',
 'seen_in': (('jobs/hpc_queue.py',
              '`number`, `seconds` and `nodes`: the three readers that give None and never raise; `snapshot` '
              'reads every numeric field, duration and node request of the queue through them; `features` '
              'keeps their None out of comparisons and sums and gives None counts when the score is None'),
             ('readers/hpc_resource_fields.py',
              '`memory_bytes` and `timestamp`: the two readers with the adjustment, a bare number is no size '
              'but is a time, and text of no readable form raises; the comment on why the printed date is '
              'read as UTC'),
             ('jobs/hpc_campaign.py',
              'its own `memory_bytes` and `timestamp` hold the same code; `telemetry` reads the queued, '
              'started and observed times through `timestamp`, peak memory and the memory limit through '
              '`memory_bytes`, and CPU seconds through `seconds` from here, keeping None in those fields '
              'when they do not read; the time spent queued is 0, not None, when the queue time does not '
              'read'),
             ('jobs/sequence_homology_evidence_hpc_resource_prediction.py',
              '`pbs_resource_metrics` imports `memory_bytes` and `timestamp` from '
              'readers/hpc_resource_fields.py and `seconds` from here, and leaves out a metric whose reader '
              'gives None'),
             ('jobs/evolutionary_history_evidence_hpc_resource_prediction.py',
              '`pbs_resource_metrics`, the same function, imports `memory_bytes` and `timestamp` from '
              'jobs/hpc_campaign.py instead'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              '`vector` gives a None feature a missing indicator of its own; `update` computes memory '
              'pressure only when both sizes were read')),
 'leads_to': (('jobs/lessons/hpc_queue/snapshot/a_queue_read_before_a_commitment_is_dated_hashed_operands_and_pressure_never_a_promised_wait.py',
               'what is made of the fields once read: a dated, hashed queue reading and the pressure '
               'features a forecast takes'),
              ('jobs/lessons/hpc_queue/observe/reading_the_queue_before_committing_to_a_job.py',
               'the reading these fields come from, and the output that does not read at all, which raises '
               'out of observe'))}
