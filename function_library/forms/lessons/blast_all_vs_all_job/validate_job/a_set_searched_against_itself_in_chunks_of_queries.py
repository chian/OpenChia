LESSON = {'topic': 'A set searched against itself in chunks of queries: the whole set is the subject of every chunk, '
          'each job declares its slice, every chunk is measured against the same search space, and a job is '
          'named by its digest',
 'use_when': 'splitting a large all-against-all comparison (every item of a set searched against the whole '
             'set) into several jobs whose results are merged afterwards, so that the merged result means '
             'what one job would have given, each job says which part of the set it covers, a missing or '
             'overlapping part can be found, and each result is tied to the exact job that made it',
 'files': ('task.py',),
 'with': ('search_space', 'job_digest'),
 'says': 'Split the queries, never the subject. Each job of an all-against-all search runs one contiguous '
         "slice of the set's records as its query against the whole set as its subject, and declares which "
         "slice it is: the chunk's index, the number of chunks, and the first and last record it covers. "
         'Because the subject is the same whole set in every chunk, what a query finds, and the space its '
         "E-values are measured against, do not depend on which chunk it ran in, so the chunks' reports "
         'merge into one graph without changing what their numbers mean. search_space returns that space as '
         'the form declares it: the number of sequences and the total letters of the declared whole set, the '
         'same for every chunk of one run. job_digest is the digest of the validated job '
         '(native_blast_digest: SHA-256 of its JSON with sorted keys), so two jobs are the same job exactly '
         "when their digests are equal, and a chunk's report can be tied to the job that made it. Both "
         'validate the job first and raise its own errors for one that is not valid. validate_job checks one '
         "job for coherence, and each contradiction raises its own name: the subject's digest and record "
         "count are not the whole set's; the index is not below the count, or there are more chunks than "
         "records; the first and last record are out of order or past the set; the query's record count is "
         'not the length of the declared range; a single chunk is not the whole set from its first record to '
         'its last; several chunks have the whole set as their query. Beside that it checks the closed form '
         '(a set of at least two records), absolute and normalized paths, plain environment names, the '
         'environment variables the compiler owns (the temporary directories and the cache directory, which '
         'a job may not set), and the option tokens compiled from the three search numbers. The ranges of '
         'those numbers (an E-value above 0 and at most 1000, at most 100000 targets a query, at most 10 '
         'alignments a pair) bound what may be declared; within them the values are the choice of whoever '
         'builds the job. What one job cannot show is left to the merge: validate_job reads no file, so it '
         "does not prove that the query file holds the declared records (it checks only that the query's "
         'declared record count is the length of the range and, when there are several chunks, that the '
         "query's declared digest is not the whole set's), and it does not see the other jobs of the run. "
         'The chunks of one run are checked together when their graphs are merged: merge_chunks refuses '
         'chunks that disagree on the count, a repeated index and a query in two chunks; completeness, asked '
         "against the whole set's identifiers with the chunks expected and present, names the missing chunks "
         'and their queries. So a chunk that never ran shows as a missing index and the run is incomplete, '
         'never read as sequences with no relatives. Use one chunk when the set runs whole in one job; '
         'several when the run is large, since the form exists so that a large run is several jobs whose '
         'results merge. The number of chunks is declared by whoever builds the jobs, from one up to one per '
         'record; no fixed number chooses it. The two-record floor is part of what an all-against-all search '
         'is (the analysis kind is all_vs_all only for a set of at least two), not a decision of any '
         'Episode. No Episode of the library builds this form: the all-against-all tool searches its whole '
         'set in one job, against a database built from that set, so its E-values are also measured against '
         'the whole set.',
 'shows': 'from function_library.forms.blast_all_vs_all_job import job_digest, search_space, validate_job\n'
          '\n'
          "whole = 'a' * 64\n"
          '\n'
          'def chunk_job(index, query_sha, first, last):\n'
          "    return {'version': 'native_blast_all_vs_all_job', 'program': 'blastp', 'mode': 'all_vs_all',\n"
          "            'software': {'executable': '/usr/bin/blastp', 'sha256': whole, 'engine_version': "
          'None},\n'
          "            'environment': {},\n"
          "            'operands': [\n"
          "                {'role': 'query_set', 'path': f'/w/chunk{index}.fa', 'format': 'fasta', 'sha256': "
          'query_sha,\n'
          "                 'size_bytes': 10, 'record_count': last - first + 1, 'artifact_ref': None},\n"
          "                {'role': 'subject_set', 'path': '/w/all.fa', 'format': 'fasta', 'sha256': whole,\n"
          "                 'size_bytes': 20, 'record_count': 4, 'artifact_ref': None}],\n"
          "            'set': {'sha256': whole, 'record_count': 4, 'total_letters': 400},\n"
          "            'chunk': {'index': index, 'count': 2, 'first_ordinal': first, 'last_ordinal': last},\n"
          "            'parameters': {'evalue': 0.001, 'max_target_seqs': 500, 'max_hsps': 1}, 'metadata': "
          '{}}\n'
          '\n'
          "first, second = chunk_job(0, 'b' * 64, 0, 1), chunk_job(1, 'c' * 64, 2, 3)\n"
          '# every chunk is measured against the same space: the whole set\n'
          "assert search_space(first) == search_space(second) == {'sequence_count': 4, 'total_letters': "
          '400}\n'
          '# two chunks are two jobs, each named by its own digest\n'
          'assert job_digest(first) != job_digest(second) and job_digest(first) == job_digest(chunk_job(0, '
          "'b' * 64, 0, 1))\n"
          '# with two chunks, a query that is the whole set is refused by its own name\n'
          'try:\n'
          '    validate_job(chunk_job(0, whole, 0, 1))\n'
          '    refused = None\n'
          'except ValueError as error:\n'
          '    refused = str(error)\n'
          "assert refused == 'native_blast_all_vs_all_several_chunks_need_a_slice_as_query'\n",
 'runs': 'python',
 'seen_in': (('forms/blast_all_vs_all_job.py',
              'validate_job holds the coherence of the whole set, the chunk and the two operands; '
              'search_space reads the declared whole set; job_digest names the validated job'),
             ('grading/blast_all_vs_all_graph.py',
              "merge_chunks joins the chunks' graphs by the index and count declared here and refuses "
              "overlaps; completeness, asked against the whole set's identifiers, names the missing chunks "
              'and queries'),
             ('forms/native_blast_contracts.py',
              'native_blast_digest, the digest job_digest is, and the shared schema, path and option checks '
              'validate_job calls'),
             ('forms/blast_analysis_kind.py',
              'a request of this form is of the all_vs_all kind, which must equal the kind the commission '
              'declares'),
             ('tools/all_vs_all_run.py',
              'the all-against-all tool of the library: the whole set in one job, against a database built '
              'from it, with no chunks')),
 'leads_to': (('grading/lessons/blast_all_vs_all_graph/build_edges/an_all_against_all_search_read_as_a_complete_graph_weighted_by_the_score_ratio.py',
               "the other side of the split: how the chunks' graphs are joined and what is refused there, "
               'and how a missing chunk or an unsearched query makes the run incomplete rather than empty'),
              ('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               'how a valid chunk job becomes the command that runs, written by code and checked against its '
               'request'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py',
               'why a digest of the job names it, and where digests tie later steps to a request'))}
