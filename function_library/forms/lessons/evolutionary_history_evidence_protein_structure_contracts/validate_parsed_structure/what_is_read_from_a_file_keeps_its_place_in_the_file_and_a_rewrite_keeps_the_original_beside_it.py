LESSON = {'topic': "What is read out of a program's file keeps its place in that file, in the file's own order, with "
          'what could not be read said; a rewrite of such a file keeps each original token beside the new '
          'one',
 'use_when': 'reading the output of an outside program (a text format, a nested structured encoding, a '
             'listing in headed sections) or a file handed to one into controlled data, where a later step '
             'must point at the exact bytes or line a fact came from, tell an empty value from a missing or '
             'unreadable one, or show that a file changed before a program read it still says what was meant',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. The form of a parse keeps every part it took from a file together with where in the '
         "file that part stood (a byte span, a line, or both), numbered in the file's own order and its own "
         'namespace, and keeps any value code worked out beside the text it came from. What could not be '
         'read is said (a span left unparsed, a state, a coded failure), never filled in. A record whose '
         'places contradict one another, run out of order or point past the end of the file is refused under '
         'a code; the form sorts nothing and repairs nothing. When such a file must be changed before a '
         'program reads it, the receipt of the change keeps each original token beside the token that '
         'replaced it. So any later step can find the bytes a fact came from, and nothing read is lost or '
         'quietly reinterpreted on the way.\n'
         'What all four forms share. (1) Place: every part carries its location. (2) Order: ordinals run '
         'from 0, or lines and positions strictly increase, in file order, and a record out of order is '
         'refused rather than sorted. Two places are not held to order: the PDB records of the structure '
         'form are keyed by their line, but their order in the list and a repeated line are not checked; and '
         'the records of the plain interval output of the masking form need only distinct output ordinals. '
         '(3) Absence is a word: the three parse forms each have their own closed words for the ways a value '
         'can be missing, so an empty field, a field not printed and a field that could not be read are '
         "different facts; the receipt has only a null for an identity not yet measured. (4) The file's own "
         'numbering is kept apart from any link to the outside: the tie to an input, a declared dependency '
         'or a target is a separate field, with checks of its own. (5) The form does no reading of its own: '
         'it checks that the supplied facts agree with one another; the reader holds the bytes, and digests '
         'are compared by the code that has them.\n'
         'The four adjustments, and when a designer wants each.\n'
         'Token grain, for a text format with several ways of saying no value (the parsed structure file, '
         'PDB text or mmCIF). Each native token keeps its exact text as written (lexeme), the text without '
         'quoting, its syntax (a fixed-column PDB field, bare, single or double quoted, a semicolon text '
         "block, or absent), its lexical state (a value, a PDB blank, the mmCIF unknown '?', the mmCIF "
         "not-applicable '.', or absent) and its byte span. A native number keeps its token and a value that "
         'is null unless it was read: present, missing (the token is not a value) or invalid (a value that '
         'is not a number); an embedded standard uncertainty is held apart, never negative, and only for a '
         "present number; the form holds the number's state to its token's lexical state but does not read "
         'the value again from the lexeme. A token whose parts disagree is refused (an unknown that is not a '
         "bare '?', a blank that is not blank, an absent token with text or a span). Addresses are keys made "
         "from position: a PDB record is 'pdb_line_<n>', an mmCIF table 'cif_block_<i>_table_<j>' and its "
         "rows that name with '_row_<n>'; every atom row names a record that exists; each row of a table has "
         'as many cells as the table has tags (malformed_cif_loop); the atoms of a model or chain are rows '
         "of that file, model and chain; the spans of PDB records, mmCIF blocks and the parse's own unparsed "
         "spans end within the file's byte length (a token's span and a block's own unparsed spans are not "
         'held to it); a PDB file holds no mmCIF blocks and an mmCIF file no PDB lines. Want this grain when '
         'the format itself distinguishes several kinds of no value and a later step must not read one as '
         'another or as a zero. Here the state of the whole parse is not tied to its unparsed spans or '
         "issues: the form accepts 'complete' beside them, and only a complete mmCIF block must have unique "
         'tags.\n'
         'Located tree, for a nested encoding (the mask information a masking program writes as XML or ASN.1 '
         'text). Every node keeps its kind, name, attributes, scalar, children and a span of bytes and '
         'lines; a span is non-empty and ends inside the file, and each child lies inside its parent. '
         'Records, roots, mask lists and intervals are numbered from 0 in order; each list names its records '
         'and each record names its root, list and member position back; for the tree formats the listed '
         'records are all the records, once each, in order. A record read as a bare interval stream has no '
         'tree and no root, list or member position; every other record has all of them. An interval may '
         'lack its start or end only in a record that is not complete; a complete record has no failure and '
         "every start at or below its end. The parse may say 'complete' only when it has no failure, no "
         'unparsed span, every record is complete and, for the tree formats, the framing closes (one root, '
         "one list, its 'more' flag false); otherwise it says partial, failed or unsupported. A record's "
         "failures must reappear in the parse's own failures, and they carry no input record key, since the "
         "file's records are numbered in their own namespace; the tie to an input is a separate association "
         'field that says what it rests on (authenticated, caller declared or unresolved). The program code '
         "is serialized, not_serialized or unreadable, and the 'more' flag keeps its lexeme beside its truth "
         'value. The binary encoding has no reader and the form says so: no records and the failure '
         "maskinfo_binary_reader_unimplemented. The reader's _validate_native_relationships, which the form "
         'calls, works the convenience fields (algorithm, options, the flag, the members) out again from the '
         'kept tree and refuses any that differ. The plain interval output of the same programs keeps less: '
         'a byte offset inside the file and a line range for each record, and the line of each interval row, '
         "inside the record's lines. Want the tree when a fact must be traced to its node and the node that "
         'holds it, and when a later step must know whether the whole file was understood.\n'
         'Line grain, for a listing in headed sections (the paths a database utility prints). Each section '
         '(vdb, vdb_alias, blast_db_alias) appears at most once and states its presence: not_reported (no '
         'header, so its header line is null), reported_empty (a header and no path) or reported_values; '
         "header lines, path ordinals and path lines strictly increase; each path stands after its section's "
         'header and before the next printed header, is not the text None and holds no NUL or line break. In '
         'paths mode only the vdb section may be reported; paths_all may report all three. A path that says '
         "it matches a declared dependency must be that dependency's reference or the path its binding "
         'holds. Want this when a program prints a listing whose sections may be absent or empty and each '
         'entry is matched to what was declared: three words keep an empty section from being taken for one '
         'never printed.\n'
         'Rewrite with a receipt, for a list file that names other files (a list of databases, a list of '
         "profiles) and must name the copies in a run's own folder instead. The list is first read into "
         "tokens with line, place on the line and first and last byte (the list's reader; the document check "
         "requires the offsets to follow one another and each span to equal its token's UTF-8 length); the "
         'rewrite cuts the original bytes at those offsets and puts the new name in each gap, so every other '
         "byte stays as it was. The receipt of the rewrite keeps the original list's digest, the rewritten "
         "list's digest and size, the grammar, and for each token its ordinal, line, place on the line, the "
         'original token, what it points to (an input or a database) and the token as realized. The '
         "validator requires the relative path to stay inside the run's folder, the entries numbered in "
         'order at strictly increasing positions, and a realized token with no white space in either grammar '
         '(the profile grammar splits its tokens on spaces and tabs, while the database grammar trims only '
         'the ends of a line, so an original database token may hold inner spaces that its realized token '
         'may not); the grammar fixes the target: a database list has one token per line pointing to a '
         'database, a profile list tokens pointing to inputs. The receipts of plain copies keep the source '
         'path (absolute), the place in the run, the identity expected and the identity staged and final, '
         'null until measured. The rewrite itself first requires the original bytes to have the size and '
         'digest the job names and the rows read to equal the planned entries; the saved receipts of a run '
         'are later held one by one to what the job planned, each realized token worked out again from the '
         'plan (validate_preparation_bundle_tail). Want this whenever something is rewritten before a '
         'program reads it: the receipt is what lets anyone compare the token the program saw with the one '
         'the file held.\n'
         'Fixed numbers. Lines count from 1, ordinals from 0, record keys are spelt from positions, a digest '
         'is 64 lowercase hex characters: these are the shape of an address, and no decision of an Episode '
         'turns on them.',
 'shows': 'from function_library.forms.evolutionary_history_evidence_protein_structure_contracts import '
          'validate_parsed_structure\n'
          'from function_library.forms.sequence_homology_evidence_blast_preparation_contracts import '
          'validate_materialization_receipt\n'
          '\n'
          "sha = 'a' * 64\n"
          "line = 'ATOM      1  CA  ALA A   1      11.104   6.134  -6.504  1.00  0.00           C\\n'\n"
          "parsed = {'version': 'protein_structure_parsed',\n"
          "          'file_identity': {'artifact_ref': 'artifact_' + sha, 'sha256': sha, 'byte_length': "
          'len(line),\n'
          "                            'format': 'pdb_3x_text'},\n"
          "          'state': 'complete',\n"
          "          'pdb_records': [{'record_key': 'pdb_line_1', 'line_1based': 1,\n"
          "                           'span': {'start_0based': 0, 'end_exclusive': len(line)},\n"
          "                           'text': line.rstrip('\\n'), 'record_name': 'ATOM'}],\n"
          "          'cif_blocks': [], 'atoms': [], 'models': [], 'chains': [], 'unparsed_spans': [], "
          "'issues': []}\n"
          'assert validate_parsed_structure(parsed) == parsed\n'
          "parsed['pdb_records'][0]['span']['end_exclusive'] = len(line) + 1\n"
          'try:\n'
          '    validate_parsed_structure(parsed)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'conflicting_identity'\n"
          '\n'
          "entry = {'ordinal': 0, 'line_number': 1, 'token_ordinal': 0, 'original_token': 'nt',\n"
          "         'target': {'kind': 'database', 'database_key': 'db', 'native_path_index': 0}, "
          "'realized_token': 'db/nt'}\n"
          "receipt = {'kind': 'list_rewrite', 'input_key': 'k', 'original_sha256': 'a' * 64, "
          "'relative_path': 'list.txt',\n"
          "           'sha256': 'b' * 64, 'size_bytes': 6, 'grammar': 'blast_database_lines', 'entries': "
          '[entry]}\n'
          'validate_materialization_receipt(receipt)\n'
          "entry['realized_token'] = 'db nt'\n"
          'try:\n'
          '    validate_materialization_receipt(receipt)\n'
          'except Exception as error:\n'
          "    assert str(error) == 'blast_utility_materialization_native_token'",
 'runs': 'python',
 'seen_in': (('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'token grain: NativeToken, NativeNumber, PdbRecord, NativeTable, NativeBlock and '
              'ParsedStructure; _relations holds each token and number to its own parts, _check_parsed holds '
              'the keys, rows and spans to the file'),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              'the same code for structural homology evidence; only its import lines differ'),
             ('forms/native_protein_structure_contracts.py',
              'the native results of inspection and sequence extraction carry the ParsedStructure whole'),
             ('readers/protein_structure_result_views.py',
              'the selected-return layer parses nothing: it hands on chosen rows of the populated records, '
              'and the atom row keys and native tokens in them still name the places the parse gave'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              'located tree: _native_span, _native_value, _native_mask_record and _blast_maskinfo_parse; the '
              "plain interval output's locators are in _mask_record"),
             ('forms/*_evidence_sequence_masking_contracts.py',
              'the copies for gene context and evolutionary history evidence are the same code; only their '
              'import lines differ'),
             ('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
              'parse_blast_maskinfo builds the tree and spans; _validate_native_relationships works the '
              'convenience fields out again from the kept tree'),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'line grain: validate_vdb_database_inspection in paths and paths_all mode, with the three '
              'presence words of a section and the match of each path to a declared dependency'),
             ('forms/*_evidence_blast_vdb_utility_contracts.py',
              'the copies for the other kinds of evidence are the same code; only their import lines differ'),
             ('readers/sequence_homology_evidence_blast_utility_result_views.py',
              'the views hand on the path sections with the same rule: a null header line exactly when not '
              'reported'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'rewrite with a receipt: MATERIALIZATION_RECEIPT_SCHEMA and validate_materialization_receipt; '
              "the list's own offsets are checked in validate_preparation_document_relationships"),
             ('forms/*_evidence_blast_preparation_contracts.py',
              'the copies for the other kinds of evidence are the same code; only their import lines differ'),
             ('readers/blast_preparation_inputs.py',
              'parse_blast_preparation_list gives every token its line, place on the line and byte offsets, '
              'unquoted and not deduplicated'),
             ('records/native_blast_utility_materializations.py',
              'realize_selected_list cuts the original bytes at the offsets and writes the receipt; '
              'validate_preparation_bundle_tail holds the saved receipts to the job')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_wrong_form_is_refused_and_a_fault_in_the_data_is_kept_as_a_coded_issue.py',
               'how what could not be read is named, as a closed code with where it happened'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'how the absence of one number is carried once values leave the native tokens'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/nothing_is_joined_chosen_or_written_without_stated_proof.py',
               'what is chosen from the parsed models and chains, and the stated proof a tie to an input '
               'rests on'),
              ('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/parse_masking_input_fasta/a_masking_programs_files_are_read_with_every_part_placed_every_fault_kept_and_a_record_whole_only_when_closed.py',
               'the reader that builds the located tree, encoding by encoding'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/the_forms_of_one_masking_run_each_record_tied_to_what_it_rests_on.py',
               'how the located tree is carried by the conversion variant of the parsed output'),
              ('forms/lessons/sequence_homology_evidence_blast_vdb_utility_contracts/validate_vdb_utility_context/a_run_of_an_outside_program_is_checked_as_a_chain_from_request_to_supplied_context_to_result.py',
               'the other mode of the same listing check (printed facts kept as printed, a clash recorded '
               'and not settled), and when the record of a listing may call itself complete'),
              ('readers/lessons/blast_preparation_inputs/parse_blast_alias_document/small_files_read_by_their_own_layout.py',
               'the reader that finds each list token by its exact bytes'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               "how fields read from a program's text are held to the located rows they came from"),
              ('records/lessons/native_blast_utility_materializations/validate_preparation_job/a_preparation_job_is_a_closed_request_whose_staged_files_command_and_record_all_follow_from_its_operation.py',
               'the whole path of a rewrite, step by step, and how the saved receipts are read back and held '
               'to the job'))}
