LESSON = {'topic': 'Reading the one line an iterated search prints to say it has converged: the line is kept as its '
          'exact bytes and place, nothing is inferred beyond it, every reason it cannot be vouched for is a '
          'coded issue beside it, and it is tied to its query only when the captured query file and the '
          'supplied operand agree field by field',
 'use_when': 'turning a statement an outside program prints (a single yes line, a status, a banner) into '
             'controlled data, where the line is worth something only if it comes from the right program and '
             'version, an unaltered and complete report and a run that really happened; where the statement '
             'does not name the input it is about and a description of that input is supplied separately and '
             'could disagree with the file actually used; and where a missing, cut-off, repeated or doubtful '
             'line must be reported rather than guessed',
 'files': ('task.py',),
 'says': "Point: extract_blast_tabular7_convergence reads the one line 'Search has CONVERGED!' that "
         'PSI-BLAST and DELTA-BLAST print in their tabular report, and gives back one closed extraction '
         "(schema 'blast_native_convergence_extraction') that keeps everything it was given and says what "
         "could and could not be vouched for. It reads only what the program's own source defines for that "
         "version: that line and the '# PROGRAM version' header lines. It infers no round, no membership of "
         'any sequence, no negative state and no completion of the science. The line names no query, so it '
         'is attributed to the query only when the query file the run captured holds exactly one valid '
         'protein record and the operand supplied for it agrees with that file in every field. The three '
         "files of this family are the same function line for line; they differ only in which chain's sheet "
         'they check a collection against and which module name they write into each record.\n'
         '\n'
         "What comes back: the report's and the query file's bytes as they were (base64, the text when valid "
         "UTF-8, sha256, size); the report's format, fields and delimiter as the original job declared them; "
         'the programs and versions the header lines named; one marker for every place the line occurs, with '
         'its zero-based half-open byte span (the line feed, or carriage return and line feed, included), '
         "its one-based line number, its exact text, a scope 'query' or 'unbound', and the codes of the "
         'issues that bear on it (those on the whole report raised so far and its own); one convergence '
         'record for each complete line of an acceptable report; the issues; and a status. A record says '
         'native_converged true, has no search key, carries the query operand only when the scope holds, and '
         'carries as evidence the whole report text, the source reference, the source format '
         "'ncbi_blastplus_2.17.0_tabular7' and the extractor's module, function and version, with origin "
         "'native_extractor_output'.\n"
         '\n'
         "Circumstance: the program says only 'yes', once, and nothing in its output says in which round, "
         'for which members, or that the run ended well, so the extraction does not say it either. A report '
         'with no such line gives no record at all, not a record saying false: the absence is the issue '
         "marker_absent. A line cut off at the end of the report, once it reaches at least 'Search has ', is "
         'kept as a marker with its bytes (marker_partial) and never becomes a record. A line printed more '
         'than once is kept as every marker and every record, and marker_duplicate says there were several. '
         'Every way the context is wrong is an issue with a fixed code, never a raise: the sealed record of '
         "the run does not qualify (bundle_contract_rejected); the report is not the run's one primary "
         'report, or its digest, size, format, fields or delimiter differ from the capture or the collection '
         '(report_artifact_missing, report_identity_conflict, collection_artifact_conflict); the '
         "collection's invocation or return code differs from the job and the sealed record "
         '(collection_artifact_conflict); the report is not tab-delimited tabular7 with the query and '
         'subject id fields, or the program is not psiblast or deltablast (report_format_unsupported); the '
         'report is not UTF-8 (report_encoding_invalid); a header names another program than the job ran '
         '(report_program_conflict); the header lines give no version, or one of them gives none, or a '
         "version given there or the job's engine version, when the job names one, is not '2.17.0+' "
         '(report_version_missing, report_version_unsupported); the process never started or the software '
         'seen is not the software planned (report_identity_conflict); the run failed or was not complete '
         '(native_failed, source_partial).\n'
         '\n'
         'Tying the line to its query. The operand is never built from the file: it is supplied (from the '
         "collection the report reader made) and the file is what it is checked against. The query file's "
         "bytes must be the bytes the run captured for the query input (digest and size agree with the job's "
         'descriptor, the input manifest and the capture), else query_identity_conflict, which also makes '
         'the report unacceptable. The query must be of kind sequence in FASTA; otherwise '
         'query_format_unsupported, the file is not read and the operand is not compared. The text is read '
         'as FASTA twice over: a scan of lines (an empty header, nonblank text before the first header, a '
         "sequence line with characters other than letters, '*', space or tab, each noted with its line "
         "number) and Biopython's parser with its own warnings left on; every record it yields is kept. "
         'Anything found makes query_input_invalid; a parser that raised or an empty record makes '
         'query_input_partial, and the record count is unknown (None) when the parser did not finish. '
         'Nothing is repaired or skipped. Scope needs a valid file of exactly one record; otherwise '
         "query_scope_unavailable lists the records found. The operand must have role 'query', the captured "
         "query's artifact key, record ordinal 0, molecule 'protein', a selected interval equal to the job's "
         "-query_loc (written 'a-b', one-based inclusive, held as [a-1, b], zero-based half-open) or None "
         "when the job gave none, and must be one of the collection's operands; when the file qualifies its "
         "length, and its native id and title if given, must equal the record's. Every field that disagrees "
         'is named in one query_operand_conflict.\n'
         '\n'
         "Status, and what a reader of the result must look at besides it. 'incompatible' when supplied "
         'pieces contradict each other (bundle_contract_rejected, report_identity_conflict, '
         'collection_artifact_conflict, report_program_conflict, query_identity_conflict, '
         'query_operand_conflict). Otherwise, when the report is acceptable, the scope holds and a complete '
         "line was found: 'partial' if the run failed, was not complete or a line was cut off, else "
         "'complete'. 'unavailable' in every other case. Two consequences a designer acts on: records are "
         "made whenever the report is acceptable, whatever the scope, so an 'unavailable' extraction (a "
         'query file of several records, or a query that is a profile or an alignment) can still carry '
         'records, each with query_operand None; and a repeated line does not lower the status. The sheet '
         "assembly adds an extraction's records whatever its status, so a calculation that needs the line "
         "tied to its query reads the record's query_operand, not the status.\n"
         '\n'
         'Reading choices that keep the bytes honest: the report is split at line feeds only; a carriage '
         'return before the line feed is tolerated in the body but kept in the span; nothing is normalised, '
         'so anyone can slice the same bytes at a span and see the same text. The record key is '
         "'blast-native-convergence:' and the sha256 of the JSON list of the word "
         "'blast-native-convergence', the attempt identifier the bundle carries, the report's artifact key, "
         "the report's digest and the line's start and end, so the same line of the same bytes of the same "
         'attempt always has the same key and two lines have two. A rejected bundle may still carry an '
         'attempt label; it then names only an unbound marker, never a record.\n'
         '\n'
         "The path it is a step of. In each kind of evidence's calculations file, "
         'bind_native_blast_database_convergence selects from the job and the sealed record the one report '
         'and the one query file, checks the catalog and the supplied bytes against the capture, and calls '
         'this function only when both files are available and exactly one query operand is meant; the '
         'binding keeps the extraction with a content address and runs it through the same check a saved '
         'binding meets. The binding first runs the same qualification of the sealed record as this function '
         'and raises on one that does not qualify, so on this path a rejected bundle is a refusal and '
         'bundle_contract_rejected arises only when the function is called on its own. The saved check makes '
         "each marker's key from a different list than this function does: the attempt identifier, the "
         "artifact key, the digest and the span, without the leading word 'blast-native-convergence'. The "
         'two keys therefore never agree, and the check raises '
         "native_blast_database_convergence_binding_invalid at the first marker's record_key, both when a "
         'report holding the line is bound and when such a saved binding is handed to the sheet assembly; on '
         'this path only an extraction with no marker gets through. populate_native_blast_database_sheets '
         "(each kind's metadata reader) checks the saved binding again and adds its convergence records to "
         "the 'convergence_records' of the iteration sheet, beside those from supplied payloads, whose keys "
         "are rewritten with a 'metadata-' prefix; a supplied payload may not claim origin "
         "'native_extractor_output', so only this function's output carries it. Before reading anything, the "
         'function itself calls the sheet function of its own chain with every list empty to check that the '
         'collection is acceptable to the sheet, when the invocation is psiblast or deltablast in database '
         'mode against a sequence reference.\n'
         '\n'
         'The copies. Each kind of evidence (sequence homology, gene context, evolutionary history) has its '
         "own copy that imports its own chain's sheet function and writes its own module name into each "
         "record's evidence. That chain's binding fixes the name as a constant in its closed shape of a "
         "record, so a record always says which chain made it and a record made by one chain's copy fails "
         "another chain's check. Each chain keeps its own copy, bound by its own reader and calculations, so "
         "that one chain's extractor can be tuned or replaced without changing what another chain's records "
         'say. Nothing in what is read, kept, refused or coded differs.\n'
         '\n'
         'What it raises: only what the caller got wrong, as ValueError whose first argument starts '
         "'blast_native_iteration_' and whose second is the JSON pointer of the fault (an argument of the "
         'wrong type, a value that is not finite JSON, an operand or collection whose fields are not the '
         'closed ones, a collection the sheet refuses). Faults in the source are issues; faults in the call '
         'are refusals.\n'
         '\n'
         "Fixed numbers: the line text and the one supported version '2.17.0+' are the format being read "
         "(the line is matched byte for byte because it is a fixed message that version's source defines); "
         "the extractor's version label '1' and the key's prefix are names; exactly one record and ordinal 0 "
         'are the definition of a sole query; the one-based to zero-based change of -query_loc is the '
         "coordinate convention the operand's interval is held in. No Episode's choice turns on any of them: "
         'the extraction is automatic reading code.',
 'shows': 'from function_library.records.sequence_homology_evidence_blast_native_iteration_records import '
          'extract_blast_tabular7_convergence\n'
          '\n'
          "operand = dict(role='query', artifact_key='query-file', record_ordinal=0, native_id=None, "
          'native_title=None,\n'
          "               subject_ref=None, molecule='protein', length=5, selected_interval=None, "
          'identity=None)\n'
          "collection = dict(schema='blast_report_collection', artifacts=[], searches=[], issues=[], "
          'invocation=dict(\n'
          "    execution_program='psiblast', scientific_mode='database', resource_kind='local', "
          "query_kind='sequence',\n"
          "    reference_kind='sequence', request={}, effective_options={}, operands=[operand],\n"
          '    completion=dict(native_returncode=0, producer_complete=True)))\n'
          "report = b'# PSIBLAST 2.17.0+\\n# Iteration: 1\\nSearch has CONVERGED!\\nSearch has CONV'\n"
          '# A sealed record that does not qualify: both lines are kept with their bytes and places, nothing '
          'is vouched for.\n'
          "result = extract_blast_tabular7_convergence(report, artifact_key='report-file', source_ref='ref', "
          'original_job={},\n'
          "    bundle={}, attempt_identity={}, query_contents=b'>q\\nMKVLA\\n', query_operand=operand, "
          'collection=collection)\n'
          "assert result['status'] == 'incompatible' and result['convergence_records'] == []\n"
          "assert [(m['byte_span'], m['line_number'], m['exact_text'], m['scope']) for m in "
          "result['markers']] == [\n"
          "    ([34, 56], 3, 'Search has CONVERGED!\\n', 'unbound'), ([56, 71], 4, 'Search has CONV', "
          "'unbound')]\n"
          "assert report[34:56].decode() == result['markers'][0]['exact_text']\n"
          "assert [i['code'] for i in result['issues']] == "
          "['blast_native_iteration_bundle_contract_rejected',\n"
          "                                               'blast_native_iteration_marker_partial']\n"
          "assert result['report']['native_programs'] == ['PSIBLAST'] and "
          "result['report']['native_versions'] == ['2.17.0+']",
 'runs': 'python',
 'seen_in': (('records/sequence_homology_evidence_blast_native_iteration_records.py',
              'the plainest copy: _lines keeps the bytes and spans, _fasta reads the query file without '
              'repairing it, extract_blast_tabular7_convergence checks the context, ties the scope and sets '
              'the status; it imports the sequence homology sheet and names its own module in each record'),
             ('records/gene_context_evidence_blast_native_iteration_records.py',
              "the same function line for line; only the sheet it imports (the gene context chain's) and the "
              'module it names in each record differ'),
             ('records/evolutionary_history_evidence_blast_native_iteration_records.py',
              "the same function line for line; only the sheet it imports (the evolutionary history chain's) "
              'and the module it names in each record differ'),
             ('calculations/*_native_blast_database_convergence.py',
              'bind_native_blast_database_convergence selects the one report, the one query file and the one '
              "query operand and calls its own chain's copy; the closed shape of a record fixes that copy's "
              "module name; the saved check recomputes each marker's key from the attempt identifier, "
              'artifact key, digest and span, a list without the leading word the extractor hashes, so the '
              'two keys never agree and a binding of an extraction holding a marker raises at its first '
              "marker's record_key"),
             ('readers/*_evidence_blast_iteration_inputs.py',
              'populate_blast_iteration_sheet, called with every list empty to check the collection first, '
              'and later taking the convergence records; its evidence check takes origin '
              "'native_extractor_output' only with an extractor named"),
             ('readers/*_native_blast_database_metadata.py',
              'populate_native_blast_database_sheets checks the saved binding again and adds its convergence '
              'records beside the supplied ones'),
             ('forms/native_blast_database_contracts.py',
              'validate_native_blast_database_bundle, the qualification of the sealed record whose refusal '
              'becomes bundle_contract_rejected')),
 'leads_to': (('calculations/lessons/sequence_homology_evidence_blast_sequence_database/calculate_blast_sequence_database_components/a_saved_database_search_is_worked_out_again_from_its_sheet_alone_in_stages_and_a_stage_that_cannot_go_on_leaves_a_coded_issue_and_a_status_never_a_guess.py',
               'how the files and the one query operand are chosen before this function is called'),
              ('calculations/lessons/sequence_homology_evidence_blast_sequence_database/populate_blast_sequence_database_sheet/what_is_kept_of_a_search_lets_it_be_checked_again_the_rows_are_read_again_from_the_kept_bytes_and_a_saved_binding_is_checked_from_its_own_parts.py',
               "how a kept extraction is checked again from its own parts without reading the program's "
               'output a second time'),
              ('readers/lessons/similarity_search_blast_profile_inputs/populate_blast_profile_sheet/everything_supplied_about_one_search_is_kept_as_one_closed_sheet_and_nothing_in_it_is_decided.py',
               'the closed sheet this function checks a collection against before it reads, and where its '
               'records land beside the supplied ones (the iteration sheet is taught there as the variation '
               'of the plain sheet)'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'how the sealed record every check here leans on is qualified against the plan held outside '
               'it'))}
