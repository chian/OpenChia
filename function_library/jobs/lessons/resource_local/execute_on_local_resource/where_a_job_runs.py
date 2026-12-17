LESSON = {'topic': 'Where a job runs: the five routes, and what is the same whichever one carries it',
 'use_when': 'deciding where a slow or heavy piece of work runs (on the same machine, in a batch queue on a '
             'remote supercomputer, at a public web service or at a web service that needs a login) and how '
             'an Episode launches it, waits for it and gets its files back',
 'files': ('task.py',),
 'says': "Work that outlasts one go leaves an Episode through the run's one job service, and the place is "
         'whatever route the run bound to the resource id the Episode names. Whichever route carries the '
         'job, the service gives the same operations: launch returns at a handoff row the Episode holds; '
         'check asks one status of that job and writes a check row; fetch brings the result files back as '
         'artifacts the Episode holds. Five places are in the library. A local resource '
         "(execute_on_local_resource): a detached service on the same machine, in the workflow's own slice. "
         'A batch queue (pbs_batch_job builds the job, and the same launch submits it): for work worth '
         "waiting in a scheduler's queue for, such as work that needs more memory than the local bound of "
         'one workflow (at most 10 GiB) allows, on the allocation the commission supplies. Commands on the '
         'remote HPC outside a batch job (hpc_remote): reading and writing a file, looking at the queue, one '
         'status of a handed-off batch job, each a short command run to its end. A public web service whose '
         "work is asynchronous (ApiJobRoute): submit, ask status, fetch, keeping the provider's spacing. A "
         'web service that needs a login (BvbrcJobRoute): the same, with the login read from the environment '
         "and a table that holds one entry for each application the service runs. Where an Episode's action "
         "serves more than one place, it chooses in its own code from the resource's kind, and a kind with "
         "no placing is refused loudly: launch_preparation reads access.describe(resource_id)['kind'], sends "
         "'local' to execute_on_local_resource and 'pbs' to pbs_batch_job, and raises for any other kind. "
         'The BV-BRC search and application tools launch on their resource through the job service directly. '
         "What holds on all five: the job's handle comes from the unit's operation key, so a unit that runs "
         'again takes up the job it began and starts none twice; a request the resource refuses comes back '
         "as an outcome {'status': 'failed', 'failure': {'code', 'detail'}}, never as an exception and never "
         'as a state of the job; the record of the job is held by the Episode that launched it and reaches '
         'another Episode only as a reference it is handed. Nothing in these five files sets a deadline: the '
         "wait of the web routes has none, and a PBS walltime is the scheduler's operand, kept apart from "
         "how the Episode decides to go on, which is its yield estimator's alone. The fixed numbers of each "
         'place are in the lessons of its own function.',
 'seen_in': (('jobs/resource_local.py', 'the local place: one function that every local run goes through'),
             ('jobs/pbs_batch_job.py', 'the batch place: the job built from the command and the allocation'),
             ('jobs/hpc_remote.py',
              'the remote HPC outside a batch job: commands, file reads and writes, one status'),
             ('jobs/api_job_route.py',
              'a public web service: submit once, spaced status, results fetched once'),
             ('jobs/bvbrc_job_route.py',
              'a web service with a login: the same route, one table entry per application'),
             ('jobs/blast_preparation_run.py',
              "launch_preparation chooses between local and PBS from the resource's kind"),
             ('jobs/hpc_queue.py',
              'observe: one read-only command on the remote resource through hpc_remote.command'),
             ('tools/kraken2_classification.py',
              'a local run launched and waited for in one unit (wait=True)')),
 'leads_to': (('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'the local, batch and remote places in use: a job launched and left or run in one unit, the '
               'allocation passed through, and one come-back that asks once'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               "the two web routes: one submission per job, the provider's spacing, what is known kept, and "
               'how the route for a service with a login was adjusted'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'how the handoff, check and closure rows the job service writes are read, and handed to '
               'another Episode with what they name'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'an Episode that launches a job at a service, leaves it running while its parent does other '
               'work, and comes back for it'))}
