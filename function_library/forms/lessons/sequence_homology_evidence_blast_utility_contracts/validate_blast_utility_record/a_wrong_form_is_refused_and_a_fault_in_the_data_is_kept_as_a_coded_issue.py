LESSON = {'topic': 'A wrong form is refused with one stable code; a fault in what an outside program or source gave '
          'is kept in the record as a coded issue with its stage and place, never raised and never settled',
 'use_when': 'designing the form of what a tool brings back from an outside program or source that can fail '
             'in many ways (it does not start, exits non-zero, writes half a file, prints a line nobody can '
             'read, reports two numbers that disagree, leaves a check undecided), when the result must still '
             'be kept and read later, and a mistake in how the record itself was written must be told apart '
             'from a fault in the data it holds',
 'files': ('task.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'A form answers two kinds of fault in two ways and keeps them apart. A fault in what was written '
         'down (a key the form does not have, a choice outside its list, a returncode on a run that never '
         'started, two parts of the record that contradict each other) is refused at once: one error whose '
         'text is one stable code, the first fault found, nothing kept and nothing repaired. A fault in what '
         'the outside program or source gave is not raised: it is written into the record as an issue row, '
         'and the record stays valid. The module docstrings say it in these words: native errors belong in '
         "qualified partial records, and a caller's schema or relationship errors raise; schema errors are "
         'caller errors, native-data errors live in the retained checks and failures; the fluorescence '
         'refusal is for a malformed caller or saved-data contract, rather than bad native data. So a run '
         'that went wrong still reaches the record, and the step that reads it can see what was got and what '
         'went wrong.\n'
         '\n'
         'An issue row has three parts in every member: a code that names the particular fault (an ambiguous '
         'chain is a different code from a missing one, a non-zero exit from a failed start), the stage it '
         'arose in, and where it was seen, as keys that are null when they do not apply (the file '
         'occurrence, the record key, the line, the structure, position, atom, gate or channel). The code is '
         'read by code, so a reader tells faults apart without reading prose.\n'
         '\n'
         'Unknown is kept apart from failed. An observation (a check) says pass, fail, unknown or '
         'not_applicable; in the BLAST utility form a fail or an unknown must carry a reason, which is one '
         'of the failure codes (the integrity reader says fail, with native_integrity_failure, only when the '
         'program reported a failure, and unknown, with semantic_validation_unavailable or '
         'dependency_unavailable, when it cannot tell: a parser that succeeded is never an integrity result, '
         'and a check that could not be made is never evidence of corruption; a record whose scope is a '
         'sample may never carry a full-check pass), so a check that could not be made is counted neither as '
         'a pass nor as a failure; an observation that the run passed is refused when the recorded outcome '
         "is not 'succeeded'. The masking check has the same four statuses, but its reason may be null "
         'whatever the status. A limit that does not stop a value being used is a third grade, a '
         'qualification: the protein structure form keeps a closed list of them beside the issues, and a '
         "fluorescence cell may be 'qualified' as well as 'present' or 'unavailable'.\n"
         '\n'
         'The state of the whole follows from its issues and is checked, not chosen. Most records may say '
         'complete only when they carry no issue: an exact mask, a complete native mask record and a '
         'complete parse carry no failure (a masking output record may still be complete with failures; only '
         "exact_mask forbids them); an extracted VDB row called complete has none, and a VDB extraction's "
         "complete_selection has no failure at the top; a BLAST projection is 'available' exactly when it "
         "has no failure and 'unavailable' only with one; a protein run bundle is 'complete' only with "
         'returncode 0, every promised file present and no failure; a fluorescence projection is '
         "'calculated' only with no issue and every cell present. The inspections do not tie complete to "
         'having no failure: a VDB inspection may say complete when both its streams are complete, the '
         'writer closed and the inventory complete, and a plain inspection when its output is complete, even '
         'with a failure recorded (the failure a repeated field requires, for one). Where a whole is made of '
         'parts, its state is worked out again from them and a record that states another is refused: a '
         "fluorescence page that covers its whole selection is 'unavailable' when every cell is, 'partial' "
         "when any issue or any cell not present is there, else 'calculated'; a protein projection with "
         'nothing left out may not say complete when any selected value is missing or unavailable or a row '
         'carries selected_field_unavailable, and must say invalid when a value is invalid.\n'
         '\n'
         'A conflict between facts the program reported is kept with both facts and qualified, never settled '
         'by picking one. Each reported field keeps its value or a missing reason (never both, never '
         'neither), its unit and its place in the output (a line or a JSON pointer); the VDB inspection has '
         'nine such fields, each with one unit and one meaning, none of them a search denominator or a '
         'confidence. In the plain database inspection and the record of a built database, a residue count '
         "whose unit is neither the molecule's own nor 'symbols', two counts or format versions of the same "
         'field that differ (values marked approximate are left out of this), or a built database whose '
         'format version is not the one asked for, requires one of the failures database_metadata_conflict, '
         'database_kind_conflict or incompatible_database_format. In the VDB inspection every repeat of a '
         'field name requires a failure: database_metadata_conflict when the repeats differ in value or '
         'unit, duplicate_native_identity when they agree; the validator neither picks a value nor drops a '
         'repeat, and the average the program reports is never worked out from the other fields.\n'
         '\n'
         'What was adjusted between the members, and when a designer wants it.\n'
         "- Whether the form requires the issue when the record's own facts show the fault. The VDB branches "
         'go furthest: a failed outcome requires native_nonzero_exit if the program started and '
         'native_start_failed if it did not; a writer not closed requires output_writer_not_closed; an '
         'incomplete inventory requires output_inventory_incomplete; each of the output and error streams '
         'that is not complete requires output_completeness_unestablished or output_missing naming that '
         'stream; in an extraction, a sequence whose symbols are not valid requires sequence_symbol_invalid, '
         'a reported length that differs from the count requires sequence_length_conflict, and a row that '
         'matches more than one member requires supplied_binding_conflict at stage association with its '
         'record, file and line. Without the failure the record is refused (native_outcome_unqualified, '
         'capture_unqualified and the like). The plain BLAST branches check that the outcome is coherent but '
         'require a failure only where a count is null (any code), where reported facts conflict, and where '
         'a projection is unavailable. The masking form requires a failure for an input whose length is '
         'unknown, allows only empty_sequence, and only at length 0, on one whose length is known, and '
         'requires maskinfo_binary_reader_unimplemented for the binary encoding it cannot read. The protein '
         'run bundle requires a failure naming the artifact role of every promised file that is absent, and '
         'failures when no command ran, no returncode came back or the status is not complete. The '
         "fluorescence event form requires no issue anywhere: it checks each issue's code and stage and, "
         "when the sheet's indexes are given, that every key the issue names exists in the sheet. Requiring "
         'the issue is the adjustment to make where a later step is to find every shortfall in the list of '
         "failures alone, without reading the outcome's flags: a shortfall can then not be left for the "
         'reader to infer from a missing file or an empty list.\n'
         '- Whether the list of codes is closed. The protein (IssueCode), fluorescence (_ISSUE_CODES) and '
         'BLAST utility (FAILURE_CODES) forms accept only a code of their list, so adding a kind of fault '
         'means adding a code to the form, and a code a reader invents is refused. The masking form checks '
         'only that a failure code, a check name and a reason are machine words ([a-z][a-z0-9_]*), with the '
         'stages still a closed list, so its reader can name a new fault without a change to the form.\n'
         '- What a refusal is made of. The protein form refuses with codes of the same IssueCode list its '
         'issues use (conflicting_identity, map_not_injective, metadata_join_conflict), so a refused record '
         'and a recorded issue speak the same words; there a disagreement inside a supplied record is '
         'refused, while the separate list of qualifications holds uncertainty_join_conflict, which a record '
         'may carry and still be valid. The fluorescence form keeps a second closed list for refusals: '
         'FluorescenceContractError is a ValueError carrying one code, and asked for any code outside its '
         'list (an issue code included) it raises a plain ValueError instead, so the two lists cannot be '
         "mixed. The BLAST, VDB and masking forms raise ContractError with the text 'blast_utility_' or "
         "'sequence_masking_' and a stable word; the copies made for other kinds of evidence raise the very "
         'same class, so a refusal is told apart by that prefix, not by its class.\n'
         '- Whether combining parts may lose an issue. The masking sheet refuses a sheet that does not hold '
         'again every check and failure of its input records and its parsed output and statistics '
         '(lost_input_diagnostics, lost_output_diagnostics), and a native parse every failure of its records '
         '(lost_native_diagnostics); a fluorescence projection must hold every issue its cells cite, and '
         'when it covers the whole selection exactly their union, each once. The BLAST, VDB and protein '
         'forms check each list where it stands and do not check this. Make the adjustment where the step '
         'that reads the whole is not shown the parts.\n'
         '- Whether each issue says what it does to the page: in the UniProt form each issue carries an '
         "effect, and the worst effect gives the page's state (see where this leads).\n"
         '\n'
         'No number here takes a decision from an Episode: the code lists, the stages and the order of the '
         "states are the form's vocabulary and the rule by which a state is derived.",
 'shows': 'from function_library.forms.sequence_homology_evidence_blast_utility_contracts import '
          'validate_blast_utility_record\n'
          'from function_library.forms.sequence_homology_evidence_sequence_masking_contracts import '
          'validate_sequence_masking_record\n'
          'from function_library.forms.fluorescence_event_contracts import FluorescenceContractError\n'
          '\n'
          'def refused(call, *args):\n'
          '    try:\n'
          '        call(*args)\n'
          '    except ValueError as error:\n'
          '        return error\n'
          '\n'
          '# the program failed: that is data, and the failure row is valid\n'
          "failure = {'stage': 'native', 'code': 'native_nonzero_exit', 'occurrence_id': None, 'record_key': "
          'None,\n'
          "           'line_number': None, 'native_returncode': 2}\n"
          "assert validate_blast_utility_record('UtilityFailure', failure) == failure\n"
          '# the row was written wrong: refused with one stable code\n'
          "assert str(refused(validate_blast_utility_record, 'UtilityFailure', {**failure, "
          "'native_returncode': None})) == 'blast_utility_failure_returncode'\n"
          "assert str(refused(validate_blast_utility_record, 'UtilityFailure', {**failure, 'code': "
          "'it_broke'})) == 'blast_utility_schema_invalid'\n"
          '# unknown is kept, with its reason\n'
          "check = {'name': 'native_integrity', 'status': 'unknown', 'subject_refs': [], 'method': "
          "'native_sample_check',\n"
          "         'reason': 'sampled_check_scope', 'evidence_occurrence_ids': []}\n"
          "assert validate_blast_utility_record('ValidationObservation', check)['status'] == 'unknown'\n"
          "assert str(refused(validate_blast_utility_record, 'ValidationObservation', {**check, 'reason': "
          "None})) == 'blast_utility_observation_reason'\n"
          '\n'
          '# an input record that could not be measured is kept only if it says why\n'
          "occurrence = {'occurrence_id': 'occ', 'direction': 'input', 'role': 'sequences', 'ordinal': 0, "
          "'artifact_ref': 'a',\n"
          "              'sha256': '0' * 64, 'size_bytes': 10, 'completeness': 'complete'}\n"
          "record = {'record_key': 'occ#/records/0', 'occurrence': occurrence, 'record_ordinal': 0, "
          "'byte_offset': 0,\n"
          "          'native_header': '>x', 'molecule': 'dna', 'original_sequence': 'AC?T', "
          "'normalized_sequence': 'AC?T',\n"
          "          'length': None, 'checks': [], 'failures': []}\n"
          "assert str(refused(validate_sequence_masking_record, 'InputRecord', record)) == "
          "'sequence_masking_invalid_input_without_reason'\n"
          "said = {'stage': 'input', 'code': 'sequence_symbol_invalid', 'occurrence_id': 'occ', "
          "'record_key': 'occ#/records/0', 'line_number': 1}\n"
          "assert validate_sequence_masking_record('InputRecord', {**record, 'failures': [said]})['length'] "
          'is None\n'
          '\n'
          '# a refusal code and an issue code are two lists that cannot be mixed\n'
          "assert FluorescenceContractError('invalid_gate').code == 'invalid_gate'\n"
          "error = refused(FluorescenceContractError, 'channel_missing')\n"
          "assert type(error) is ValueError and str(error) == 'unknown fluorescence contract error code'",
 'runs': 'python',
 'seen_in': (('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'the module docstring states the split; FAILURE_CODES and _FAILURE are the closed failure row '
              '(stage, code, occurrence, record key, line, returncode) and _OBSERVATION the check with pass, '
              'fail, unknown or not_applicable; _failure, _observation and _diagnostics tie them to the '
              "record (a line needs its file, a failure's returncode must equal the outcome's, a record key "
              "must name a record or an unreadable row '<occurrence>#/records/<n>' with native_row_invalid "
              'or native_document_invalid and a line); _metadata_relationships qualifies conflicting facts; '
              '_projection is available exactly without failures; _require is the one refusal'),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'the adjusted branch: _result_context requires the named failure for a failed outcome, an open '
              'writer, an incomplete inventory and each incomplete stream; validate_vdb_sequence_extraction '
              'requires the named failure for invalid symbols, a length conflict and a row bound to several '
              'members, and lets a complete record carry none; validate_vdb_database_inspection requires a '
              'failure for every repeated field name'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              'the module docstring states the split; _failure and _check take machine words for code, name '
              'and reason with a closed list of stages (input, parse, association, native, statistics, '
              "calculation, custody); an input record's failures must carry its own key and file and the "
              "stage input, while a native parse's failures carry no input record key; the form chooses no "
              "default, and a masking program's parameter left null stays null (the conversion's parameters "
              'may not be null); _input_record requires a failure for an unknown length; _native_mask_record '
              "and _blast_maskinfo_parse allow 'complete' only without failures and _mask_record allows "
              'exact_mask only without failures; _sheet and _blast_maskinfo_parse refuse a whole that lost a '
              "part's diagnostics"),
             ('forms/*_evidence_sequence_masking_contracts.py',
              'the copies for the other kinds of evidence; only import lines differ, and the ContractError '
              'each imports is the one class of gene_annotation_episode/domain.py'),
             ('forms/*_evidence_blast_vdb_utility_contracts.py',
              'the copies of the VDB branches for the other kinds of evidence; only import lines differ'),
             ('forms/fluorescence_event_contracts.py',
              'FluorescenceContractError and _ERROR_CODES are the refusals; _ISSUE_CODES, _STAGES (input, '
              'parse, domain, gate, calculation, projection) and _LOCATORS (source, sample, domain, channel, '
              "event ordinal, gate, control) are the issue row that _issue checks, and given the sheet's "
              'indexes each locator must exist in it; a cell holds its state (present, qualified, '
              'unavailable) and its issues'),
             ('forms/fluorescence_result_contracts.py',
              'validate_fluorescence_projection works the status out again from the cells and their issues '
              "and requires the projection's issues to hold every issue a cell cites"),
             ('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'StructuredIssue with IssueCode, IssueField and the twelve stages; issue() builds one row with '
              'null keys where they do not apply and a deep copy of the position (no file of the library '
              'calls it); Qualification is the separate list of limits; records carry their issues beside '
              'their values (parse, sequence, correspondence, fit, evaluation, calculation) with a state of '
              'complete, partial, unavailable or invalid; the validators raise ValueError with codes of the '
              'same IssueCode list'),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              'the same code for structural homology evidence; only two import lines differ'),
             ('forms/native_protein_structure_contracts.py',
              'validate_protein_structure_bundle: an absent promised file needs a failure naming its '
              'artifact role, a run with no command or no returncode or a status not complete needs '
              "failures, and 'complete' needs none"),
             ('readers/protein_structure_result_views.py',
              "_selected_state derives a projection's state from its rows (invalid, then partial, then "
              "unavailable, else complete), counting a row's selected_field_unavailable issue as missing; "
              "when nothing was left out, the projection check refuses 'complete' where the rows say "
              "otherwise and any state but 'invalid' where a value is invalid; ProteinFailureReturn carries "
              'one StructuredIssue'),
             ('forms/uniprot_native_contracts.py',
              'the variation where every issue also carries an effect on the page, and the worst effect '
              "gives the page's state"),
             ('tools/sequence_homology_evidence_blast_database_extraction.py',
              '_failure, _check and _outcome_observations build the failure and observation rows from what '
              'was read'),
             ('tools/blast_database_inspection.py',
              'the integrity reader: fail with native_integrity_failure only when the program reported one, '
              'unknown with semantic_validation_unavailable or dependency_unavailable when it cannot tell; '
              'its docstring: a parser success is never a database integrity result, an unavailable check is '
              'never evidence of corruption'),
             ('readers/sequence_homology_evidence_blast_utility_result_views.py',
              'VDB_DATABASE_FIELDS lists the nine reported fields a view may copy; the view copies kept '
              'values and works none out'),
             ('readers/sequence_homology_evidence_sequence_masking_inputs.py',
              'parse_masking_input_fasta builds input records with their checks and failures and passes them '
              'through the masking form before returning'),
             ('jobs/fluorescence_execution_common.py',
              'validate_failure: the run-level failure row of the fluorescence jobs, with its own closed '
              'FAILURE_CODES and FAILURE_STAGES beside the issue codes')),
 'leads_to': (('forms/lessons/uniprot_native_contracts/uniprot_native_contracts/a_page_read_from_a_source_keeps_what_it_said_what_it_left_unsaid_and_what_could_not_be_used_apart_in_one_closed_form_checked_twice.py',
               'the variation in which each issue says what it does to the page and the worst effect gives '
               "the page's state"),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_record_is_closed_in_shape_first_then_checked_for_how_its_own_parts_agree.py',
               "the refusing half in full: a closed shape first, then the agreement of the record's own "
               'parts'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_claim_that_a_set_is_complete_or_a_check_passed_must_carry_the_evidence_it_rests_on.py',
               'the other direction: a record that claims more (complete, all sequences, validated) must '
               'hold the evidence'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'how one number that could not be had says why, inside a record, with an issue code as its '
               'reason'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'the record of a whole run, where every promised file that is absent is named by a failure'),
              ('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'how the failures kept here are handed on in a view to the one that asked, and a failure that '
               'is the whole reply'))}
