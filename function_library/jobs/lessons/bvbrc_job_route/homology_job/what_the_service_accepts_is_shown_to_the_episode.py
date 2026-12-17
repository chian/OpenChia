LESSON = {'topic': 'What a service accepts is found by trying, written beside the route, and shown to the Episode '
          'that chooses the work',
 'use_when': 'an outside service refuses some requests without publishing why (a query too long, a database '
             'that fails), and an Episode must choose requests the service can take rather than learn each '
             'limit by a failed submission',
 'files': ('task.py',),
 'says': 'Three things of this route are limits found by trying, kept as values the Episodes read. '
         'QUERY_LETTERS_LIMIT is the longest query, in letters, that the search application was seen to '
         'accept: the service publishes no limit, so it was found by sending queries of increasing length, '
         'and one of 64,000 letters was accepted while 67,000 and longer were refused at submission (so the '
         "service's own point of refusal lies between those two). A longer sequence cannot be searched "
         "whole, so an Episode offers no search of it: feature_calling's searchable() is true only for a "
         'held sequence of a kind a program takes and no longer than the limit, and the limit itself is put '
         'in the context the deciding model sees, beside a searchable flag on each held sequence, so the '
         'limit is made apparent where the choice is made and is not met as a failed job. The route itself '
         "does not check a query's length, and the Episode's tools still take a longer sequence; only the "
         'options offered leave it out. The number takes no choice from an Episode that the service had not '
         'already refused. PRECOMPUTED_DATABASES (protein) and NUCLEOTIDE_DATABASES hold, for each database, '
         'the unit of its sequences and the file name the report names as its database; the nucleotide ones '
         'are the names seen in live searches, and the third nucleotide type (the RNA genes) is left out '
         'because the service reported its jobs failed, so a search of it is not a call that can succeed. A '
         "route's own set is the protein one; an Episode that searches another set gives it with the job "
         '(homology_job(program, database, query_file, databases)), and the route then checks the job '
         'against that set and builds the request from it (job_databases gives the set a job or its prepared '
         'facts belong to; database_set gives the value sent as the precomputed database for a name). A '
         'program is refused a database that holds another unit than the program searches. '
         'report_names_database(file_name, entry) is how a fetched report is checked to be of the database '
         "that was asked: its search_target.db, last path component, must be exactly the entry's "
         'database_file, else the report is of another database and the grading refuses it '
         '(result_of_another_database).',
 'with': ('job_databases', 'database_set', 'report_names_database'),
 'seen_in': (('tools/bvbrc_blast_search.py',
              'launch_search builds the job with homology_job; _grading checks the report against the '
              'database entry with report_names_database'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'searchable() and the context field search_query_letters_limit show the limit to the choosing '
              'model')),
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               "how the Episode that chooses turns a service's limit into its offer, so a sequence too long "
               'gets no search option and is shown with the limit'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/fetched_graded_and_turned_into_claims_in_one_go.py',
               'the go that fetches and grades a report, where a report of another sequence or another '
               'database is refused before it becomes claims'),
              ('jobs/lessons/api_job_route/NcbiBlastUrlApi/what_belongs_to_one_service_is_one_entry_and_a_reply_is_checked_against_what_was_asked.py',
               'the table entry of the search application these values sit beside, and how each '
               "application's job is checked when it is prepared"))}
