LESSON = {'topic': 'Reading a supplied sequence file record by record into what was read and typed failures beside '
          'it, where each format starts again after damage only where a record start is certain, and what '
          'the file asserts stays apart from what the caller declared',
 'use_when': 'a file a caller or an outside program supplied (several sequence records, one bare sequence, '
             'reads with qualities, annotated records that describe themselves) is to become controlled '
             'records that later steps store, cite and reason on; the file may be damaged in places, names '
             'may repeat, and its own statements may be wrong or about something else; deciding where a '
             'reader starts again after a bad record and what it reports',
 'files': ('task.py',),
 'says': "The point. A reader of a supplied sequence file is a generator over the file's bytes that yields, "
         "in file order and one at a time, either a record it read ({'record': ...}) or a failure ({'error': "
         "{'ordinal', 'byte_offset', 'code'}}). One bad record costs one failure with its place; it never "
         'stops the read, is never repaired, and never takes its neighbours with it. Nothing about the file '
         'is worked out from its content that the caller can declare: the molecule is the declared one, no '
         'quality-score encoding is worked out, and the format is the one the caller named, or what the '
         "first bytes show, and otherwise 'unknown'.\n"
         '\n'
         "What every format shares. recognize(prefix) looks at the first bytes after leading whitespace: '>' "
         "is fasta, '@' fastq, 'LOCUS ' genbank, anything else 'unknown'. There is no fallback to a raw "
         "sequence: a bare sequence is read only when the caller names the format raw, and 'unknown' goes up "
         'as the typed outcome representation_unrecognized with the file still held as supplied (the formats '
         'text and opaque keep a file without reading sequence out of it, and records() yields nothing for '
         'them). A caller that names the format skips recognition. Every record that is read has one form '
         'whatever the format: ordinal (its place in the file), name (the first word of the header), '
         'description (the rest), occurrence, native_title with header_representation saying what that title '
         'is, sequence, quality (null but for FASTQ), source_byte_offset and issues. The sequence is cleaned '
         'by the shared normalizer called on this record alone, so its refusal (empty_sequence, '
         "unrepresentable_sequence_symbol) is this record's failure and no other's, and a symbol the "
         'declared molecule does not expect is an issue on the record, not a failure (see the lesson on the '
         'normalizer). A name seen before is kept: the record gets the next occurrence number and the issue '
         'duplicate_source_identifier, and nothing is renamed, merged or dropped. An empty FASTA, FASTQ or '
         'GenBank file yields nothing (an empty raw input is one failure, empty_sequence); the step that '
         "stores the parse turns 'no record and no failure' into empty_input, keeps every failure as a row "
         'beside the records, marks the collection complete only when there was none, and gives the parse '
         'the status completed when there was no failure and, when there were failures, partial (some '
         'records were read, or the parser returned some GenBank records; with no record read the code is '
         'then native_metadata_without_sequence_projection) or failed; a format that is unknown or has no '
         'reader gives the status unavailable.\n'
         '\n'
         'What was adjusted, format by format: where reading starts again after damage.\n'
         "- FASTA restarts at the next line that begins, after leading whitespace, with '>': in FASTA such a "
         'line is always a header and never part of a sequence, so the restart is certain. Blank lines are '
         'passed over; each sequence line before the first header is a failure '
         '(sequence_before_fasta_header) at its own offset. A line that is not UTF-8 is reported '
         '(input_not_utf8) at its own offset and the record being read is made unrepresentable (a NUL is '
         'added to it), so it fails too when it closes and the bad line is never joined to its neighbours '
         'into a sequence nobody wrote. The offset of a record is that of its header line.\n'
         "- FASTQ is read with Biopython's FastqGeneralIterator, which joins wrapped lines. A record that "
         'parses but fails the checks here (an empty identifier; a quality string that is not ASCII or not '
         'as long as the cleaned sequence: quality_sequence_representation_mismatch) is one failure and the '
         'next record is read. When the parser finds the file malformed, the records already yielded stay '
         'and one failure, malformed_fastq_remaining_scope_unparsed, is given at the ordinal where reading '
         "stopped, and nothing is claimed about the rest. The reader does not look for the next '@' line: "
         "'@' can also begin a quality line, so a restart there would be a guess. Bytes that are not UTF-8 "
         'end the read the same way, and since the text is decoded a block at a time, the records that share '
         'the block with the bad byte are lost with it (a small file yields only the failure). No byte '
         "offset is given (null). The caller's handle is detached again and left open.\n"
         '- Raw reads the whole handle as one record named by the caller (header_representation '
         'caller_material_name) at byte offset 0; bytes that are not UTF-8 give input_not_utf8 at ordinal '
         '0.\n'
         '- GenBank (genbank_intake.records, to which records() hands the handle) cuts the bytes into frames '
         'before any parser sees them. A frame starts only at a line that begins at the very first column '
         "with 'LOCUS ' and ends at a line beginning '//' or at the next such start, so an indented '//' in "
         'a quoted qualifier or the word LOCUS in feature text begins and ends nothing. Each frame keeps its '
         'ordinal, its start and end offsets, whether its terminator was seen, and its exact bytes, and is '
         'parsed alone: a frame that fails, including one holding bytes that are not UTF-8, fails by itself '
         'and the next frame is read. A frame with no terminator is still parsed and reported '
         '(genbank_record_terminator_missing). Text outside every frame is a failure per line '
         '(genbank_content_outside_record), blank lines aside; a file whose LOCUS line is indented is '
         'recognized as GenBank (recognition strips leading whitespace) and then every line of it is such a '
         "failure. The record and all failures of a frame carry the frame's start offset; a line outside "
         'every frame carries its own offset and the ordinal the next frame will have.\n'
         '\n'
         'The GenBank reader also keeps what the file asserts apart from the record. For each frame it '
         "yields native entries ({'native_entry': ...}), one for the record's metadata and one for each "
         'feature, marked native_genbank_assertions_jsonl and '
         'native_supplied_source_assertions_not_current_target_annotations, and separately the sequence in '
         'the shared record form, named by the identifier the parser returned (header_representation '
         'biopython_genbank_identifier). Of what the file asserts, the record takes only the identifier and '
         'the description; annotations and features stay in the native entries, and nothing in the file '
         'changes the declared molecule. A failure is a code from a closed list and a place; the exact '
         'exception text or parser warning is kept inside the affected entry (parse_failure, '
         'parser_warnings, metadata_projection_failure, projection_failure), so the code says what to do and '
         'the entry says exactly what happened: genbank_record_parse_failed (the record entry is still '
         'yielded, with record null; nothing more of the frame is read), genbank_native_parser_warning, one '
         'per warning (the record is still read), genbank_metadata_projection_failed (features and sequence '
         'still read), genbank_feature_projection_failed with feature_ordinal (only that feature lost), '
         'genbank_record_sequence_unavailable (metadata and features kept, no sequence record, no bases '
         "filled in). native_parser_returned_record is kept apart from the failure field, so 'the parser "
         "gave nothing' and 'the parser gave a record and a later step failed' stay distinct.\n"
         '\n'
         'How repeats are counted differs. In FASTA, FASTQ and raw the counter is a parameter: by default a '
         'dict made for the call; a caller may hand in any callable that takes a name and returns its '
         'occurrence number (the step that stores a parse hands in one backed by a table in its store, '
         "emptied when the parse ends, so the names are not held in the reader's memory). It is asked once "
         'for each record that has an identifier, before the sequence is checked, so a record that fails on '
         'its sequence still uses up its number and a later record of that name keeps the number it would '
         "have had. The GenBank reader counts by the record's identifier in a dict of its own (the counter "
         'passed to records() is not handed to it, and the name it is handed is never read), and only for a '
         'record whose sequence passed, so a failed record uses up no number.\n'
         '\n'
         'When a designer wants which adjustment. Restart at the next start marker when the marker cannot '
         'occur inside a record. When it can, keep what was read before the doubt, say that the remainder '
         'was not read, and let the caller decide. When records have their own start and end lines and can '
         "be damaged one by one, cut frames first and parse each frame alone. Keep the file's own assertions "
         'as separate entries when its statements may be wrong or may describe something other than what the '
         "task is about: they stay available to be read and weighed, and the work's own annotations come "
         'only from what the work establishes; where the file is itself the authority for the task, the '
         'separation adds nothing. Pass a counter backed by a store when the file may hold more names than '
         'should be held in memory.\n'
         '\n'
         'FORMATS is the closed list a caller may name (auto, raw, fasta, fastq, text, opaque, genbank). '
         'VERSION names the parser and the Biopython version; the step that stores a parse binds it into the '
         "parse's key, so the same file read again by the same parser is the same stored result and a new "
         'parser version makes a new parse instead of replacing the old one.\n'
         '\n'
         "Fixed values: the markers '>', '@', 'LOCUS ' and '//' are the formats' own. The step that stores a "
         'parse reads the first 4096 bytes for recognition, which only needs the first marker; no decision '
         'turns on it. Memory: a FASTA record, a GenBank frame and its parsed record are held one at a time; '
         'raw and a single FASTQ record are held whole.',
 'with': ('recognize',),
 'shows': 'import io\n'
          'from function_library.readers.material_parsing import recognize, records\n'
          '\n'
          "assert recognize(b'  >seq1\\nACGT') == 'fasta' and recognize(b'LOCUS       X') == 'genbank'\n"
          "assert recognize(b'ACGTACGT') == 'unknown'\n"
          '\n'
          "data = b'>a first\\nACGT\\n>b\\nAC\\xff\\nGT\\n>c\\nTTT\\n>a\\nACGZ\\n'\n"
          "found = list(records(io.BytesIO(data), 'fasta', molecule='dna', name='x'))\n"
          "assert [('record' if 'record' in item else 'error') for item in found] == ['record', 'error', "
          "'error', 'record', 'record']\n"
          "assert found[1]['error']['code'] == 'input_not_utf8' and found[3]['record']['ordinal'] == 2\n"
          "assert found[4]['record']['occurrence'] == 1\n"
          "assert found[4]['record']['issues'] == ['unexpected_symbol_for_declared_molecule', "
          "'duplicate_source_identifier']\n"
          '\n'
          "good = b'@r1 x\\nACGT\\n+\\nIIII\\n'\n"
          "bad = b'@r2\\nAC\\n+\\nI\\n'\n"
          "found = list(records(io.BytesIO(good + bad + good), 'fastq', molecule='dna', name='x'))\n"
          "assert len(found) == 2 and found[0]['record']['quality'] == 'IIII'\n"
          "assert found[-1]['error']['code'] == 'malformed_fastq_remaining_scope_unparsed'\n",
 'runs': 'python',
 'seen_in': (('readers/material_parsing.py',
              "recognize: 'unknown' and no fallback to raw; records: the dispatch by format, the FASTA "
              'restart at the next header, the FASTQ prefix kept and the rest reported unparsed, raw as one '
              'record; _record: the shared record form, the counter asked once per record before the '
              'sequence is checked, the normalizer called on one record as raw'),
             ('readers/genbank_intake.py',
              "_frames: frames cut only at first-column 'LOCUS ' and '//' lines, content outside a record "
              'reported per line; records: native entries apart from the sequence record, each failure a '
              'code with the exception text kept in the entry, its own dict counting repeats by identifier '
              'only after the sequence passed'),
             ('readers/sequence_input_reader.py',
              'the same normalizer the two readers call on each record (they import the identical copy kept '
              'in records/sequence_homology_evidence_domain.py)'),
             ('records/sequence_homology_evidence_domain.py',
              'parse_sequences and ContractError: the normalizer both readers bind, and the refusal that '
              "becomes one record's failure"),
             ('gene_annotation_episode/materials.py',
              'parse_material: a gzip file decoded first, so recognition and every byte offset are of the '
              "decoded bytes; recognition on the first 4096 bytes when the format is auto, 'unknown' turned "
              'into representation_unrecognized, the store-backed counter passed as occurrences, each '
              'failure a row, empty_input when nothing came back, native entries written as JSON lines, '
              'VERSION bound into the parse key, and the status completed, partial or failed'),
             ('gene_annotation_episode/materials_packing.py',
              'Occurrences: the counter kept in the store and emptied when the parse ends'),
             ('tools/sequence_homology_evidence_tools.py',
              'FORMATS is the closed list of the format field of the material tools')),
 'leads_to': (('readers/lessons/genbank_intake/native_value/an_annotated_record_is_projected_into_plain_entries_that_keep_every_class_every_uncertain_position_and_every_part_in_order_and_refuse_what_they_do_not_know.py',
               "What a GenBank native entry holds: how the parser's objects for the record and each feature "
               "are stored as plain data that keep every uncertain position, the order of a location's parts "
               'and which stretches of the sequence are defined.'),
              ('readers/lessons/sequence_input_reader/parse_sequences/one_normalizer_cleans_a_sequence_names_what_is_odd_beside_it_and_refuses_only_what_cannot_be_a_sequence_and_each_reader_calls_it_on_what_it_has_already_cut_out.py',
               'How the sequence of each record is cleaned by the shared normalizer, which oddities become '
               "issues on the record, and which refusals become that one record's failure."),
              ('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/parse_masking_input_fasta/a_masking_programs_files_are_read_with_every_part_placed_every_fault_kept_and_a_record_whole_only_when_closed.py',
               'The other design for a supplied FASTA file, where every record keeps its exact text, case '
               "and line and the reader's own checks decide validity, for when a program's output is later "
               'compared with its input letter by letter.'))}
