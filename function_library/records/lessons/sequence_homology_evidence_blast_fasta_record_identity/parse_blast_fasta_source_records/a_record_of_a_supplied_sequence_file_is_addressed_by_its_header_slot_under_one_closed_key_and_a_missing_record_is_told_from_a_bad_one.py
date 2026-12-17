LESSON = {'topic': 'A record of a supplied sequence file is addressed by its header slot: every header is a numbered '
          'slot with its exact byte span, read on its own, every statement about the record meets under one '
          'closed key, and a record that is not there is told apart from one that is there but cannot be '
          'read',
 'use_when': 'letting several payloads, rows or checks each say something about one record of a supplied '
             'multi-record sequence file (or one place in a supplied JSON document), where the statements '
             'are later compared, merged or found to disagree, a fault in one record must not shift or '
             'remove the others, and the file must stay checkable against the digest it was captured with',
 'files': ('task.py',),
 'says': 'The point. A record of a supplied FASTA file is named by the file and the ordinal of its header '
         'slot, never by its header text. parse_blast_fasta_source_records turns the captured bytes into one '
         'slot for every header, in file order, each with its byte span and its own status; '
         'blast_record_identity turns an address into a plain three-part key, so every statement about one '
         'record lands under the same key. Between the two, the reader that qualifies an address says '
         "'unavailable' for an ordinal past the last slot and 'incompatible' for a slot that is there but "
         'could not be read, and hands back the slot found.\n'
         '\n'
         "The slots. One slot for every line that starts a header (after any leading whitespace, a '>'), "
         'numbered from zero. Each holds record_ordinal, byte_start and byte_end (zero-based, half-open, in '
         'the original bytes, from the start of the header line, leading whitespace included, to the start '
         "of the next header or the end of the file, line endings included), the header text after the '>', "
         "and for a slot that reads: symbols, sequence_sha256, sequence_length and status 'available'. A "
         "slot that does not read has status 'incompatible', symbols, digest and length None, and the "
         "parser's fault code in its issues ('empty_sequence', 'empty_sequence_identifier', "
         "'unrepresentable_sequence_symbol'). Each slot is cut out by its span and given alone to the shared "
         "sequence parser (parse_sequences) with the molecule left unspecified; the code's reason is that an "
         'invalid sibling cannot renumber a later record. The other obvious design, one parse of the whole '
         'file and an index into its list, fails the whole file on one bad record: parse_sequences raises on '
         'the first record it cannot read. Because each slot is parsed alone, two records with the same name '
         'are two available slots and no duplicate is named: they are told apart by ordinal only. Lines are '
         'cut with splitlines, which follows exactly the line convention of the shared parser, Unicode line '
         'separators included; the offsets still count UTF-8 bytes. Faults of the file as a whole go in the '
         "file's own issues and the reading goes on as far as it can: 'input_not_utf8' (then no slots), "
         "'sequence_before_fasta_header' (the slots after it are still listed), 'empty_input'. Nothing is "
         "repaired; input that is not bytes raises ValueError('blast_fasta_bytes_required').\n"
         '\n'
         "Normalised once, by one parser. A slot's symbols are the parser's: whitespace removed, upper case, "
         'and sequence_sha256 is the sha256 of those symbols. The file keeps file_sha256 and size_bytes of '
         'its raw bytes. The code states that the two measure different representations. In the callers, a '
         "digest a statement carries is compared with the digest of the slot's symbols, and the digest of "
         "the file's bytes only with the digest recorded for the captured document. The molecule is not "
         'decided here (the module never infers one); the caller checks the molecule it was told against the '
         'symbols.\n'
         '\n'
         "The key. blast_record_identity(source_ref=, pointer=, record_locator=) returns (source, 'pointer', "
         "pointer) with no locator and (source, 'fasta_record', ordinal) with one, and changes nothing it is "
         'given: the module says an address does not authenticate a source or prove a relationship. The '
         "address is closed: the source a non-empty text; the pointer empty or starting with '/', with every "
         "'~' followed by 0 or 1 (the escapes of a JSON pointer); a locator exactly the two fields kind "
         "'fasta_record' and record_ordinal, a whole number (not a truth value) of zero or more; and with a "
         'locator the pointer must be empty. Each failure raises ValueError with one code '
         "('blast_record_source_invalid', 'blast_record_pointer_invalid', 'blast_record_locator_invalid', "
         "'record_locator_pointer_conflict'); the pointer is checked before the locator. The same function "
         'is called where an address is accepted and where it is used as a key, so a key is only ever made '
         'from an address that passed; and the reader and the grader of each kind of evidence import the '
         'same copy, so a record the reader treats as one is one record to the grader. What the key is for: '
         "the readers gather every statement of a record's digest, molecule and length under its key and, "
         "where two differ, drop both (the code's comment: a source/pointer conflict must invalidate both); "
         'the grader does the same for sequence bindings, refuses a description binding to a metadata row '
         'whose record is given two identifiers or taxa, and refuses a description binding whose selected '
         "FASTA record is not one of the records the hit's sequence bindings name in that file.\n"
         '\n'
         'Qualifying an address (_record_address_status in the database metadata reader). In order: the key '
         'is made (a malformed address raises); a FASTA document must have a locator and any other document '
         "none ('record_locator_format_conflict', incompatible), so every record of a FASTA file has the one "
         "key form (source, 'fasta_record', ordinal); with no locator the address is 'available' as it "
         "stands; otherwise, unless the document's (artifact, sha256, size) is already in the cache the "
         "caller passes, the bytes handed in must have that digest and size ('document_bytes_conflict', "
         'incompatible), and only then is the file parsed and kept in the cache under that identity, so a '
         'captured file is parsed once for each cache: the lowering of one payload keeps one cache, and the '
         "population of the sheets, like the standard reader's preparation of proofs, keeps one for all its "
         "proof checks. Then an ordinal past the last slot is 'unavailable' "
         "('fasta_record_ordinal_unavailable'), unless the file was not UTF-8, which makes every ordinal "
         "'incompatible'; a slot that did not read is 'incompatible' with 'fasta_record_invalid' and the "
         "slot's own codes; the slot is returned with the status either way. The caller that lowers a "
         "payload records 'unavailable' as an unresolved relation and 'incompatible' as a relation conflict; "
         "the caller that checks a sequence proof uses only an 'available' slot and then takes its symbols, "
         "so the proof's digest and length are checked against the same normalised symbols.\n"
         '\n'
         'What a designer does with it. Where statements about records of a supplied file come from several '
         'places and must be compared, give each record one closed address, make the key in one function '
         'that every reader and grader imports, read each slot alone so one bad record costs only itself, '
         "and keep 'not there' apart from 'there but unreadable', since the first is a missing relation and "
         'the second a conflict with what was supplied.\n'
         '\n'
         'The three copies. The files for the sequence homology, evolutionary history and gene context '
         'evidence are the same text except one import line: each takes ContractError and parse_sequences '
         'from the domain module of its own kind of evidence. Those parsers are the same text and '
         'ContractError is one class, so the copies behave the same; a copy for a further kind of evidence '
         'changes that import and nothing else.\n'
         '\n'
         'Fixed values: none that an Episode decides. sha256 and UTF-8 are the form of the record; the two '
         'key kinds and the escape rule are the form of the address.',
 'shows': 'from function_library.records.sequence_homology_evidence_blast_fasta_record_identity import (\n'
          '    blast_record_identity, parse_blast_fasta_source_records)\n'
          'from function_library.records.gene_context_evidence_blast_fasta_record_identity import (\n'
          '    parse_blast_fasta_source_records as gene_context_copy)\n'
          '\n'
          "contents = b'>a x\\nac gt\\n>b\\n\\n>c\\nAC\\n>a y\\nGG\\n'\n"
          'parsed = parse_blast_fasta_source_records(contents)\n'
          "first, second, third, fourth = parsed['records']\n"
          "assert (first['symbols'], first['status']) == ('ACGT', 'available')\n"
          "assert second['status'] == 'incompatible' and second['issues'] == ['empty_sequence'] and "
          "second['symbols'] is None\n"
          "assert third['record_ordinal'] == 2 and third['symbols'] == 'AC'\n"
          "assert second['byte_end'] == third['byte_start'] and fourth['byte_end'] == parsed['size_bytes']\n"
          "assert fourth['status'] == 'available' and fourth['issues'] == []\n"
          'assert gene_context_copy(contents) == parsed\n'
          '\n'
          "located = blast_record_identity(source_ref='s', pointer='', record_locator={'kind': "
          "'fasta_record', 'record_ordinal': 1})\n"
          "assert located == ('s', 'fasta_record', 1)\n"
          "assert blast_record_identity(source_ref='s', pointer='/a/b', record_locator=None) == ('s', "
          "'pointer', '/a/b')\n"
          'try:\n'
          "    blast_record_identity(source_ref='s', pointer='/a', record_locator={'kind': 'fasta_record', "
          "'record_ordinal': 0})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'record_locator_pointer_conflict'\n"
          'else:\n'
          '    raise AssertionError',
 'runs': 'python',
 'with': ('blast_record_identity',),
 'seen_in': (('records/sequence_homology_evidence_blast_fasta_record_identity.py',
              'blast_record_identity makes the closed key; parse_blast_fasta_source_records numbers the '
              'header slots, each cut by its span and parsed alone; imports the parser of the sequence '
              'homology evidence'),
             ('records/evolutionary_history_evidence_blast_fasta_record_identity.py',
              'the same text; only the import differs: ContractError and parse_sequences from the '
              "evolutionary history evidence's domain module"),
             ('records/gene_context_evidence_blast_fasta_record_identity.py',
              'the same text; only the import differs: ContractError and parse_sequences from the gene '
              "context evidence's domain module"),
             ('records/*_evidence_domain.py',
              'parse_sequences, the one parser each slot is given to: it cleans whitespace and case, and '
              'raises on a record it cannot read'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              '_record_address_status (line 443) qualifies an address and parses each captured file once '
              'into the cache it is passed; line 661 turns its status into an unresolved relation or a '
              "relation conflict; line 1397 uses only an available slot's symbols for a sequence proof, and "
              'first asks _record_relation_failed (line 467) whether the relation already failed when the '
              'payload was lowered; for a sheet without record locators the same proof check parses the '
              'whole file with parse_sequences and indexes its list (line 1421), the design that fails the '
              'whole file on one bad record; record_key at line 1588 drops bindings that give one key two '
              'digests, molecules or lengths'),
             ('readers/*_evidence_native_blast_standard_database_metadata.py',
              '_validate_reference and _validate_link (lines 1110 and 1141) refuse a malformed address when '
              'a payload is accepted; _prepare_proofs calls _record_address_status at line 608 and keeps '
              "'unavailable' and 'incompatible' apart as the status of the proof row; the identities "
              'dictionary at line 976 gathers statements by key and drops both sides of a disagreement'),
             ('grading/*_evidence_blast_database_grader.py',
              '_validate_record_locators refuses a malformed address in a sheet (and any locator in a sheet '
              'of association version 1); _record_key (line 75) is the key under which metadata rows (line '
              '309), the description-to-sequence record agreement (_description_sequence_links, line 371: a '
              "description binding whose FASTA record is not among the records the hit's sequence bindings "
              'name in that file is refused) and sequence bindings (line 472) are checked')),
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/parse_sequences/a_sequence_is_normalized_once_before_it_is_counted_hashed_or_compared_and_each_record_of_a_file_is_read_apart_so_one_bad_record_renumbers_no_other.py',
               'how every caller uses the one parser, so that what is counted, hashed and compared is the '
               'same cleaned sequence'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/derive_standard_blast_database_search_binding/a_supplied_identity_or_tie_binds_only_when_bytes_read_again_agree_or_code_derives_the_same_tie_and_is_kept_as_a_row_with_its_status.py',
               'what is checked of the slot found before a tie to it binds: symbols, molecule, length and '
               'digest read again'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'the merge that gathers statements under these keys and drops both sides of a disagreement'),
              ('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/parse_masking_input_fasta/a_masking_programs_files_are_read_with_every_part_placed_every_fault_kept_and_a_record_whole_only_when_closed.py',
               "the same idea in a reader that also keeps each letter's case: a record keyed by its ordinal, "
               'so two records of one name stay two'))}
