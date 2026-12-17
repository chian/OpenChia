LESSON = {'topic': 'A stored hit of an outside program is shown or built on only after the caller is shown to have '
          'received it and each claim the record makes is derived again from what was kept when it was made; '
          'how this is done for a hit of a search received from a service, and how it was adjusted for a hit '
          'of a run on two supplied sequences',
 'use_when': "evidence taken from an outside program's output (one local alignment of a query to a "
             'reference, a match, a hit) is kept as records that say which run, which hit, which operands, '
             'where and which numbers, and a later step shows one such record to an Episode or hands it to a '
             'grading, so the record must be known to say what the kept output says, and the reader must '
             'open only records the Episode was handed',
 'files': ('task.py',),
 'says': 'The point. A stored record of one hit is never trusted for what it says about itself. Before '
         'anything of it is shown or graded, every claim it makes is derived again from what was kept when '
         "it was made (the bytes of the program's output, the request, the frozen grading of the whole "
         'result) and compared; the first claim that does not hold refuses the read with a ContractError '
         'whose code names that claim, or says that a stored part could not be read. Nothing is calculated, '
         'graded, published, fetched or run again, and nothing is repaired or guessed: the reader returns '
         'the same four things the record could have been trusted for (the observation, its source, its '
         'reference and the native HSP), now matched to each other. The cost is paid on every read: the kept '
         'output is read and parsed again each time.\n'
         '\n'
         'Receipt comes before any of it. require_permitted_hsp(observation_ref, permitted_inputs) refuses a '
         'list of received references that is not bound (None, not a list or tuple, or holding anything but '
         'non-empty text: blast_hsp_inputs_not_bound) and a reference not on the list '
         '(blast_hsp_input_not_received), before anything is read from the store. Two grants are kept apart: '
         'the scope names which sequences the Episode is working on, the received list names which records '
         'it may read, and an operand scope alone grants no record. Both are required; the scope is checked '
         'after receipt (the record, and the stretch of the original sequences its query intervals map to, '
         "must lie inside the scope: blast_hsp_outside_assigned_scope). The wiring: the Episode's task.py "
         'passes its held record references as permitted_record_refs only for the tools that read received '
         'records (RECEIVED_RECORD_READERS); the tool registry refuses a list that is there but malformed '
         '(explicit_permitted_record_refs_required) and binds it; require_permitted_hsp refuses the case the '
         'registry lets pass, no list at all. Code that authenticates a reference for its own use passes a '
         'list of that one reference (blast_hsp_facts, and blast_grading of tools/alignment_site_native.py '
         "for a hit bound to the shared projection), so there the receipt is its caller's to keep; "
         'native_blast_pairwise_hsp takes neither receipt nor scope, which its caller checks first. Where a '
         'reader returns the contents of a stored record, bind it to what the Episode received and not to '
         'what lies within its problem.\n'
         '\n'
         'What every hit must be, whichever way it was made: an observation made by a tool, of kind '
         'comparison, carrying exactly one of the two markers (native_blast for a hit of a search, '
         'native_blast_pairwise for a comparison of two supplied sequences; both at once is refused), with '
         'exactly one query operand and one reference operand, and whose identifier is the identity of its '
         "own content. An observation of a whole database search or of a database's own record is refused "
         "(the code's name for it: no biological reference is available). The entry is always found by the "
         'native ordinals the record gives (search, hit, HSP): an array address kept with the record is '
         'checked for custody but never used as an ordinal, and equal numbers never join two records. Where '
         'the reader turns native endpoints into intervals itself (one-based and inclusive, in either '
         'order), it takes them as a half-open interval counted from 0 ([min-1, max)): in the search way for '
         "a record without the shared projection (a bound record's intervals are the endpoint spans of the "
         "retained calculation), and in the paired way where the complete row's intervals are compared.\n"
         '\n'
         'The variation is in what was kept, so in what each claim is derived again from.\n'
         '\n'
         'A hit of a search received from a public service (_original_hsp of readers/blast_result_views.py). '
         'What was kept is the response bytes, the request and the submission records. The source must be an '
         'external record of the search provider this reader reads (provider ncbi_blast; a hit of another '
         'provider that carries the same marker is refused, native_blast_source_required) and its own '
         'content identity, as must the reference. The response is parsed again and checked against the '
         "request (the program, and the query's title and length where the response gives them); only the "
         "report of ordinal 0 is read, the binding submitting one query per request; the record's query and "
         "lengths must be the request's and the hit's; the reference's accession must be the first "
         "description's accession (or id) of the hit, or, where that is not a safe text (at most 200 "
         'characters, starting with a letter or digit, of a closed set of characters), a source-local '
         "identity made from the source and the hit's ordinal. The native locator (endpoints, units, frame, "
         "strand) is recalculated from the HSP and must equal the record's, as must the two operand "
         "intervals and the reference named among the measurements. Last, the request's job identifier must "
         'be among the identifiers read from the parent submission records of that provider (a parent whose '
         'bytes give no identifier is passed over; the identifier must still be found).\n'
         'Within this way there are two kinds of record. One bound to the shared projection (the whole '
         'response calculated and graded once and kept) has its intervals and every measurement required to '
         'equal what hsp_row copies, without calculating, from the entry that retained_hsp_component '
         'returns, so a hit shown alone and the same hit within the whole result cannot differ. That '
         'function runs no calculator; it proves custody first: the binding has exactly its five fields '
         '(version, grading_artifact_ref, native_artifact_ref, hit_row, hsp_row) and the expected version '
         "and names the source's own output (blast_shared_hsp_binding_conflict); exactly one retained "
         'grading of the source is the bound grading artifact (blast_shared_hsp_grading_artifact_conflict); '
         "that grading's normalized result is of the kept bytes (their hash, their parsed document, the kept "
         'request, a database search in the JSON form from the service: '
         'blast_shared_hsp_native_source_conflict); and the entry, chosen by the native hit and HSP '
         'ordinals, sits at the hit row and HSP row of the retained sheet that the binding records '
         "(blast_shared_hsp_component_address_conflict). The code's reason: a compact array address is kept "
         'for custody and never used as an ordinal, and equal scores or aliases cannot join independent '
         'native records. An older record without the binding keeps the numbers it was saved with: only its '
         'endpoints are taken from the response, no earlier scorer or division is kept and no saved number '
         'is rewritten, so immutable historical measurements keep their original meaning. A record bound to '
         'the projection whose source was made without it (blast_shared_hsp_source_projection_conflict), or '
         'one not bound whose source was made with it (blast_shared_hsp_binding_missing), is refused, so the '
         'two kinds never mix. Errors: each check raises a ValueError carrying its own code, which becomes a '
         'ContractError of that code (a ContractError raised by a step is a ValueError too and keeps its '
         'code); any other ValueError met inside, such as a response that does not parse as JSON, becomes a '
         "ContractError whose code is that error's message; a KeyError, IndexError or TypeError while "
         "reading becomes blast_hsp_native_record_invalid; values are compared with Python's equality.\n"
         '\n'
         'A hit of a run on two supplied sequences (native_blast_pairwise_hsp). There is no service response '
         'and no submission; what was kept when the run was frozen is a bundle (what was asked and what '
         'ran), the captured input and report files, one retained grading in two collections (a sheet of '
         "facts and a scores collection) and one complete row for each HSP. A record saying 'HSP 3 of hit 1 "
         "of search 0, with these numbers' is a claim about all of them at once, so the authentication is a "
         'chain of equalities: the observation equals the stored record of its id and its marker has exactly '
         "its fields; the source is the frozen run's own record and the bundle it points to agrees with it "
         '(mode, program, operand bindings, the digest of the requested job, an accession built from the '
         "digest of the bundle's identity, the finish time); exactly one retained grading of the run is "
         "among the source's artifacts and names this bundle by its digest, and the captured files it lists "
         "are the source's; the two collections are checked against each other, the record's key is the key "
         'the freezing step makes for this search, hit and HSP, and the one complete row of that key equals '
         "the one scored row and agrees with the marker and with the program's coordinate units; "
         '_selected_native finds the same hit and HSP in the saved search by their ordinals, matches the '
         "frozen numbers to the grading's components and the stored report file to its descriptor (role, "
         'format, fields, size, digest); the operands are rebuilt from the captured input files and must '
         'equal the saved ones, as must the invocation rebuilt from them, the query and reference records '
         "and the HSP's intervals. Last, the observation is built again from the complete row (the "
         'measurements chosen from it by projected_measurements, the dependencies, the intervals with their '
         "units) and its content identity must be the observation's own: that closes the chain, the record "
         'shown is exactly the record the frozen numbers produce. Codes of this file begin '
         'native_blast_hsp_; the reused identity, reference and record checks raise their own. What was '
         'adjusted against the search way: equality is exact JSON equality (same_json: same types and finite '
         "numbers, so 1 and 1.0 differ), where the search way uses Python's equality; and any ValueError, "
         'KeyError, IndexError, TypeError, OSError or UnicodeError met while reading a stored part becomes '
         'one code, native_blast_hsp_retained_record_invalid, while a ContractError already raised passes '
         'with its own. Outputs of the run that are unavailable and that this HSP does not need are left '
         'alone: only the input and report files it needs are held to custody. As the code stands, the call '
         'to _captured_paths passes three arguments (store, bundle, the files) to a function of the freezing '
         'step that takes four (a scratch folder first), so it raises TypeError, which becomes '
         'native_blast_hsp_retained_record_invalid: every paired read is refused at that step, and the steps '
         'after it are the chain the code lays out.\n'
         "Within this way the report's format is a further adjustment. A JSON report is read again and "
         'compared whole to the saved native document. A tabular report (tabular6 or tabular7) kept its '
         "numbers as text, so _tabular_native converts the lexemes of the HSP's own row again with the "
         "producer's own rules and compares: the stored file must equal the kept report text; it is cut into "
         "sections by the producer's own section reader and the marker's pointer picks one, whose text and "
         'fields must equal the saved ones; the data rows are the non-blank lines that are not comments and '
         "the HSP's ordinal indexes them, counting rows that could not be read, so an ordinal is never "
         'shifted by a bad sibling; the row is split by the declared delimiter (a tab when none is declared, '
         "the format's own), must give one value for each field, and must equal the saved row and its line "
         "number value for value; numbers are converted and names mapped by the producer's own function and "
         "table, a frames field 'q/h' is split into the two frames and must agree with any frame already "
         'read, a strand written plus or minus becomes Plus or Minus, and the result passed through the '
         "producer's own HSP builder must equal the kept HSP. The rules are the producer's own functions and "
         'tables, imported at call time, not a copy of them kept in the reader. Any other format is refused '
         '(native_blast_hsp_retained_format_unsupported).\n'
         '\n'
         'Which adjustment a designer wants. Where the evidence arrived as a response from a service and was '
         'kept as bytes with its request, derive each claim again by parsing those bytes, and prove the job '
         'was the one asked for by its submission. Where the whole result is calculated and graded once and '
         "kept, bind each hit's record to its entry of that calculation and require equality, so no reader "
         'calculates a hit again; keep records saved before such a calculation existed with the meaning they '
         'were saved with, and refuse a record that mixes the two. Where the program ran on operands the '
         'Episode supplied and its outputs were graded and frozen once by code, follow the chain from the '
         'record through the frozen run back to the captured files, and close it by building the record '
         'again. Where controlled fields were derived from text by rules, keep the original lexemes beside '
         'them and derive again with the same rules on read; a structured document is compared whole.\n'
         '\n'
         'Fixed numbers. The 200 characters and the character set are a rule for what text of a response may '
         'stand as an accession in a record, applied by code; report ordinal 0 follows from one query per '
         "request; the tab is the tabular format's own default; the projection version and the digests are "
         'identities compared for equality. No decision of an Episode turns on any of them.',
 'shows': 'from function_library.readers.blast_result_views import require_permitted_hsp\n'
          '\n'
          "require_permitted_hsp('obs-1', ['obs-1', 'obs-2'])\n"
          "for refs, wanted in ((['obs-2'], 'blast_hsp_input_not_received'), (None, "
          "'blast_hsp_inputs_not_bound')):\n"
          '    try:\n'
          "        require_permitted_hsp('obs-1', refs)\n"
          '    except Exception as error:\n'
          '        assert str(error) == wanted, error\n'
          '    else:\n'
          "        raise AssertionError('should have refused')",
 'runs': 'python',
 'seen_in': (('readers/native_blast_hsp_views.py',
              'native_blast_pairwise_hsp and _native_blast_pairwise_hsp: the chain for a run on two supplied '
              'sequences; _source_grading: exactly one retained grading of the run; _selected_native: the '
              'hit and HSP found again by ordinals and the report matched to its descriptor; '
              "_tabular_native: the tabular row converted again by the producer's rules; the wrapper folds "
              'every read failure into one code. Besides the native HSP, source and reference it returns a '
              'source_descriptor (the stored report, its format, the program version, the search, hit and '
              'HSP ordinals), the program and the query and reference lengths, which blast_grading uses'),
             ('readers/blast_result_views.py',
              'require_permitted_hsp: receipt before anything is read; _original_hsp: the checks every hit '
              'passes, the hand-off of a paired comparison to native_blast_pairwise_hsp, and the whole chain '
              'for a hit of a search; retained_hsp_component: the custody proof and the entry of the whole '
              "result's calculation; blast_hsp_facts authenticates each reference with a list of that one "
              'reference'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'RECEIVED_RECORD_READERS and execute_selected_tool: the held record references are passed as '
              'permitted_record_refs only to the readers of received records'),
             ('tools/sequence_homology_evidence_tools.py',
              "execute_async refuses a malformed list and binds it; the 'result.blast.hsp' action passes it "
              'to the reader as permitted_inputs; this is also where a hit of a search is written with its '
              'shared_projection binding'),
             ('tools/experimental_activity_evidence_tools.py',
              'the same binding of record readers to what the Episode received, in the registry of another '
              'kind of evidence'),
             ('tools/blast_search.py',
              'document, validate_identity and submission: the response parsed and matched to the request '
              'and the job identifier; native_hsp_metadata: the locator recalculated; hsp_row: intervals and '
              'numbers of the shared projection; shared_hsp_component: one entry selected by native '
              'ordinals, never by array position'),
             ('tools/alignment_site_native.py',
              'blast_grading authenticates again (native_blast_pairwise_hsp for a paired comparison; for a '
              'hit of a search only when it is bound to the shared projection, through _original_hsp with '
              'that one reference permitted) and refuses (site_native_source_conflict) when what it was '
              'handed differs from what authentication returns; for a bound hit it then hands the retained '
              'entry to the column calculation as whole_hsp_input; source_descriptor also calls '
              'native_blast_pairwise_hsp for a paired comparison; same_json and immutable_record: the exact '
              'equality and the content identity the paired chain uses'),
             ('tools/bvbrc_blast_search.py',
              'writes hits of another provider with the same marker and a shared_projection binding; this '
              "reader refuses them, since what it derives again is one provider's response and submission"),
             ('grading/sequence_homology_evidence_tool_grading_artifacts.py',
              'source_tool_grading_entries: the retained gradings of a source with their addresses, which '
              'the custody proof selects from'),
             ('records/native_blast_result_publication.py',
              '_captured_paths, _binding_snapshots, _validate_sequence, _reference and _record: the custody '
              'and identity functions of the freezing step that the paired chain reuses'),
             ('records/native_blast_pairwise_*_values.py',
              'record_key, _invocation, _hsp_values and validate_native_blast_correspondence_collections: '
              'the keys, values and collection check the freezing step made, made again and compared'),
             ('jobs/native_blast_result_*.py',
              '_input_records: the operands read back from the captured input files'),
             ('readers/blast_pairwise_result_views.py',
              "NATIVE_BLAST_METRICS['pairwise_hsp'] and projected_measurements: the numbers that rebuild the "
              'observation at the end of the paired chain'),
             ('grading/blast_grading_inputs.py',
              "_fields, _tab_number, _TAB_HSP, _TAB_INTS, _TAB_NUMBERS and _hsp: the producer's conversion "
              'rules the tabular check reuses'),
             ('tools/blast_report_collection.py', "_sections: the producer's cut of a report into searches"),
             ('records/sequence_homology_evidence_domain.py',
              'identity: the content identity each record is compared with; ContractError (a ValueError) is '
              'what every refusal raises')),
 'leads_to': (('readers/lessons/blast_result_views/read_blast_hsp/what_is_shown_of_an_authenticated_hit_a_paged_window_of_one_or_a_closed_row_of_numbers_for_many.py',
               'What is shown of a hit once it passes this check: one hit paged through its alignment with '
               'the meaning its numbers carry, or many hits as closed rows of six numbers where an '
               'unreported number is null.'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'The freezing and publishing step whose records the paired chain reads back, and the same '
               'stance applied to a whole returned publication, built again by the same code in a mode that '
               'writes nothing and compared.'),
              ('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'How the numbers that rebuild the observation at the end of the paired chain are copied from '
               'the complete row, each missing one kept with a closed reason and never made zero.'),
              ('grading/lessons/gene_context_evidence_tool_grading_artifacts/retain_tool_grading/a_tools_whole_grading_kept_beside_its_output_and_read_back_by_source.py',
               "How the grading of the whole result is kept beside the program's output and read back by its "
               'source, which is where the custody proof finds the one retained grading it requires.'))}
