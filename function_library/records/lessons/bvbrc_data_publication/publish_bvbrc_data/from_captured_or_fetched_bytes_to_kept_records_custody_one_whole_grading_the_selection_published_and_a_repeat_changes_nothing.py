LESSON = {'topic': 'From the bytes a run captured or a fetch brought back to records an Episode holds: custody '
          'checked by digest, one whole grading kept beside the bytes, only what was asked published, a '
          'result that fell short kept as partial, and the same bytes kept again change nothing; one path '
          'built four ways',
 'use_when': 'turning the output of an outside program, or the reply of a public data service, into stored '
             'records that later steps cite: the bytes must be shown to be the ones captured or supplied, '
             'graded once by code and kept whole, the receiver given only what it asked for and bound to '
             'what the run already holds, an incomplete result kept and told rather than dropped, and '
             'keeping made safe to repeat',
 'files': ('task.py', 'episode.py'),
 'says': 'Keeping a result is one automatic path, built here for four sources: show that the bytes are the '
         'ones captured or supplied, grade them by code and keep the whole grading beside the raw bytes, '
         'then publish only what was asked, bound to records the run already holds. A result that came out '
         'incomplete is kept and told as incomplete with its failures, and keeping the same bytes again '
         'names the same records and changes nothing. None of these steps chooses work, takes an Episode '
         "action or makes credit; each module's docstring leaves the fetch or capture, and whether it may be "
         'admitted, to the caller, and the cross-checks made here say only whether what was handed in agrees '
         'with itself and with what is stored.\n'
         '\n'
         'The path, as the four take it.\n'
         "1. Custody. Nothing is read from where the producer wrote it ('use retained, digest-checked paths "
         "only, never producer original paths'). For a local run (native HMMER, native BLAST) the bundle of "
         'the captured run declares every input and output file by role, format and relative path, with its '
         'digest and size; the caller supplies a retained copy of each; a copy counts only if it is an '
         'artifact of the store with the declared sha256 and size, and an input only if it is the bytes '
         'originally selected. Only those copies, copied into a scratch area the call owns, reach the '
         'grading; the record kept afterwards lists them without the scratch path. For a fetched page '
         '(BV-BRC data) the other pages and metadata supplied beside it must be exactly the set the '
         'selection names, compared by digests of plain JSON, before anything is read, and each supplied '
         "page's binding must carry the collection and native sha256 of the sheet it comes with; nothing is "
         'looked up to fill a gap. For a retrieved page bound to records (UniProt) the caller checks the '
         "retained bytes first, and the binding requires the artifact reference to be the page's own "
         'sha256.\n'
         '2. One grading, by code, kept whole. A local run is graded in one process of its own under the '
         "caller's LocalJobPolicy, with a scratch budget check before the launch (check_scratch_budget's "
         'docstring: not a reservation; the process monitor stays the authority while it runs) and TMPDIR, '
         "TMP, TEMP and XDG_CACHE_HOME pointed inside the job's own folder, so all it writes is in one "
         'folder the job owns. The process parses what the run captured: it reads only the plan and the '
         'copies, and never launches the program again, a service or a model (the docstring of each grading '
         'process). The complete sheet and scores are kept as artifacts whatever was asked, the selected '
         'rows beside them, and two gradings are retained in envelopes beside the bundle '
         '(retain_tool_grading): one that does not depend on the request (sheet, scores, captured files) and '
         "one that adds the selector, the selected rows, the failures, completeness and the process's "
         'receipt. The source record of the run, published afterwards by acquisition, names the first among '
         'its auxiliary artifacts. A fetched page is graded in the call that keeps it (the counts of the '
         "page, the fractions of a facet over the same response's exact document count, the join the "
         "selection's family needs), validated against the PublishedGrading form, and kept whole, not cut to "
         'the projection asked for.\n'
         '3. Kept once per request. A local preparation works in a folder of its own under the directory the '
         'caller names. intent.json, written first, holds a fingerprint: the digest of the bundle, its '
         'reference, the captured files, the resource policy and the selector together, so the same run '
         'under other limits or for another selection is another request. prepared.json, written last, is '
         'the record returned. A later call finds no folder and does the work; or a folder of another '
         'fingerprint, and raises; or the same fingerprint without prepared.json, and raises, because the '
         'first preparation was interrupted (the docstring: an interrupted preparation is recorded instead '
         'of silently retried); or the same fingerprint with prepared.json, and returns it after checking '
         'that its artifacts are still in the store, grading nothing again. Each file is written whole or '
         'not at all (a temporary name, then a replace), with sorted keys and no NaN, so the same value is '
         'always the same bytes.\n'
         '4. Publish the selection, bound to what the run holds. Only the rows the selector names (by record '
         "keys, or by an offset and a limit in the family's native order, never by a ranking or a threshold) "
         'are published, each as an observation on the held subject with a reference for each other operand; '
         'the receiver gets those rows with their references and status, and the sheets and scores stay '
         'retained beside them. Another selection of the same run is another request: it is prepared in a '
         "directory of its own and graded there ('a different request needs its own acquisition directory'). "
         'An operand parsed from the original input (the profile or the other sequence) goes in as a source '
         "reference, 'never a new target' as the code's comment says. A fetched page is kept as one source "
         'record (the provider, the url, the raw bytes, a request record, the grading as an auxiliary '
         'artifact, the time of retrieval) inside one transaction, and its receiver is handed references and '
         'a status, not sheets; what was asked is read later from the kept grading. A retrieved page is '
         "bound row by row to the stored references by each row's ordinal, and the whole native row is kept "
         'beside the narrower stored reference.\n'
         '5. Short, and repeated. A result that fell short is kept: the BV-BRC publication returns status '
         "'partial', requested_projection_complete false, the failures and a feedback of category "
         "'representation', and keeps even a response that could not be parsed, with its bytes and failures; "
         'a local preparation returns its record even when every step failed, numerical_complete false and '
         'the failures saying where, a missing artifact as None. Repeating changes nothing because every '
         "record is named by its content: the store's put names a source, reference or observation by the "
         'identity of its kind, origin and body and inserts it only if absent, so the same record put again '
         'is the same record. The BV-BRC publication says so in what it returns: it asks the store first, '
         'changed_record_refs is empty when the source was already kept, and its operation reference is the '
         "identity of the caller's key, the service, the effective request and the hash of the snapshot. In "
         'the UniProt binding two rows with the same content share one stored reference, and the ordinal in '
         "each anchor keeps the rows apart ('preserving the existing deduplication of identical "
         "references').\n"
         '\n'
         'What differs, and when a designer wants each form.\n'
         '- BV-BRC data (publish_bvbrc_data): one call checks the supplied inputs, grades, keeps everything '
         'in one transaction and reports the status. Build it so when a reply comes at once, is graded '
         'together with other kept pages supplied beside it, and the grading is cheap enough to make in the '
         'keeping call.\n'
         '- Native HMMER and native BLAST: preparing and publishing are two calls; the grading runs in a '
         'bounded process and is kept in a folder its request names. Build it so when the grading is costly '
         'enough to need its own allocation of memory and scratch and the same result may be asked again (a '
         'resumed run, another selection of the same result). BLAST is the stricter of the two: before '
         'grading it compares the bundle with its stored copy and revalidates it against a plan made from '
         'the bundle alone (validate_original_bundle), touching no path of the original attempt; it '
         'snapshots the held records the operands were bound to, so the grading process can compare them '
         'with the captured inputs; on a repeat it refuses when a failure appears that the saved record did '
         'not have (a captured file changed since) and checks that the kept sheet and scores still agree; it '
         "accepts the process's manifest only of the expected kind and with a sheet and scores that agree, "
         'and calls the result complete only when sheet, scores, selected rows and complete rows were all '
         'kept; and it also keeps the complete rows and the two sequence texts, so its publication can '
         'choose rows again from frozen data and make a new reference from the retained sequence of an '
         "operand. The HMMER preparation, on a repeat, checks only that the saved record's artifacts still "
         'exist, and a reference it makes for an operand carries no sequence (a family reference for a '
         'profile or an alignment, with no length or molecule; a protein or sequence reference with its '
         'length and molecule otherwise). HMMER publishes an observation for every published row (kind '
         'alignment for aligned sequences, profile_match otherwise); BLAST publishes a comparison only for '
         "an alignment-segment row, a union row being 'a view of the same source/HSPs, not another "
         "scientific record': a union row is still bound, checked and returned with its reference, but makes "
         "no observation and adds nothing to the publication's list of records. Each observation carries "
         'every measure of the family the row has, not only those asked, and a marker of program, row and '
         'bundle by which it can be found in the frozen run again.\n'
         '- UniProt (bind_uniprot_publication): the step that stores the references is its caller (the '
         'import of a retained page); the binding is pure, reading no artifact and writing nothing, and '
         'returns the publication that ties each stored reference to its place in the retained page. Build '
         'it so when reading a source and storing what it said are separate steps and the stored form is '
         "narrower than the source's.\n"
         '\n'
         'Fixed numbers. None takes a decision from an Episode: the memory and scratch limits are the '
         "caller's policy; an operand's accession is kept when it has the form of an accession of up to 200 "
         'characters and is otherwise a name made from its artifact, role and ordinal, and a label is cut at '
         '512 characters, which are cuts of stored text. The BV-BRC path has no number of its own.',
 'seen_in': (('records/bvbrc_data_publication.py',
              'publish_bvbrc_data: the whole path in one call; _publication_inputs is the custody of the '
              "supplied set; the source body, the existed check (only the store's 'unknown_reference' means "
              'not yet kept; any other error is raised) and changed_record_refs are the repeat that changes '
              'nothing; status and feedback tell a partial result'),
             ('readers/bvbrc_data_readers.py',
              'parse_data_snapshot reads the snapshot into the sheet that is graded; validate_data_sheet '
              'checks each supplied page'),
             ('calculations/bvbrc_data_calculators.py',
              'the counts of a page, the fractions of a facet and the counts of a feature-sequence join, '
              'worked out by code from the sheet'),
             ('readers/bvbrc_data_feature_sequences.py',
              "the join made when the selection's family is feature_sequence"),
             ('readers/bvbrc_data_molecular.py',
              "the rows made when the selection's family is molecular_experiment"),
             ('forms/bvbrc_data_schema.py',
              'PublishedGrading and PublicationInputs, the forms built and checked here, and json_digest, '
              'the one digest every comparison uses'),
             ('records/native_hmmer_result_publication.py',
              '_captured_custody and _captured_paths: custody by digest and scratch copies; '
              '_prepare_native_hmmer_grading: the folder, intent, plan, bounded process, the two retained '
              'gradings, prepared written last; publish_selected_native_hmmer_rows: the selected rows read '
              'and published each with an observation'),
             ('records/native_blast_result_publication.py',
              'the same two calls, stricter: _original_bundle, _binding_snapshots, the repeat that compares '
              'failures and rechecks sheet and scores, the manifest check, complete rows and sequence texts '
              'kept; _reference makes a new reference from the retained sequence; only pairwise_hsp rows add '
              'a comparison'),
             ('records/uniprot_publication.py',
              'bind_uniprot_publication: the pure binding by ordinal that keeps each native row whole beside '
              'its stored reference'),
             ('tools/sequence_homology_evidence_tools.py',
              '_import_uniprot: stores one reference per row it can represent, collects them by ordinal and '
              'calls the binding'),
             ('acquisition/native_blast_acquisition.py',
              'validate_original_bundle and publish_original_source: the bundle check made before grading, '
              'and the source record that names the request-independent grading'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              "the source payload of a captured HMMER run, which names the prepared record's "
              'request-independent grading among its auxiliary artifacts'),
             ('jobs/native_*_result_*.py',
              'the bounded grading process each local preparation starts, reading only the plan and the '
              'scratch copies'),
             ('jobs/sequence_homology_evidence_local_jobs.py',
              'LocalJobPolicy, check_scratch_budget and run_local_job: the limits that are part of the '
              'fingerprint and bound the process'),
             ('grading/*_tool_grading_artifacts.py',
              'retain_tool_grading: the envelope every kept grading is stored in'),
             ('gene_annotation_episode/state.py',
              'Store.put: a record is named by the identity of its kind, origin and body and inserted only '
              'if absent; Store.transaction rolls back everything inside it on an error')),
 'leads_to': (('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'how each joint of this path is checked by making the value again from what is kept, and a '
               'returned publication rebuilt in a mode that writes nothing and compared whole'),
              ('records/lessons/native_hmmer_result_publication/publish_selected_native_hmmer_rows/a_fault_of_the_request_raises_and_a_fault_found_in_the_material_stays_with_the_part_that_depends_on_it.py',
               'which faults of a request raise and keep nothing, and how a fault found in the material is '
               'kept as a failure with the file, row or selected field it belongs to'),
              ('grading/lessons/gene_context_evidence_tool_grading_artifacts/retain_tool_grading/a_tools_whole_grading_kept_beside_its_output_and_read_back_by_source.py',
               'how the whole grading is kept as one artifact beside the bytes it grades, named in the '
               'source record and read back by source without grading again'),
              ('readers/lessons/hmmer_native_result_views/validate_native_hmmer_result_selector/a_receiver_picks_families_rows_and_measures_in_a_closed_selector_refused_unless_the_run_behind_it_could_hold_them.py',
               'the closed selector that names which rows and measures are published, refused before any '
               'work when the run behind it could not hold them'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the whole life of one local attempt, from its reservation to the graded facts, of which '
               'preparing and publishing are the last steps'),
              ('acquisition/lessons/api_bvbrc/BVBRCDataService/a_search_service_that_answers_at_once_is_one_fixed_path_prepared_whole_sent_as_saved_kept_as_it_came_and_never_asked_twice_for_the_same_page.py',
               'the fetch that comes before this path for a service that answers at once: the request '
               'prepared whole and kept, sent once as prepared, the reply kept as it came, and a result '
               'asked for again answered from the reply already held'))}
