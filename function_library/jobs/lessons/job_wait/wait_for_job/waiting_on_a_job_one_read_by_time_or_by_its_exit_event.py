LESSON = {'topic': 'Waiting on a job: one action that ends in one read of where the job stands and never starts it '
          "again; by default a set time then one status request, and, as a variation, a wake on the job's "
          'one exit event in a durable ledger',
 'use_when': 'an Episode has launched slow work (a job at a service, a detached local process) and must find '
             'out whether it has ended without blocking on it, starting it twice or missing its end; '
             "choosing between waiting a set time and waking the moment the job's end is recorded; how long "
             "a wait is and who chooses it; making a process's one exit an event an Episode can wait on, "
             'retry safely and read again after a restart',
 'files': ('task.py', 'credit.py', 'yield_estimator.py', 'messages/final_to_parent.py'),
 'says': "A wait on a job is one plain action of the Episode's go, and it ends in one read of where the job "
         'stands: it never submits, resubmits, cancels or runs anything. The plain form, wait_for_job, '
         "sleeps the given seconds and then makes one status request, through the Episode's job service, of "
         'the job whose handoff row the Episode holds, and returns that reply with waited_seconds added. The '
         'variation, NativeEventLedger.wait_events, is for a detached local job whose single exit is '
         'published to a durable ledger: the Episode wakes the moment the exit is recorded, or at a '
         'reconsideration time it gave, and the answer is read from the ledger. Choose by circumstance: the '
         'timed wait needs nothing but a status request and fits any job a status request can read, remote '
         'or local; the event wait is for a local job run as a systemd user service, needs Linux and the '
         "ledger's directory, and is wanted when the Episode should wake as soon as the job ends rather than "
         'after a chosen time.\n'
         '\n'
         'THE TIMED WAIT. The action has two parts kept apart: the answer format (the action name, the '
         "handoff row, the seconds) belongs to the Episode's task.py, and the runner is this one function, "
         'so the way of waiting can change without changing the format or any Episode that offers it. Offer '
         'the wait only once a job is held and launched; before that there is nothing to read. The wait is a '
         "unit of the run's journal: a resumed run replays a finished wait without waiting again, and a wait "
         'cut short while it waited runs and waits its seconds again. A status request the service refuses '
         'comes back as a failed result with a code and detail, not as a state of the job and not as a '
         'raised error; a refusal for asking too soon (provider_spacing_required) is the one failure the job '
         'children mark retryable, and the job stays launched. A wait earns nothing of its own; the check '
         "row its status request writes is counted by the Episode's credit on that credit's terms. In the "
         'job Episodes of the library a check row earns once, only when it is new (not among the check '
         'references the parent passed back) and shows the job ended (finished, failed or unknown); a status '
         'that shows the job queued or running earns nothing. How long repeated waiting goes on is the stop '
         "rule's alone: when the stop rule ends a job child whose job still runs, the job goes back to the "
         'parent parked, and the parent goes on with other work and comes back to check later.\n'
         '\n'
         'WHO SIZES A TIMED WAIT. The service allows a status request only after a spacing, and minimum_wait '
         'works out the fewest seconds still needed: the larger of what is left of the spacing between two '
         'contacts (counted from the launch or the latest check) and what is left of the spacing between two '
         'status requests of one job (counted from the latest check); when that is above zero one second of '
         'clock margin is added and the total rounded up. Two designs stand in the library. Where code sizes '
         'the wait (the alignment and metadata job children and the homology search child of the evidence '
         'head), task.py passes minimum_wait as the seconds and the model chooses only whether to check, '
         'giving with it its revised expectation of the time left; the model is told that it chooses no '
         "wait, since code asks as soon as the service's spacing allows, and that it does not wait for the "
         'job: a check that shows the job not done earns nothing, and a job still running is handed back '
         'parked when the Episode stops. Where the model sizes the wait (the search child of feature '
         'calling), it answers seconds between 0 and 1800, is shown minimum_wait_seconds and told to wait at '
         'least that; its answer is checked against 0 to 1800 and not against that minimum, so a wait too '
         'short comes back as the retryable spacing failure. check_monitor of the search functions holds a '
         'model-sized wait between the minimum and 1800 seconds before the request; a designer takes it '
         'where a wait too short should go back to the model for a fix rather than spend a status request. '
         "Either way a wait is a granule of the Episode's time, never a deadline on the job.\n"
         '\n'
         'THE EVENT WAIT, AND WHAT WAS ADJUSTED FOR IT. Four things are added so that a wake can be trusted. '
         "(1) The job's identity is named before it runs: a systemd user service, its unit name and the "
         'sha256 of its request. native_target_handle turns that identity into a stable handle '
         "(native_event_target_ and the first 24 characters of the identity's digest), which never depends "
         "on the job's changing status, so it names the job before, while and after it runs. "
         'register_native_target records the registration once, accepts an identical repeat and refuses a '
         'different one under the same handle (identity_conflict); registering makes no event. The job '
         'lifecycle registers the target in start_prepared, before the service is submitted, and again (an '
         'identical repeat) in resume_start, before the job is released (no command runs before release); a '
         'failure there refuses the start with a coded cause. (2) The exit is published once with its '
         'original bytes: publish_native_event takes a registered handle, the publication and the exact '
         'bytes of the service-exit receipt, which must match the sha256 the publication names; the record '
         'reference is native_event_record_ and the first 24 characters of that digest; an identical repeat '
         'returns the same cursor, so an export retried after a crash does no harm, and a different '
         'publication under the handle is an identity_conflict. The fact is committed once as a file where '
         'the exit happens and only then copied into the ledger, so the copy may be repeated at will. (3) '
         'The wait subscribes before it reads: wait_events takes an event_condition (selected events, each a '
         'handle, the event state_changed and the cursor last seen, and a reconsideration time in UTC or '
         "none), opens a Linux inotify watch on the ledger's directory, and only then reads, for each "
         'selection, the next event after its cursor; an event committed between the read and the '
         'subscription therefore still wakes it. It wakes only on real writes to the database or its '
         'write-ahead log; the shared-memory writes an ordinary read makes are left out, because a waiting '
         "reader must not wake itself and rescan in a loop. (4) The answer is the ledger's, never the "
         "notification's: a missed or doubled notification changes nothing, since every answer is read by "
         'cursor. A wait with no selected events and no reconsideration time is refused, since it could '
         'never end; a handle not registered, or an event other than state_changed, raises EventTargetError '
         '(unknown_wait_target, unsupported_wait_event) with the references at fault and chooses no '
         'replacement work; validate_event_targets makes the same check without waiting. It returns an '
         'event_wake: reason state_changed with the events (cursor, handle, event, record reference) and the '
         'time observed, or reason reconsideration with no events, and the Episode decides again. Because '
         'the reconsideration time is a moment and not a span, and the events stay in the ledger under their '
         'cursors, a wait repeated after a restart returns at once with any event published meanwhile and '
         'otherwise waits only until the same moment, never its whole time again, where a cut timed wait '
         'waits its seconds again.\n'
         '\n'
         "What each answer is. The timed wait answers with the job's status; the event wake answers only "
         'that the exit was recorded, under which cursor and record, and carries no state, result or '
         "outputs. The timed wait's runner was written to be replaced by an event wait with the same return "
         "and no Episode changed; a runner built on wait_events still has to read the job's state for that "
         'return. The receipt bytes stay inside the ledger (native_publication is internal custody and never '
         'enters a parent form); what a parent may be shown is native_target_descriptor: the handle, job, '
         "registry, resource, the event and its cause, never the native unit's identity. read_native_target "
         'opens the database read-only, so looking up a registration can never create a directory or a table '
         "or hand out a writable ledger, and the job service's native_event_targets only compares the stored "
         "registration with the one the job's binding implies and raises on a difference. The ledger records "
         'identity; the application authenticates who owns it. A failure the ledger declares is '
         'NativeEventLedgerError with identity_conflict or storage_failure and the references affected, '
         "raised, where the timed wait returns the service's refusal as data. Neither form chooses work, "
         'resources or credit.\n'
         '\n'
         'Numbers. The 1800-second top of a model-sized wait is the size of one wait unit, no deadline on '
         "the job; the one-second margin is a tolerance on the service's own spacing; the 24-character "
         "prefixes are name lengths; the ledger's directory is private to its owner (0700) and its database "
         "uses a write-ahead log with full synchronous writes; its 30-second lock wait is storage's own and "
         'unrelated to the reconsideration time; a notification is read up to 65536 bytes at a time and no '
         'connection is kept open. None takes a decision from an Episode: how long to keep waiting stays '
         'with the stop rule.',
 'shows': 'import asyncio, hashlib, tempfile\n'
          'from function_library.jobs.job_wait import wait_for_job\n'
          'from function_library.jobs.native_event_ledger import NativeEventLedger, native_target_handle\n'
          '\n'
          "# The plain wait: a set time, then one status request through the Episode's job service.\n"
          'class Access:\n'
          '    def check(self, ctx, handoff_ref):\n'
          "        return {'status': 'completed', 'state': 'running', 'result_available': False}\n"
          '\n'
          'class Ctx:\n'
          "    services = {'job_access': Access()}\n"
          '\n'
          "out = asyncio.run(wait_for_job(Ctx(), 'handoff_row', seconds=0))\n"
          "assert out['waited_seconds'] == 0 and out['state'] == 'running'\n"
          '\n'
          '# The variation: identity registered first, the one exit published, the wait answered from the '
          'ledger.\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    ledger = NativeEventLedger(folder)\n'
          "    identity = {'kind': 'systemd_user_service', 'unit': 'job-1.service', 'request_sha256': '0' * "
          '64}\n'
          '    handle = native_target_handle(identity)\n'
          "    ledger.register_native_target({'version': 'native_event_registration', 'handle': handle, "
          "'run_id': 'run-1',\n"
          "        'owner_episode_id': 'episode-7', 'job_ref': 'job-1', 'registry_ref': 'registry-1', "
          "'resource_id': 'host-a',\n"
          "        'native_identity': identity})\n"
          "    condition = {'version': 'event_condition', 'reconsider_at': '2000-01-01T00:00:00+00:00',\n"
          "                 'events': [{'handle': handle, 'event': 'state_changed', 'after_cursor': 0}]}\n"
          '    quiet = asyncio.run(ledger.wait_events(condition))\n'
          "    assert quiet['reason'] == 'reconsideration' and quiet['events'] == []\n"
          '    receipt = b\'{"result": "success"}\'\n'
          '    digest = hashlib.sha256(receipt).hexdigest()\n'
          "    publication = {'version': 'native_event_publication', 'event': 'state_changed',\n"
          "                   'cause': 'service_exit_receipt_committed', 'record_ref': "
          "'native_event_record_' + digest[:24],\n"
          "                   'receipt_sha256': digest, 'occurred_at': '2026-01-01T00:00:00+00:00'}\n"
          '    first = ledger.publish_native_event(handle, publication, receipt_bytes=receipt)\n'
          '    again = ledger.publish_native_event(handle, publication, receipt_bytes=receipt)\n'
          "    assert first['cursor'] == again['cursor']  # a repeated export does no harm\n"
          '    woke = asyncio.run(ledger.wait_events(condition))\n'
          "    assert woke['reason'] == 'state_changed' and woke['events'][0]['cursor'] == first['cursor']\n"
          "    condition['events'][0]['after_cursor'] = first['cursor']\n"
          "    assert asyncio.run(ledger.wait_events(condition))['reason'] == 'reconsideration'\n",
 'runs': 'python',
 'seen_in': (('jobs/job_wait.py',
              'wait_for_job: the plain wait, a sleep then one job_access.check, the reply returned with '
              'waited_seconds; its docstring keeps the action format in task.py apart from this runner and '
              'says a later runner may wait on a job event with the same return'),
             ('jobs/native_event_ledger.py',
              'the variation: native_target_handle and register_native_target (identity first, once), '
              'publish_native_event (the one exit with its original bytes, idempotent), wait_events '
              '(subscribe before reading, answer by cursor, reconsideration time), '
              '_DirectoryNotification.wait (the inotify filter and the deadline timer), read_native_target '
              '(read-only lookup), native_target_descriptor (what a parent may see); every record is checked '
              'for an exact set of fields and copied through canonical JSON, and an identical repeat is told '
              'by comparing that canonical text (and, for a publication, the receipt bytes)'),
             ('tools/bvbrc_job_child.py',
              "monitor_job awaits wait_for_job and resolves the launch's estimate on the first status that "
              "shows the end; minimum_wait and seconds_until_allowed work out the service's spacing; the "
              'prompt tells the model it chooses no wait and why'),
             ('tools/bvbrc_blast_search.py',
              'monitor_search, the same wait for a search; check_monitor holds a model-sized wait between '
              'the minimum and 1800 seconds'),
             ('tools/structure_search_child.py',
              'the same wait in a third kind of job; its action schema lets the model size the wait between '
              '0 and 1800 seconds'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_m*/task.py',
              'code sizes the wait: the monitor action is given minimum_wait as its seconds, the model only '
              'whether to check'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/task.py',
              'code sizes the wait here too (the prompt: you choose no wait)'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              'the model sizes the wait: wait_seconds in its answer, shown minimum_wait_seconds and told to '
              'wait at least that'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_msa/credit.py',
              'a check row earns only when it is new and shows the job ended; a status still running earns '
              'nothing'),
             ('records/*_evidence_native_events.py',
              'the publishing side: the exit receipt committed once as a file, then exported to the ledger '
              'from its original bytes by a step that may be repeated'),
             ('jobs/*_evidence_native_lifecycle.py',
              '_ensure_event_registration, called in start_prepared before the service is submitted and '
              'again in resume_start before release: the target is registered before any command runs, and a '
              'ledger failure becomes a coded refusal'),
             ('jobs/*_evidence_homology_jobs.py',
              'native_event_targets reads an existing registration, compares it with the one the binding '
              'implies, and never registers, exports or polls')),
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the whole path a wait is one step of: estimate, launch, leave, wait, collect, grade and '
               'learn the duration'),
              ('records/lessons/evolutionary_history_evidence_native_events/publish_native_events/a_detached_jobs_exit_event_committed_once_exported_again_and_bound_to_who_it_is_for.py',
               'the other side of the event wait: how the exit is committed once, exported to the ledger and '
               'bound to the Episode it is for'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/run_local_job/a_step_with_no_wait_blocks_and_one_with_a_real_wait_is_handed_off_through_the_same_job.py',
               'the other circumstance: a job with nothing to do until it returns runs and blocks inside one '
               'call through the same protected job'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/what_the_model_is_shown_and_what_code_decides_for_it.py',
               'an Episode where code sizes the wait and the model only decides whether to check'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/durations_learned_by_kind_and_waits_set_by_the_model.py',
               "an Episode where the model sizes the wait, and how each status request revises the job's "
               'estimate'))}
