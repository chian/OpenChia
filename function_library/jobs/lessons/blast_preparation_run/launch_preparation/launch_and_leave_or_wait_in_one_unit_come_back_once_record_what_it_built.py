LESSON = {'topic': 'A job from launch to record: launched and left with a handoff row, come back to by one status '
          'request, judged and recorded usable or not; or, when it is short and local, the same path run as '
          'one unit inside the go',
 'use_when': "an Episode starts slow or heavy work on a machine of the run's own or on a batch scheduler, "
             'and must hand back a reference to the running job, come back later to learn how it stands '
             'without confusing a failed request with a failed job, keep a record of what the job built even '
             'when it cannot be used, or, for a short job whose product the next step needs at once, launch '
             'it, wait and record it in one step',
 'files': ('task.py', 'credit.py'),
 'says': "A job's whole life goes through the run's one job service, in four steps that each leave a row the "
         'Episode holds: launch (a handoff row), come back (one check row each time), fetch (a closure row '
         'and the fetched files as artifacts), record (one row of what was built). Two forms of the same '
         'path stand in the library, and a designer picks by what the next step needs. Launch and leave '
         '(launch_preparation, then acquire_prepared_data) is for a job that runs on a scheduler or longer '
         'than the Episode will wait: the go ends at the handoff and returns its reference in a record_refs '
         'field, and whoever holds that row comes back to it. One unit (prepare_locally) is for a short job '
         'on the local resource whose product the next step needs at once: launch, wait, fetch, judge and '
         'record happen in one go, and there is nothing to come back to. Both end in the same '
         'establish_prepared, so a product is judged the same way however it ran.\n'
         '\n'
         'Launch. launch_preparation keeps the compiled plan and the driver as artifacts the Episode holds '
         'and stages them with the input under the names the compiled job expects; it compares the kind read '
         'again from the plan with the compiled kind and raises on a difference. It places the job by the '
         "kind the resource's own description gives (access.describe(resource_id)['kind']): 'local' goes "
         "through execute_on_local_resource with wait=False, 'pbs' goes to the job service's launch with the "
         'batch job pbs_batch_job builds, and any other kind raises. The estimates the commission carries '
         '(what was expected of the job before it ran) go into the handoff row, to be set beside what '
         "happened. A launch the job service refuses is returned, not raised, and writes no row. The job's "
         "handle comes from the unit's operation key, the resource id and a name, so a unit that runs again "
         'takes up the job it began and starts none twice; launch_preparation passes no name, so one unit '
         'launches one preparation on a resource.\n'
         '\n'
         'The allocation is passed through, never chosen. pbs_batch_job(command, allocation) returns '
         "{'mode': 'batch', 'script', 'arguments', 'env'}: a script that changes to the directory the job "
         'was submitted from and runs the command with each token quoted for the shell, and the qsub '
         'operands of exactly five fields, account, queue, select, walltime and filesystems. Each is passed '
         'as given; none is picked or defaulted, so who picks the account, the queue, the nodes and the '
         'walltime stays with the commission that knows the situation, and a commission that lacks one, '
         'names another, or gives an operand with a character outside letters, digits and _ . : = + @ , - '
         'fails with a ValueError rather than run on a guessed allocation. The walltime is a scheduler '
         'operand: how long to hold the allocation, kept apart from how long the Episode goes on, which is '
         "its yield estimator's alone. Nothing in pbs_batch_job submits or touches a file.\n"
         '\n'
         'Every local execution passes one function. execute_on_local_resource is the only way an Episode '
         'starts work on a local resource; no model writes or runs a command, it picks a defined action with '
         'controlled arguments and the action calls this function. It is a pure pass-through: command and '
         'environment run verbatim, and output, error text and exit code come back verbatim. Its purpose is '
         'to be the one place where a control of a command before it starts is added (the marked line in its '
         'body), so that the control is written once and covers every Episode. wait=False launches and '
         'returns at the handoff; wait=True launches, waits for the end and fetches every file the command '
         'left as an artifact the Episode holds, with stdout, stderr and returncode. A command that exits '
         "nonzero is a completed execution with that code, and what the code means is the reader's to say: "
         'kraken2_classification turns it into its own failure code; prepare_locally never reads it, since '
         'the receipt decides.\n'
         '\n'
         'Come back: ask once. acquire_prepared_data(ctx, handoff_ref, declared_kind=) reads the plan from '
         "the handoff row's own staged inputs, so it judges the plan that was actually launched and not the "
         'one a commission claims, and raises when the kind read from it is not the declared one. It makes '
         "ONE status request (the job service's check, which writes a check row). A job that has not ended "
         "(ended is the job service's finished, failed or cancelled) is returned as it stands, with prepared "
         "None and the check's reference in record_refs; no record is written and nothing waits or asks "
         "again: when to come back is the Episode's, and how long it keeps coming back is its stop rule's. A "
         "job that has ended: only the receipt is fetched, so a database's files stay on the resource and "
         'the record names them there; a receipt that is not JSON counts as no receipt; a receipt missing '
         "from the job's listing still gets its record, judged with no receipt and no listing (failed, "
         'receipt_missing) and with no closure row; any other failure of the fetch is returned as it came. '
         'The remote side has the same come-back for a batch job a launching Episode handed off: '
         'handoff_target names the job from the held handoff row (it raises when the row is not held or is '
         'not the handoff of a batch job), and job_status makes one check and returns the state with the '
         "scheduler's own fields beside it as they came. Two words are kept apart in every come-back: "
         "'status' says whether the request was made, 'state' how the job stands. A request the route could "
         "not make is {'status': 'failed', 'failure': {'code', 'detail'}} and carries no state, so it reads "
         'as neither a finished nor a failed job. The two readers speak different state words: '
         "acquire_prepared_data keeps the job service's own (queued, running, finished, failed, cancelled, "
         'unknown); job_status renames queued to submitted, finished to completed and cancelled to failed, '
         'and leaves the others as they are.\n'
         '\n'
         "Record, usable or not. establish_prepared judges the receipt against the plan's digest and the "
         "route's listing with evaluate, the one place that decides usable, and writes the prepared-data row "
         "through the tool's scoped store whether the product is usable or not: a product that is not usable "
         'is still recorded with its failure codes, because the Episode learned something, and a later step '
         'can find it with its reason. Recording is not credit: a usable record is progress once per '
         'distinct record (its key comes from the input digest, the kind and every option), and a record '
         'that is not usable, a repeat of a held key and a failed build earn nothing.\n'
         '\n'
         'The one-unit form, and what was adjusted in it. prepare_locally builds the job from the '
         "commission's controlled fields, the input bytes taken from custody and the programs "
         'software_identities names; checks the declared kind against the plan; stages; runs it through '
         "execute_on_local_resource with wait=True under the name 'preparation'; and records it with "
         'establish_prepared. Three things differ from the come-back. It fetches every file the job left, a '
         "database's files (under db/) included, because its caller (the all-vs-all tool) packs them into "
         "one product; the come-back fetches the receipt alone, so a database's files stay on the resource "
         'that built them and later work names the record, never its files. It passes no estimates, because '
         "the job service's run, which waits, takes none, so its handoff row carries none (the same holds of "
         "hpc_remote.command). It reads the receipt as JSON without the come-back's guard, so a receipt that "
         "is not JSON raises there, while a missing one is judged as none. Its 'status' is the product's "
         "state as evaluate judged it (usable, failed or incomplete), with the failure codes, the record's "
         'reference and the files the job left. A launch or a fetch that is refused writes no record: status '
         "'failed', failure_code 'job_not_accepted' or 'job_not_fetched', the refusal's code and detail, and "
         "only the plan's reference in record_refs. retryable is always False: the same checked call gives "
         'the same outcome.\n'
         '\n'
         'The remote one-unit form. hpc_remote.command runs one shell command on the remote resource outside '
         "a batch job, through the job service in login mode, launched once under the unit's operation key "
         "and the command's name and waited for, its files (stdout.log and stderr.log among them) fetched as "
         'artifacts the Episode holds; several commands of one unit carry different names. Nothing there '
         'opens a transport: the route the run bound to the resource id is the only way out, so a run whose '
         'route has none gets a failed request and contacts nothing. A nonzero exit is again a completed '
         'command whose meaning the caller says (read_file returns remote_file_unreadable and write_file '
         'remote_file_not_written, each with the path, the code and the error text; hpc_queue.observe '
         'returns queue_observation_failed). The two file operations are built so a caller can trust what '
         'comes back: read_file takes the first limit + 1 bytes, the one byte over being how the caller '
         "tells that the file is larger than it accepts, with the limit the caller's; write_file copies the "
         'held artifact beside the path as path.writing and renames it over the path, so a reader never sees '
         'half a file; the path is shell-quoted in both.\n'
         '\n'
         'No number on this path takes a decision from an Episode. The five allocation fields are the whole '
         'set the batch builder knows and the operand pattern is a safety filter on what reaches a command '
         "line; the values come from the commission. The ended states are the job service's own words for an "
         'ended job. The extra byte of read_file serves a limit the caller sets. Nothing sets a deadline or '
         'a number of status requests: one come-back asks once.',
 'shows': 'import asyncio\n'
          'import json\n'
          'from function_library.jobs.pbs_batch_job import pbs_batch_job\n'
          'from function_library.jobs.resource_local import execute_on_local_resource\n'
          'from function_library.jobs.hpc_remote import job_status\n'
          '\n'
          "allocation = {'account': 'proj', 'queue': 'debug', 'select': '1', 'walltime': '00:30:00', "
          "'filesystems': 'home:flare'}\n"
          "job = pbs_batch_job(['python', '-c', 'print(1)'], allocation)\n"
          "assert job['mode'] == 'batch' and job['arguments'][:4] == ['-A', 'proj', '-q', 'debug']\n"
          "assert 'walltime=00:30:00' in job['arguments'] and job['script'].splitlines()[1] == 'cd "
          '"$PBS_O_WORKDIR" || exit 2\'\n'
          'try:\n'
          "    pbs_batch_job(['x'], {name: value for name, value in allocation.items() if name != 'queue'})\n"
          "    raise AssertionError('a missing field is never filled in')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'pbs_allocation_fields'\n"
          '\n'
          'class Access:\n'
          '    def launch(self, ctx, resource_id, job, *, inputs, estimates, name):\n'
          "        return {'status': 'completed', 'job': job, 'name': name, 'estimates': estimates, "
          "'handoff_ref': 'handoff'}\n"
          '    def check(self, ctx, handoff_ref):\n'
          "        if handoff_ref == 'unreachable':\n"
          "            return {'status': 'failed', 'failure': {'code': 'route_unreachable', 'detail': "
          'None}}\n'
          "        return {'status': 'completed', 'state': 'finished', 'observed_at': 't', 'check_ref': "
          "'check', 'reply_ref': 'reply'}\n"
          '\n'
          'class Store:\n'
          '    def get_artifact(self, ref):\n'
          "        return json.dumps({'native': {'job_state': 'F'}}).encode()\n"
          '\n'
          "ctx = type('Ctx', (), {'services': {'job_access': Access()}, 'store': Store()})()\n"
          "left = asyncio.run(execute_on_local_resource(ctx, 'here', ['echo', 'hi'], {}, wait=False, "
          "estimates={'predicted_seconds': 3}))\n"
          "assert left['handoff_ref'] == 'handoff' and left['estimates'] == {'predicted_seconds': 3}\n"
          "seen = job_status(ctx, {'handoff_ref': 'handoff'})\n"
          "assert seen['state'] == 'completed' and seen['native'] == {'pbs_fields': {'job_state': 'F'}}\n"
          "lost = job_status(ctx, {'handoff_ref': 'unreachable'})\n"
          "assert lost['status'] == 'failed' and 'state' not in lost\n",
 'runs': 'python',
 'seen_in': (('jobs/blast_preparation_run.py',
              "launch_preparation places the job by the resource's kind and returns at the handoff; "
              'acquire_prepared_data asks once, fetches only the receipt of an ended job and records; '
              'prepare_locally is the same path as one unit (wait=True, every file fetched, no estimates, '
              'the receipt read without a guard); establish_prepared is where both end'),
             ('jobs/pbs_batch_job.py',
              'the batch script and the qsub operands of exactly the five allocation fields, each passed as '
              'given and none defaulted'),
             ('jobs/resource_local.py',
              'execute_on_local_resource: the one pass-through every local execution goes through, the '
              'marked line where a control would go, wait=False against wait=True'),
             ('jobs/hpc_remote.py',
              'command: one login-mode command run once and waited for; read_file (limit + 1 bytes) and '
              'write_file (written beside, then renamed) built on it; handoff_target and job_status: the '
              'come-back to a handed-off batch job, with the state words renamed and a failed request '
              'carrying no state'),
             ('readers/blast_preparation_receipt.py',
              'evaluate: the one place that decides usable, failed or incomplete from the receipt and the '
              'listing'),
             ('records/prepared_data.py',
              "put_prepared writes the row through the tool's scoped store; prepared_credit pays a unit per "
              'distinct usable key'),
             ('forms/blast_preparation_job.py',
              'compile_preparation: the plan, the driver and the one command that are staged'),
             ('tools/all_vs_all_run.py',
              'prepare_database calls prepare_locally and packs the files it fetched into one product'),
             ('tools/blast_preparation_driver.py',
              "the program the staged job runs: it executes the plan's steps and writes the receipt that "
              'establish_prepared judges'),
             ('tools/kraken2_classification.py',
              'a local run waited for through the one pass-through, whose nonzero exit the tool turns into '
              'its own failure code'),
             ('jobs/hpc_queue.py',
              'observe: a read-only remote command through hpc_remote.command, whose nonzero exit becomes '
              'queue_observation_failed')),
 'leads_to': (('jobs/lessons/resource_local/execute_on_local_resource/where_a_job_runs.py',
               'the five places a job can run and what holds whichever one carries it; this path uses the '
               'local, the batch and the remote ones'),
              ('jobs/lessons/blast_preparation_run/preparation_problems/check_the_call_once_before_anything_runs_and_name_its_programs_by_the_resource.py',
               "the check of the model's call, made before anything on this path runs, that returns every "
               'thing to fix at once'),
              ('forms/lessons/blast_preparation_job/compile_preparation/what_is_known_before_launch_names_the_product_and_is_what_the_build_is_checked_against.py',
               'what is settled in code before the launch: the input counted and refused, the product named '
               'by a digest, and the counts the build is checked against'),
              ('readers/lessons/blast_preparation_receipt/evaluate/judge_a_job_run_elsewhere_from_its_receipt_counts_equal_the_input_and_every_file_is_there.py',
               'the one function that decides usable, failed or incomplete from the receipt the job wrote '
               'and the listing of its files'),
              ('records/lessons/prepared_data/prepared_credit/progress_is_each_new_usable_record.py',
               'why a usable product earns once for each distinct key, and a repeat, a failed build or a '
               'product that cannot be used earns nothing'),
              ('jobs/lessons/job_records/outstanding_jobs/a_job_is_known_by_the_rows_held_and_handed_on_with_what_they_name.py',
               'how a job left running is found again from the rows the Episode holds, and handed to another '
               'Episode with everything those rows name'),
              ('readers/lessons/blast_preparation_receipt/evaluate/from_plan_to_returned_failure_code.py',
               'the whole path of a preparation from the compiled plan to its record, and the one failure '
               'code from a closed list that goes up to the parent when a unit fails'))}
