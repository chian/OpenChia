LESSON = {'topic': 'A profile search at a public service asked, polled and read as separate steps, read so that the '
          'query side is the one the algorithm makes it and every interval is zero-based and half-open, with '
          "the source's labels and thresholds left the source's",
 'use_when': "wiring a search of a public database that runs as a job on the service's side; deciding which "
             'settings of the search a caller may change, who polls and pages, and what the reader of the '
             'result needs from the request; reading the JSON of a protein or profile search into hits and '
             "aligned domains, deciding which side of an alignment is the caller's input and how the "
             "provider's coordinates are made comparable with others",
 'files': ('task.py',),
 'says': 'The search is three calls and a reader. hmmer_submit(query_fasta, algorithm, database, parameters) '
         'makes one submission; hmmer_status(job_id) and hmmer_result(job_id, page, page_size, with_domains) '
         'each make one request for one job; parse_hmmer(content, algorithm) reads a result page; '
         'hmmer_databases() lists the databases the service serves, which a caller can ask before it names '
         'one. Nothing in the client polls or pages: the one that owns the job asks for status again and for '
         'the next page. Use separate calls where the service runs the job on its side and a caller must be '
         'able to resume after a break, because the job id that came back can be kept before anything is '
         'read; a client that submitted and waited inside one call would hide that moment.\n'
         '\n'
         'What may be asked. The algorithm must be phmmer or hmmscan (else '
         'explicit_single_hmmer_search_required) and the parameters must be among a closed list (the '
         'reporting and inclusion thresholds E, domE, incE, incdomE, T, domT, incT, incdomT, threshold, '
         'popen, pextend, mx, include_taxonomy and exclude_taxonomy), else '
         'unsupported_hmmer_search_parameter; both refusals leave submission_outcome not_sent. The code '
         'gives the reason for the closed list: parameters change this one native search, and the native '
         'thresholds are the scope of its measurements, never rules that permit or forbid an annotation. A '
         'job id is parsed as a UUID before it is placed in an address (anything else is a ValueError).\n'
         '\n'
         'What the reader needs from the request: the algorithm. In phmmer the model side of the alignment '
         "is the query (the caller's input) and the sequence side is the reference; in hmmscan the sequence "
         'side is the query and the model side the reference. The code names the cost of confusing them: '
         'query coverage changes and the wrong original input receives the credit. The two lengths the '
         'provider reports, m and l, go to the same sides as the model and sequence intervals. The algorithm '
         'is in the address of the submission, not in the request field of any of the three snapshots (the '
         'submission keeps its body there: the query, the database and the parameters; the result page its '
         'page, page size and with_domains), and the result page is addressed by the job id alone; so '
         "whoever keeps a page keeps the algorithm with it, and the sequence tool's publish_hmmer_result "
         'reads it, with the subject, from the request of the snapshot it is handed.\n'
         '\n'
         'Reading. A result whose status is not SUCCESS gives back the status with no hits, so a pending or '
         'failed search is told apart from an empty one. The provider counts from one and ends inclusive; '
         'each interval comes back as [from - 1, to], zero-based and half-open (coordinate_system says so), '
         'so it can be compared with every other interval of the library. An interval that is empty, starts '
         'below zero or ends beyond a reported length raises ValueError '
         'provider_alignment_coordinates_outside_sequence, so a reader that wants one bad row to cost only '
         'itself parses a hit and a domain at a time, as the sequence tool does. The reader decides nothing '
         'for the hit: it keeps the accession as the source gave it (the linked UniProt accession, else the '
         'accession, else the native one), its name, label, taxon, organism, lineage and score, and each '
         "domain its bit score, both e-values, the identity fraction when given, and the provider's own "
         'flags of inclusion and reporting. Function and taxon are not assigned to the unknown input, the '
         'flags are measurements and not permissions, and no cutoff of the reader removes a returned match. '
         'The full native body stays in the snapshot for whatever the projection leaves out.\n'
         '\n'
         'In use: no file of this library calls the three, and jobs/provider_jobs.py drives BLAST only and '
         'refuses HMMER with hmmer_requires_api_execution_episode, so these are the transport and the reader '
         "that an Episode running the search through the service's API would join. The calls and the reader "
         'are the same code in the evolutionary-history, sequence-homology, gene-context and structural '
         'copies; the experimental-activity copy has neither.\n'
         '\n'
         'Fixed numbers: page size 50 and with_domains true are defaults of the call, which the caller sets, '
         'and a hit list of more than one page says so in page_count, which tells a reader that the first '
         'page is not the whole population. The one subtracted from each start is the difference between the '
         "provider's counting and the library's.",
 'shows': 'import json\n'
          'from function_library.acquisition.evolutionary_history_evidence_acquisition import '
          'AcquisitionError, PublicClients, parse_hmmer\n'
          '\n'
          'clients = PublicClients(ncbi_email=None)\n'
          'try:\n'
          '    clients.hmmer_submit(">q\\nMK", algorithm="phmmer", database="swissprot", parameters={"E": '
          '1e-5, "unlisted": 1})\n'
          'except AcquisitionError as error:\n'
          '    assert error.code == "unsupported_hmmer_search_parameter" and error.submission_outcome == '
          '"not_sent"\n'
          'try:\n'
          '    clients.hmmer_status("not-a-job-id")\n'
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          '    raise AssertionError("a job id is parsed first")\n'
          '\n'
          'domain = {"bitscore": 40, "cevalue": 1e-4, "ievalue": 1e-3, "is_included": True, "is_reported": '
          'True,\n'
          '          "alignment_display": {"hmmfrom": 1, "hmmto": 10, "sqfrom": 5, "sqto": 14, "m": 100, '
          '"l": 200, "identity": [0.5]}}\n'
          'payload = {"status": "SUCCESS", "page_count": 1, "result": {"stats": {}, "hits": [\n'
          '    {"index": 0, "name": "P1", "score": 50.0, "evalue": 1e-5, "metadata": {"accession": "P1"}, '
          '"domains": [domain]}]}}\n'
          'content = json.dumps(payload).encode()\n'
          'phmmer = parse_hmmer(content, algorithm="phmmer")["hits"][0]["domains"][0]\n'
          'hmmscan = parse_hmmer(content, algorithm="hmmscan")["hits"][0]["domains"][0]\n'
          'assert phmmer["query_interval"] == [0, 10] and phmmer["reference_interval"] == [4, 14]\n'
          'assert hmmscan["query_interval"] == [4, 14] and hmmscan["reference_interval"] == [0, 10]\n'
          'assert parse_hmmer(b\'{"status": "PENDING"}\', algorithm="phmmer")["hits"] == []',
 'runs': 'python',
 'seen_in': (('acquisition/evolutionary_history_evidence_acquisition.py',
              'hmmer_submit, hmmer_status, hmmer_result, hmmer_databases and parse_hmmer'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the same calls and reader; the sequence tool imports parse_hmmer from this copy'),
             ('acquisition/gene_context_evidence_acquisition.py', 'the same calls and reader'),
             ('acquisition/structural_homology_evidence_acquisition.py', 'the same calls and reader'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'has no HMMER calls and no parse_hmmer'),
             ('tools/sequence_homology_evidence_tools.py',
              'publish_hmmer_result and _publish_hmmer_rows: the algorithm and subject read from the kept '
              "snapshot's request; the page, each hit and each domain parsed one at a time so a malformed "
              'sibling costs only its own row, each row keeping its position in the native array'),
             ('jobs/provider_jobs.py',
              'search and collect refuse HMMER: hmmer_requires_api_execution_episode'),
             ('readers/hmmer_search_inputs.py',
              "the reading of a search result for grading, which keeps every row's original position")),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/each_method_is_one_lookup_that_decides_nothing_and_a_request_too_early_is_refused_with_how_long_to_wait.py',
               'the rule each of the three calls keeps: one lookup, nothing polled or retried inside'),
              ('readers/lessons/hmmer_search_inputs/iter_hmmer_stdout_queries/one_reading_adjusted_to_each_program_how_rows_are_keyed_how_much_is_held_and_which_side_is_the_model.py',
               'the same question of which side is the model in the reading of printed output, and the '
               'reader that grades this same service result'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               "how the code that owns a remote job submits once, asks at the service's pace and fetches "
               'once'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/a_remote_job_with_a_wait_is_its_own_episode.py',
               'how an Episode carries a job at a service that queues it from estimate through launch, '
               'monitor and fetch, the iterating these separate calls leave room for'))}
