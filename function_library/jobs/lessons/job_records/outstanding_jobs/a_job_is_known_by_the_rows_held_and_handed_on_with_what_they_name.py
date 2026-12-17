LESSON = {'topic': 'A job left running is known only by the rows the Episode holds (a handoff, its checks, a '
          'closure), and those rows are handed on closed under naming, so whoever receives them can find the '
          'job again, count what is new of it and continue it',
 'use_when': 'slow work outlasts the Episode that launched it: telling which jobs are still out and owed a '
             "return, reading one job's launch, statuses and end, counting a status as progress only when it "
             "is new, and handing a job's records (or any records that point to others) up to a parent or "
             'down to a child so that nothing they point to is left behind',
 'files': ('messages/internal_summary.py',
           'messages/final_to_parent.py',
           'messages/msg_to_child.py',
           'credit.py',
           'task.py'),
 'says': 'The point. A job that keeps running after the Episode that launched it has returned exists, for '
         'every Episode, only as rows of one work table that it holds: a handoff written at the launch (the '
         "resource, the route's kind, the estimates made then, the inputs staged), a check for each status "
         'observed (the state, whether results are available, the assessment made at it), and a closure when '
         'the results are acquired or the job is cancelled. Every reader here selects only held rows, so an '
         'Episode knows the jobs it launched or was handed and no others; the service, too, acts on a job '
         'only through a held handoff row. A job is therefore carried from Episode to Episode by passing its '
         'rows, and the rows are passed closed under naming: with every held record they name, and every '
         'record those name in turn.\n'
         'Reading the jobs held. outstanding_jobs gives each job whose handoff is held and whose closure is '
         'not, in the order the handoffs came, each with its resource, kind, submission time, launch '
         'estimates, its latest check (None before the first) and record_refs, the references of its handoff '
         'and checks to pass on in custody. It looks at no state: a job the service ended as failed or lost '
         '(state failed or unknown) gets no closure, so it is still listed. Every place that decides whether '
         "a return is owed drops those: the head's outstanding_handoff_count counts a listed job only when "
         "it has no check yet or its latest check is neither failed nor unknown, and the job children's "
         'held_jobs and held_searches mark a job outstanding only with no closure and a latest state other '
         'than failed or unknown. A designer counting the jobs to come back for applies the same filter, or '
         'the Episode would owe a return to a job that will never close. For one job: handoff raises '
         'LookupError when none is held, since nothing of the job can be read without it; closure gives '
         'None, since a job not yet closed is the ordinary case; checks come earliest first, so the latest '
         'is the last; job_rows gives every held row of the table (or of one job) in the order received, '
         'window rows included.\n'
         'Counting a status once. A child commissioned to continue a job is passed back the check rows its '
         'parent already holds. Its credit earns the term for the job known ended only from a held check row '
         'that is not among those passed-back check references, shows an ended state, under until extracted, '
         'and when the job was not already known ended: a status the parent already held earns nothing '
         'again, and a status still running earns nothing at all. Each of the four children that carry a job '
         'from one commission to the next (two that run a job, two that run a search) builds its credit this '
         'way over job_rows.\n'
         'Handing the rows on. A record that points to others is of no use to a receiver given it without '
         'them. named_records says what one held record names: an artifact names nothing; a Store record '
         "names what the Store's own rule gives (a text under a key ref or ending _ref, the texts of a list "
         'under a key dependencies or ending _refs); a work-table row names what the same rule finds in its '
         'values (for a job row its reply artifact, its result references and the handoff reference of a '
         "check or closure) and, in a handoff row, also the artifacts staged as the job's inputs, which that "
         'rule does not follow by itself. Only held records are named, so naming never gives custody of what '
         'the Episode was not handed. returned_with_names takes the records chosen to go up and adds '
         'everything they name, and what those name, each once in the order met; the walk has no limit of '
         'its own and ends when every named, held record has been met. Which records go up is set by the '
         "Episode's own lists (a job child's handoff, check, closure and graded references, taken from its "
         "units' outcomes; a head's committed records); what they name is added by code. The closing runs in "
         'internal_summary, because final_to_parent receives no reader: the summary builds each returned '
         'list with returned_with_names and the return form only names the lists. Nothing a returned record '
         'names stays private to the child; a record that must stay private must not be named by anything '
         'returned. The same walk runs on the way down: msg_to_child has no reader either, so the summary '
         'keeps named_refs, named_records of every held record, and msg_to_child follows that map to pass a '
         'record with everything it names; a commission that continues a running job passes back its '
         'handoff, check and closure rows with every held record they name.\n'
         'When the other shape is right. A child that launches each of its local jobs, waits for it and '
         "fetches its files inside one unit (the service's run) never returns the jobs' rows, only graded "
         'records (still closed under naming), and leaves its parent owing nothing. A service that answers '
         'within one action is run and blocked on, not launched and checked back on, and has no rows of this '
         'kind to carry.\n'
         'Fixed numbers: none. The readers only select and sort rows, and the walk ends with the records '
         'held.',
 'with': ('job_rows', 'handoff', 'checks', 'closure', 'named_records', 'returned_with_names'),
 'shows': 'from function_library.jobs.job_records import closure, outstanding_jobs, returned_with_names\n'
          '\n'
          'class Held:\n'
          '    """A stand-in for the read-only records an Episode holds: job ledger rows and the artifacts '
          'it was handed."""\n'
          '    def __init__(self, rows, artifacts):\n'
          "        self.rows, self.artifacts = {row['id']: row for row in rows}, set(artifacts)\n"
          '    def table(self, declaration):\n'
          '        return self\n'
          '    def select(self, where=None):\n'
          '        return [row for row in self.rows.values() if all(row[key] == value for key, value in '
          '(where or {}).items())]\n'
          '    def get(self, ref):\n'
          '        return self.rows[ref]\n'
          '    def holds(self, ref):\n'
          '        return ref in self.rows or ref in self.artifacts\n'
          '    def named_references(self, ref):\n'
          '        return []\n'
          '\n'
          "estimates = {'kind': 'search', 'predicted_seconds': 600}\n"
          'held = Held([\n'
          "    {'id': 'row_1', 'job': 'a', 'event': 'handoff', 'at': '10:00', 'source_ref': "
          "'artifact_reply1',\n"
          "     'detail': {'resource_id': 'remote', 'kind': 'api', 'estimates': estimates, 'input_refs': "
          "{'query.fasta': 'artifact_query'}}},\n"
          "    {'id': 'row_2', 'job': 'a', 'event': 'check', 'at': '10:05', 'source_ref': "
          "'artifact_reply2',\n"
          "     'detail': {'handoff_ref': 'row_1', 'state': 'running', 'result_available': False, "
          "'assessment': None}},\n"
          "    {'id': 'row_3', 'job': 'b', 'event': 'handoff', 'at': '10:01', 'source_ref': "
          "'artifact_reply3',\n"
          "     'detail': {'resource_id': 'remote', 'kind': 'api', 'estimates': estimates, 'input_refs': "
          '{}}},\n'
          "    {'id': 'row_4', 'job': 'b', 'event': 'closure', 'at': '10:20', 'source_ref': "
          "'artifact_reply4',\n"
          "     'detail': {'handoff_ref': 'row_3', 'outcome': 'results_acquired', 'result_refs': "
          "['artifact_result']}},\n"
          "], artifacts=['artifact_reply1', 'artifact_reply2', 'artifact_query', 'artifact_result'])\n"
          '\n'
          '# job a has a handoff and no closure: it is out, with its latest check and the rows to pass on\n'
          'out = outstanding_jobs(held)\n'
          "assert [(job['job'], job['latest_check']['state'], job['record_refs']) for job in out] == [('a', "
          "'running', ['row_1', 'row_2'])]\n"
          "assert closure(held, 'a') is None\n"
          '# a returned check carries its handoff, the replies and the staged input with it\n'
          "assert returned_with_names(held, ['row_2']) == ['row_2', 'artifact_reply2', 'row_1', "
          "'artifact_reply1', 'artifact_query']\n"
          '# what is named but not held (the replies of job b) is left out\n'
          "assert returned_with_names(held, ['row_4']) == ['row_4', 'row_3', 'artifact_result']\n",
 'runs': 'python',
 'seen_in': (('jobs/job_records.py',
              'the readers over the held job ledger rows (job_rows, handoff, checks, closure, '
              'outstanding_jobs) and the closing walk (named_records, returned_with_names)'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              'outstanding_handoff_count: outstanding_jobs less those whose latest check shows failed or '
              "unknown; named_refs for every held record; each returned list and each claim's records closed "
              'with returned_with_names'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'outstanding_handoff_count goes up as the count of jobs left running; the selectable record '
              'lists, each closed under naming'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'OUTSTANDING_JOBS: the root reads how many jobs a head left running from that count, and the '
              'job records it returned'),
             ('episodes/gene_annotation/task.py',
              'a head whose only work left is a job left running is ended by its own controller and returns '
              "the job's records; resume_action owes it a return, marked not due, so the model may take "
              'other steps worth their cost first, and the model is told that a job still running is not '
              'evidence'),
             ('tools/bvbrc_job_child.py',
              'launch_job writes the handoff through the service and monitor_job a check (through '
              "wait_for_job; the binding's extract writes the closure by fetch); job_view (the latest "
              'handoff of the binding is the job, with its checks and closure) and held_jobs (outstanding: '
              'no closure and a latest state other than failed or unknown) read them back'),
             ('tools/bvbrc_blast_search.py',
              'held_searches: the same reading and the same filter for a search'),
             ('tools/structure_search_child.py', 'job_view and held_jobs built the same way'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_msa/credit.py',
              'the job known ended earns only from a check row not among prior check_refs that shows an '
              'ended state'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_metacats/credit.py',
              'the same term, in credit and in max_potential'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/credit.py',
              'the same term for a search'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/credit.py',
              'the same term for a search under another head'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_msa/messages/internal_summary.py',
              "handoff_refs, check_refs, closure_refs and graded_refs, each built from the units' outcomes "
              'with returned_with_names'),
             ('episodes/gene_annotation/*/*bvbrc_*/messages/final_to_parent.py',
              'the form states that every returned record list is closed under naming in the summary, since '
              'it receives no reader'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_metacats/messages/internal_summary.py',
              'the same four lists closed the same way'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/messages/internal_summary.py',
              'the same four lists for a search'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/internal_summary.py',
              'the same four lists for a search under another head'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              "named_refs for every held record, and the committed records with the searches' rows closed "
              'with returned_with_names'),
             ('episodes/gene_annotation/feature_calling/messages/msg_to_child.py',
              "_custody follows named_refs on the way down; _continued passes back a running search's "
              'handoff, status and closure rows with every held record they name'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              '_custody over named_refs, the same walk on the way down'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              "custody: the root walks named_records itself from a feature record's protein to pass an "
              'annotation head everything it reads'),
             ('episodes/gene_annotation/organism_identification/messages/internal_summary.py',
              'returned_refs: the same closing over the records it commits'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/internal_summary.py',
              "the other shape: each local job launched, waited for and fetched inside one unit; the jobs' "
              'rows are never returned, only graded records, still closed under naming'),
             ('jobs/job_wait.py',
              'the wait writes the check row through the service; the Episode holds it as its own')),
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               "the whole path these rows are read along: estimate, launch, leave, hold the parent's stop, "
               'come back, grade, and learn the duration'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "which records and facts go up at all is set by the parent's next decision; closing under "
               'naming is how the chosen records go'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/who_writes_a_commission_and_what_travels_by_reference.py',
               'the way down: what a child is told, and every record it reads passed by reference with what '
               'it names'),
              ('jobs/lessons/job_wait/wait_for_job/waiting_on_a_job_one_read_by_time_or_by_its_exit_event.py',
               'where a check row comes from: a timed wait, then one status request'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               "the other shape, for a service the Episode blocks on: the job a row of the Episode's own "
               'work table, sent, asked and fetched inside one action, with no handoff to carry'))}
