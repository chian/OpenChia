LESSON = {'topic': 'What belongs to one outside service, or one application of it, is one entry the route looks up by '
          'name; its reading of a reply checks that the reply answers the job asked, for the fields the '
          'reply reports and only those',
 'use_when': 'building a route to an outside service whose work is asynchronous (submit, ask status, fetch), '
             'which other services or other kinds of job of the same service will join later, and whose '
             'replies could belong to another job or be of another search than the one asked',
 'files': ('task.py',),
 'says': 'The point: the route does what every such service needs (the one submission, the spacing, the '
         'recorded status, the results fetched once), and everything that belongs to one service or one '
         'application is a single entry it looks up by name: what a job is (a closed set of fields), how a '
         'job and its staged files become a request (refusing with ValueError a job not of the form), the '
         "requests themselves, how each reply is read, the service's states mapped to the route's, and what "
         'describe tells a deciding Episode it may ask for. A new service or application is one new entry '
         'and nothing else of the route changes. Where the route reads a result itself, reading it includes '
         'checking that it answers the job that was asked.\n'
         '\n'
         'Two forms. A protocol object, for a route that may serve several services each with its own '
         'requests: PROTOCOLS maps a service name to a class such as NcbiBlastUrlApi, which holds JOB '
         '(program, database, hitlist_size, query_file), prepare (one query sequence, as residues or one '
         'FASTA record; its hash, title and length are kept), the three requests (submission_request, '
         'status_request, result_request), the three readings (read_submission, read_status, read_result), '
         'information (the lines the service prints between its own markers, kept in the records) and '
         "describe (the protocol, the job's fields and their schema, the staged inputs, which molecule each "
         "program takes, the result files, the states). Its readings are the library's own BLAST protocol "
         'functions, so no reading of a reply is written a second time. A table entry, for one service that '
         'runs many applications through one shared way of starting, asking status and listing results: '
         "APPLICATIONS in bvbrc_job_route, each entry with 'job' (its keys, led by 'application', and "
         "'optional' keys), 'prepare', 'parameters' (from the prepared facts and the job's folder), 'native' "
         "(the call operands), 'output_file', 'bulk' (the prepared fact holding the staged text, kept out of "
         "the job's native record so the record holds the request without the input itself), 'uploads' "
         "(inputs created in the job's own folder, for an application that takes workspace paths) and "
         "'result_files' (for describe).\n"
         "Checks come from a definition, not from code written again: native_params checks an application's "
         'parameters against its own retained definition '
         '(forms/application_service_specs/original/<application>.json) and refuses an unknown parameter, a '
         'missing required one and an enum value outside the declared ones, naming each; the Homology entry '
         "goes through prepare_application instead, which holds that application's checks. prepare is where "
         "the job's form is checked against the application: Homology takes one query sequence and a program "
         'and database whose sequences are of the kind the program searches; MSA takes at least two protein '
         'sequences with distinct names (or a feature group) and the one aligner and alphabet offered; '
         'MetaCATS takes an aligned FASTA and a group file in which every sequence of the alignment is in '
         'one of at least two groups.\n'
         "States are a table too, and the service's own state is kept beside the mapped one. NCBI: WAITING "
         'is queued (an accepted, unfinished search; the service does not say whether it has begun), READY '
         'is finished also when there are no hits, FAILED is failed, UNKNOWN is unknown. The application '
         'service: queued and pending are queued, running and in-progress running, completed finished, '
         'failed and deleted failed. A state not in the table is refused as an invalid status reply, so a '
         'changed service is reported and not guessed at.\n'
         '\n'
         'Checking a reply against the request. NcbiBlastUrlApi.read_result refuses a report that is not of '
         'this job (blast.validate_identity): the program must be the one asked, and the query title (its '
         'first word) and the query length must be those sent when the report gives them; the query id and '
         'the database are not compared, because the service may give the query an id of its own (Query_1) '
         'and may resolve the database asked for to another name (nt to core_nt), and neither is a wrong '
         'job. RemoteSearches.collect applies the same check before it saves a result. '
         'validate_remote_identity is the same rule for the replies of a profile-search service: the job id '
         '(in canonical UUID spelling when it reads as one), the algorithm, the database (a nested object by '
         'its id) and, in a status reply that carries the submitted input, the single query sequence by its '
         'hash; a field the reply does not give is skipped, so an undocumented or missing field is never '
         'required, and a field given that differs is refused named for the field '
         '(remote_identity_conflict_id, _algo, _database, _input); for a finished result the checks run on '
         'its statistics, and a result that is not an object is refused. No function of the library calls '
         "it: that module's search and collect refuse the profile-search provider, whose execution belongs "
         'elsewhere. request_identity_feedback and require_hmmer_identity_version keep a stored request of '
         'that kind, recorded under another identity version than the one the code supports, from being '
         'served as if it matched: describe and jobs report it as unsupported historical, with the stored '
         'and the supported version, and it is not collectable. The BV-BRC route makes no such check of a '
         "result; there the Episode's grading checks a fetched report against the database asked "
         '(report_names_database).\n'
         '\n'
         'Fixed numbers: the database name pattern, a hit list of at least one, one query sequence, the '
         "aligners, alphabets and p-values the route offers, and the state tables are checks of a job's form "
         'and what the route supports; a value outside them is refused when the job is prepared, widening '
         'one is a new entry or a longer list, and no decision of an Episode is taken by them.',
 'shows': 'import json\n'
          'from function_library.jobs.api_job_route import NcbiBlastUrlApi\n'
          '\n'
          'protocol = NcbiBlastUrlApi()\n'
          "prepared = protocol.prepare({'program': 'blastn', 'database': 'core_nt', 'hitlist_size': 5, "
          "'query_file': 'q'},\n"
          "                            {'q': b'>q1\\nACGTACGTAC\\n'})\n"
          "print(protocol.read_status(b'QBlastInfoBegin\\n  Status=WAITING\\nQBlastInfoEnd'))\n"
          "# {'state': 'queued', 'provider_status': 'WAITING', 'has_hits': None}\n"
          "report = json.dumps({'BlastOutput2': [{'report': {'program': 'blastp', 'results': {\n"
          "    'search': {'query_title': 'q1', 'query_len': 10, 'hits': []}}}}]}).encode()\n"
          'try:\n'
          '    protocol.read_result(report, prepared)   # a report of another program than the job asked\n'
          'except ValueError as error:\n'
          '    print(error)   # blast_program_conflicts_with_selected_search\n',
 'runs': 'python',
 'seen_in': (('jobs/api_job_route.py',
              "NcbiBlastUrlApi and PROTOCOLS: one service's protocol as an object, looked up by the service "
              'name the route is configured with'),
             ('jobs/bvbrc_job_route.py',
              "APPLICATIONS, native_params and STATES: one service's applications as table entries checked "
              'against their retained definitions; the route itself checks no result against the request'),
             ('jobs/provider_jobs.py',
              'validate_remote_identity (no caller in the library); request_identity_feedback, shown beside '
              'a job by RemoteSearches._owner_state; require_hmmer_identity_version, which raises that '
              'feedback (from validate_remote_identity and _require_supported_request, neither of them '
              'called); collect calls blast.validate_identity before it saves a result'),
             ('tools/bvbrc_blast_search.py',
              "launch_search builds the Homology entry's job with homology_job and launches it through the "
              'route'),
             ('tools/bvbrc_metacats_analysis.py',
              "the MetaCATS entry's staged files and the p-values its prepare checks against"),
             ('tools/blast_search.py',
              "submission, status, document and validate_identity: the readings of the service's replies "
              'that the protocol object and RemoteSearches share'),
             ('acquisition/bvbrc_application_definitions.py',
              'prepare_application: the retained Homology definition and its checks, used by that table '
              'entry'),
             ('tools/bvbrc_job_child.py',
              'the Episodes that run one job of an application name it by its entry of APPLICATIONS')),
 'leads_to': (('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               "the route these entries plug into: one submission per job, the provider's spacing, and what "
               'is known kept and never asked again'),
              ('jobs/lessons/bvbrc_job_route/homology_job/what_the_service_accepts_is_shown_to_the_episode.py',
               'the limits of one application that the service does not publish, kept beside its entry and '
               'shown to the Episode that chooses, and the check of a fetched report against the database '
               'asked'),
              ('acquisition/lessons/bvbrc_application_definitions/prepare_application/a_request_is_checked_against_the_services_own_kept_definition_chooses_nothing_and_says_what_could_not_be_checked.py',
               "how an application's request is checked against the service's own kept definition, what an "
               'ok promises, and what the check says it could not establish'))}
