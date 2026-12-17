LESSON = {'topic': 'Grading the captured output of a finished program in a separate bounded process that reads only '
          'one saved plan, answers in files, keeps every failure beside the numbers and keeps the complete '
          'facts whatever a page asked for; and how it was adjusted to serve several programs that print '
          'different kinds of row',
 'use_when': 'the output of a finished outside program is parsed and measured by deterministic code that '
             'must stay bounded and repeatable from what was saved, a fault in one part must not hide the '
             'parts that could be graded, and a parent will ask for some rows and some measures, possibly in '
             'pages, without that changing what was graded',
 'files': ('task.py',),
 'with': ('main', 'write_json'),
 'says': 'The point: the grading is a process of its own, started with the path of one saved plan. It reads '
         'only the captured files that plan names and answers in files: the graded sheet and scores, the '
         'rows, the diagnostics and a short result manifest. It never launches the program, contacts a '
         'service, selects a resource, invokes a model or decides what comes next; collecting the native '
         'files, filling the sheet and calculating stay separate functions it only calls. Its caller writes '
         'the plan into a grading folder, starts the process under the local job policy (memory and scratch '
         'bounds, its temporary and cache folders inside the grading folder), reads the manifest and keeps '
         'the files as artifacts. So large native text and full sheets stay inside the bounded process, and '
         'since the plan stays in the grading folder the same process can be run again from it alone.\n'
         '\n'
         'The shape both processes share:\n'
         "- main takes exactly one argument, the plan's path, and stops with a message otherwise; it exits 0 "
         'whatever grading found. A failure of grading is a row of the manifest, not an exit code; only an '
         'error it does not catch (one of another kind, or one raised outside its guarded part, such as a '
         'selector it refuses) gives a nonzero exit, and the caller records that as a failure of the '
         'process.\n'
         '- Nothing that fails is dropped. The diagnostics begin with the failures already in the plan '
         '(custody faults, the failures of the sealed record, a nonzero return code of the program), and '
         'each stage that can fail adds {stage, code, record key, details} and goes on. An error of the '
         'expected kinds (ValueError, KeyError, TypeError, OSError, UnicodeError) anywhere in the grading is '
         'written as one grading failure, and the diagnostics and the manifest are still written. The '
         'manifest holds only the distinct (stage, code, record key) triples; the details stay on disk in '
         'diagnostics.json.\n'
         '- Grade everything, then select. The complete sheet and scores do not depend on the selector. The '
         "selector then names rows either by record key or by a window (offset, limit) of the family's rows "
         'in native order, with no ranking or threshold. Each selected row carries its native ordinal, the '
         'measurements asked for and the list of those the row cannot give, never filled; a record key asked '
         'for and not found is a failure. The selector is part of the request the grading folder was made '
         "for: the caller's fingerprint of the request includes it, so the same folder asked again with "
         'another selector is refused, and publishing requires the kept selector to equal the one asked.\n'
         "- write_json writes to the path with '.writing' added and then replaces the path in one step, so a "
         'reader sees the old file or the whole new one; keys are sorted, separators compact and NaN or '
         'infinity refused, so the same value is always the same bytes. The row files are written line by '
         'line with the same settings.\n'
         '- numerical_complete is true only when no failure is left.\n'
         '\n'
         'The plainer form, for a paired sequence search (the run of the paired-search file): it refuses a '
         "plan of another version; it reads one query and one reference operand and writes each operand's "
         'sequence to its own file, which the caller keeps; each search is graded alone, so a search whose '
         'sheet or calculation fails keeps its failure while the others are still graded; a segment object '
         'malformed in the native JSON keeps its ordinal as a row marked invalid instead of disappearing, '
         "and one with no calculated components is measured on its own when the program's geometry is known. "
         'It writes complete-rows.ndjson, every row of both families (each segment, and the union per '
         'search), whatever the selector says, and its publishing step chooses the rows again from that file '
         'and requires them to equal the saved selection. A measurement asked for that a selected row cannot '
         'give is also a failure (native_blast_requested_measurements_unavailable). Alternative residue '
         'correspondences, and an identity that conflicts at a correspondence, are retained scientific '
         'facts, not failures to compute: they are written to the diagnostics marked diagnostic_only and '
         'left out of the failures. The sheet, the scores and the row files are written even after a caught '
         'error, so what was graded before it is kept; the sheet and scores are checked together with their '
         'correspondence record before they are written. numerical_complete also requires that a search was '
         'parsed and that the program returned 0.\n'
         '\n'
         'The adjusted form, for profile searches (the run of the profile-search file), where one process '
         'serves seven programs in three families of row, found from the program: phmmer, hmmscan, hmmsearch '
         'and jackhmmer give protein domains; nhmmer and nhmmscan give nucleotide loci; hmmalign gives '
         'aligned sequences. What was adjusted:\n'
         '- the selector must name the family of the program, and the family says which collection of the '
         'sheet and the scores the rows come from;\n'
         "- a program's own files are used as they are: its standard error is not graded; its checkpoint "
         'files (the profile and the alignment it keeps after a round) go to the grader as checkpoints; a '
         'model the program built, and for the nucleotide programs an included alignment, stay in the bundle '
         'and are not joined to any round, so no round join is invented;\n'
         '- the grader builds a sheet for one query, so when a search had several queries the sheet is '
         'rebuilt for each query in the order of the native query stream (never the order of the sorted '
         'hits), and the scores are calculated once over all of them;\n'
         '- the inputs are parsed from their own bytes and what a caller supplied about them is kept apart '
         '(the lesson on binding a row by the input bytes);\n'
         '- there is no complete-rows file: each selected row carries, besides the measurements asked for, '
         "all the family's measurements as observation_measurements, and its locator, occurrences, "
         'iteration, strand, an invalid flag and the operand it stands on;\n'
         '- every diagnostic counts as a failure; nothing is marked diagnostic_only; a measurement a '
         "selected row cannot give is listed as unavailable and is not a failure; the plan's version is not "
         'checked;\n'
         '- after a caught error the sheet and the scores are not written (the diagnostics and the manifest '
         'are, and the manifest then names no schema);\n'
         '- numerical_complete is that grading finished and no diagnostic is left; a nonzero return code '
         'reaches it through the failures the caller put in the plan.\n'
         '\n'
         'When a designer wants which: keep a complete-rows file, as the paired search does, when later '
         'readers will want rows nobody selected without grading again; mark some issues diagnostic_only '
         'when the grading finds scientific facts that are not failures; write what was graded before an '
         'error when partial sheets are still worth keeping. Take the profile-search adjustments when one '
         'process must serve several programs whose rows differ in kind, or when the grader handles one '
         'query at a time.\n'
         '\n'
         "Fixed numbers: the only numbers are the selector's offset and limit, which are the caller's "
         'request.',
 'seen_in': (('jobs/native_blast_result_*.py',
              'run and main: the plainer form; complete-rows.ndjson, the sequence files, diagnostic_only, '
              'files written even after an error; write_json'),
             ('jobs/native_hmmer_result_*.py',
              "run and main: the adjusted form; COLLECTIONS by family, the program's own files, the "
              'per-query rebuild, observation_measurements; write_json is the same function'),
             ('grading/sequence_homology_evidence_blast_pairwise_grader.py',
              'alignment_component_artifacts and validate_blast_correspondence_instance: a segment measured '
              "on its own, and each search's correspondence checked"),
             ('records/native_blast_result_publication.py',
              '_prepare_native_blast_grading: write_json reused for the intent, plan, receipt and prepared '
              'files; the fingerprint that includes the selector, the plan with the binding snapshots, the '
              'run under run_local_job, the manifest read and the files kept as artifacts'),
             ('records/native_hmmer_result_publication.py',
              '_prepare_native_hmmer_grading: the same caller for the profile searches'),
             ('readers/blast_pairwise_result_views.py',
              'NATIVE_BLAST_METRICS, the selector and projected_measurements: the closed choice of rows and '
              'measures'),
             ('readers/hmmer_native_result_views.py',
              'family_for_program, the selector, NATIVE_HMMER_METRICS and projected_measurements'),
             ('records/native_blast_pairwise_*_values.py',
              'what a complete row holds, its record key, and the check of the correspondence record'),
             ('records/native_hmmer_*_values.py', '_join_multiple_queries: the sheet rebuilt for each query'),
             ('tools/blast_report_collection.py',
              'parse_blast_report_collection: every search and every fault'),
             ('tools/blast_pairwise_results.py',
              'populate_blast_pairwise_sheet and calculate_blast_pairwise_components, which the process only '
              'calls'),
             ('grading/hmmer_graders.py', 'grade_hmmer_native_artifacts, which the process only calls'),
             ('jobs/sequence_homology_evidence_local_jobs.py',
              'run_local_job and check_scratch_budget: the bounds the process runs under')),
 'leads_to': (('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               "the caller's side: custody of the captured files, the launch under the job policy, the "
               'folder named by the request so that another selection is another request, and what is kept '
               "of the process's files"),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               "how the kept complete rows are used: the paired search's rows are chosen again from them and "
               'compared with the saved selection'),
              ('jobs/lessons/native_hmmer_result_worker/run/a_measured_row_is_bound_to_a_record_only_by_what_the_input_bytes_show_and_what_a_caller_supplied_stays_apart.py',
               'how a measured row is tied to the input it stands on only by what the input bytes show, with '
               'what a caller supplied kept apart'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the whole path this process is one step of, from the reservation of the attempt to the '
               'graded facts'))}
