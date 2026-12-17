LESSON = {'topic': 'A client of public sources in which every method is one explicit lookup that decides nothing for '
          "the Episode that calls, and a request that the source's spacing does not yet allow is refused "
          'with how long to wait, never slept',
 'use_when': 'building the code an Episode calls to fetch from public databases, literature services or '
             'search services; deciding whether such a client should page, retry, wait, pick a version or '
             'choose among replies on its own; calling a service that asks its users to space their '
             'requests, from several processes that may share one machine, and deciding who waits and where '
             'the time of the last request is kept',
 'files': ('task.py',),
 'says': 'Every method of PublicClients but pmc_files makes one request and gives back one SourceSnapshot, '
         'or raises one AcquisitionError (a ValueError when its arguments are refused before anything is '
         'sent); what to ask next, whether to try again and what a reply means stay with the Episode that '
         'calls, where feedback and credit can teach each such decision; a choice made inside the client no '
         'iteration could teach. The module states the rule: no adaptive search, annotation selection, '
         'scientific acceptance or continuation of an Episode is hidden in these clients, each call executes '
         'one requested lookup, submission, status or result operation, and what a public source says stays '
         "a statement about its own subject, not a fact about the caller's target. So no method loops over "
         'pages (the next page is a second call, made with the cursor, offset or token the caller was '
         'shown), retries, sleeps, picks the newest or best version (pmc_versions lists the versions and '
         'chooses none), or turns a failure into an empty result. The reason is the separation of getting '
         'from judging: a failure to acquire is not evidence that something is absent, so the client reports '
         'what happened and concludes nothing. Where one lookup really needs several requests that code '
         'alone varies, one method is a fixed protocol that says so and takes nothing from a reply but what '
         "the source advertised (pmc_files lists a version's objects and fetches its metadata object only if "
         'that listing named it, and gives back one PmcFiles holding the listing with the metadata, or with '
         'the AcquisitionError that stopped it, instead of raising). Where the lookup needs iterating on '
         '(trying queries, comparing what comes back), the iteration belongs to an Episode that calls these '
         'methods as steps of its goes. In use, a tool of an Episode builds one PublicClients, makes a call '
         'as one step of a go, stores the snapshot as a source, and reads it afterwards with the readers of '
         'the same file.\n'
         '\n'
         'Spacing is the same rule applied to time. blast(action) makes exactly one of submit, status or '
         "fetch (anything else is a ValueError) and runs the installed BLAST client's single-request "
         'primitives, not its loop: for fetch the ready-result primitive, because the code that owns the job '
         "has already seen the status READY and the client's own fetch would ask for status again. An "
         'observer allows one HTTP operation (a second raises), turns redirects off, and keeps from outside '
         'the client the entity bytes, the status, the headers and the request as it was prepared (method, '
         'address, headers, base64 and sha-256 of the body). The spacing the service asks for is kept in a '
         'clock file, ncbi-blast.json, in the directory the caller names (access_dir), read and written '
         'under an exclusive lock: the time of the last request, and of the last status request of each '
         'search id. A request is allowed once ten seconds have passed since any request and, for a status '
         'request, sixty seconds since the last status request of that search id. A request that would come '
         'earlier does not sleep: it raises provider_spacing_required with retry_after set to the seconds '
         'still to wait, phase local_preflight and submission_outcome not_sent, and nothing is sent. The '
         'time is written before the installed client runs and written again when it has finished or failed, '
         'with the lock held throughout, so that a slow call never leaves an early time that makes the next '
         'caller think the last contact was long ago. The snapshot says whose clock it kept: spacing_scope '
         'names the cooperating clients that use the same directory (not other programs, not the machine), '
         'and rate_clock_meaning says the clock moves on at the completion or failure of the call. '
         'blast_delay(action, rid) is the read-only side, under a shared lock: the seconds until that action '
         'may be sent, so the code that owns the job can wait before it asks, while a race is still refused '
         'by blast itself. Refusing instead of sleeping keeps the wait with the code that owns the job: '
         'jobs/provider_jobs.py writes the intent of the job first, waits blast_delay (and, before the first '
         'status, the time the service estimated), calls blast, keeps the snapshot before reading it, and '
         'never submits twice on an unknown outcome. Before anything is sent, blast also refuses with '
         'not_sent a submission with no contact (ncbi_contact_not_configured), a client with no clock '
         'directory (blast_rate_state_not_configured) and a missing installed client. The request kept in '
         'the snapshot is the public one: action, rid, program, database, hitlist_size, and the sha-256 of '
         'the query instead of the sequence.\n'
         '\n'
         "The constructor takes ncbi_email, skill_root, timeout and access_dir. The contact is the caller's: "
         'an explicit value, else the NCBI_EMAIL variable, else a saved default, and None means '
         'unconfigured; no address is inferred from who is running, it is a contact for the service and not '
         'a login, and only a BLAST submission needs it (ncbi_search and ncbi_sequence send a tool name '
         'instead; taxonomy sends neither). The smaller lookups keep the same rule: literature_search asks '
         'one page of Europe PMC results (the cursor mark "*" is the first page), literature_read takes a '
         'PMC id of PMC and digits (else ValueError invalid_pmc_identifier) and gives back its full-text '
         'XML, taxonomy fetches one taxon record, and ncbi_search asks one page from a closed list of eight '
         'databases (any other is ValueError unsupported_ncbi_database) and is paged by offset.\n'
         '\n'
         'Which copies: the rule holds in all five copies of the file. blast and blast_delay are in the '
         'evolutionary-history, sequence-homology, gene-context and structural copies; the '
         'experimental-activity copy has no search service, and so no clock. The sequence-homology copy is '
         "the one the search jobs import, so the AcquisitionError they catch is that copy's.\n"
         '\n'
         'Fixed numbers: the ten and sixty second floors are the request clock every cooperating client '
         'keeps, set in code; no choice of an Episode turns on them, and the code that owns a job can only '
         'wait longer. timeout must be a whole number above 0 (else ValueError invalid_transport_timeout) '
         'and defaults to 90 seconds: it bounds one call (the socket wait of a direct request, the run of an '
         'installed client), a guard. hitlist_size 50, program blastp and database swissprot are defaults of '
         'the call that the caller sets. max_hits 12 and max_queries 1 are passed to the installed client, '
         'whose code is not in the library; what is kept is the raw entity of its one HTTP reply, never the '
         "client's own summary.",
 'shows': 'import json\n'
          'import tempfile\n'
          'import time\n'
          'from pathlib import Path\n'
          'from function_library.acquisition.evolutionary_history_evidence_acquisition import PublicClients\n'
          '\n'
          'try:\n'
          '    PublicClients(ncbi_email=None).ncbi_search("not_a_database", "kinase")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "unsupported_ncbi_database"\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    clients = PublicClients(ncbi_email="someone@example.org", access_dir=Path(folder))\n'
          '    assert clients.blast_delay("submit") == 0.0\n'
          '    (Path(folder) / "ncbi-blast.json").write_text(json.dumps({"last_request": time.time(), '
          '"rids": {"RID1": time.time()}}))\n'
          '    assert 0 < clients.blast_delay("submit") <= 10\n'
          '    assert 10 < clients.blast_delay("status", "RID1") <= 60',
 'runs': 'python',
 'seen_in': (('acquisition/evolutionary_history_evidence_acquisition.py',
              'the module docstring that states the rule; every method of PublicClients; blast, blast_delay '
              'and the clock file'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the same code; the copy whose blast, blast_delay and error the search jobs and the sequence '
              'tools use'),
             ('acquisition/gene_context_evidence_acquisition.py',
              'the same code; its three added lookups are each one request built from a validated closed '
              'record'),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'the same code; its structure lookups are each one bounded request'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'the same rule in a copy that asks UniProt, Entrez, Europe PMC and the PMC catalog, with no '
              'BLAST and so no clock'),
             ('jobs/provider_jobs.py',
              'RemoteSearches owns the job: it commits the intent, asks blast_delay and sleeps there, then '
              'calls blast once, and never repeats a submission whose outcome is unknown'),
             ('tools/sequence_homology_evidence_tools.py',
              'builds one PublicClients and turns each snapshot a call gives back into a source; the next '
              "step is the Episode's"),
             ('tools/experimental_activity_evidence_tools.py',
              'the same use in the tools of the experimental-activity Episode'),
             ('literature/literature_subject_resolution.py',
              'asks uniprot_record or uniprot_search once for a subject and reads the snapshot it gets'),
             ('configuration/evolutionary_history_evidence_public_configuration.py',
              'ncbi_contact: the explicit value, else NCBI_EMAIL, else the saved default; no address is '
              'inferred')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               "what each call gives back, and how its reply is read under the caller's limit"),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/AcquisitionError/a_failed_lookup_is_a_code_that_carries_what_came_back_and_whether_anything_was_sent.py',
               'what a refused or failed call raises, and how not_sent differs from an unknown outcome'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'the code that owns a search job, where the waiting that the client refuses to do is done and '
               'an uncertain submission is never repeated'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/one_client_made_five_times_for_five_kinds_of_evidence_differs_only_in_the_sources_each_can_ask.py',
               'which copy of the client holds which methods, and how a copy is made for a new kind of '
               'evidence'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'when a lookup is called as one step of a go and when the iterating on it belongs to a child '
               'Episode that sums it up'))}
