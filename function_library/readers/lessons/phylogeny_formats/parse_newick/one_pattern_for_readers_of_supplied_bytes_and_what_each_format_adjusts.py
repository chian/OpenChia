LESSON = {'topic': 'Readers of tree, alignment and partition text: each checks that the bytes are the ones named, '
          'returns status, value and diagnostics, reports what it could not read instead of repairing or '
          'guessing it, lets one bad record leave the rest standing, and adjusts only what its format needs',
 'use_when': 'building a reader that turns the text an outside program wrote (trees, sequences, an '
             'alignment, a table of ranges, an XML document) into controlled data that later calculations '
             'read from the saved record; deciding what a reader checks before it reads, what it hands back '
             'when only part of the input could be read, what the caller must state because the text cannot '
             'say it, and when a record that failed may take the others with it',
 'files': ('task.py',),
 'says': "Point. A reader of supplied bytes hands back the same envelope every time, {'status', 'value', "
         "'diagnostics'}, and keeps to one rule: what it read is in the value, what it could not read is a "
         'diagnostic in a closed vocabulary with the place it sits, and nothing that did not read is filled '
         'in, cut to fit, moved to where it probably belongs or inferred. Each record of a file (a tree, a '
         'sequence row, a partition line, a phylogeny element) is read on its own, so one malformed record '
         'is reported (a tree or a partition line is left out, a sequence row is kept with its diagnostic) '
         'while the others are returned. The six readers of this file (parse_newick, read_fasta_records, '
         'parse_aligned_fasta, parse_relaxed_phylip, parse_raxml_partitions, parse_phyloxml) are that one '
         'pattern; a designer reading another format copies the pattern and writes only the grammar. The '
         "file's opening says what a successful read means: the supplied syntax was understood, not that the "
         "transfer was complete or that any scientific inference succeeded; the bytes stay the caller's; no "
         'support method, rooting, alphabet or residue numbering is inferred.\n'
         '\n'
         'What every reader does, in order:\n'
         '1. It is given the bytes with an artifact record (raw_artifact_ref, source_ref, the SHA-256 of the '
         'bytes) and reads nothing until the record is well formed, the data is exactly bytes and its digest '
         "equals the record's (phylogeny_artifact_invalid and phylogeny_artifact_sha256_mismatch, phase "
         "'association'; phylogeny_bytes_required). A reader never reads bytes that are not the ones the "
         'caller says they are.\n'
         '2. The caller states what the text cannot settle, and an unknown value is '
         'phylogeny_reader_parameter_invalid: the Newick dialect and whether several trees are expected, the '
         'PHYLIP layout and whether continuation lines repeat the row label, the real column count of the '
         'alignment a partition file refers to, the FASTA id rule and encoding. The reader never guesses '
         'these from the bytes. Text that does not decode is phylogeny_encoding_invalid, returned, not '
         'raised.\n'
         "3. A diagnostic is {'code', 'phase', 'path', 'severity', 'evidence_refs'}. The code must be one of "
         'DIAGNOSTIC_CODES (the reader asserts it). The path points into the value as returned '
         "('/trees/0/nodes/2/branch_length_token', '/rows/1/sequence'). Severity is 'error' (something did "
         "not read) or 'qualification' (it read, but something was set aside that the caller may care about: "
         'FASTA whitespace removed, a negative branch length kept, an XML element not stored). Status is '
         "'ok' with no error, 'partial' with errors and a usable value, 'invalid' with errors and nothing "
         'usable. Usable means at least one tree, row or partition (and a PHYLIP matrix declared 0 by 0 and '
         "read without error). 'invalid' does not always mean no value: read_fasta_records, "
         'parse_aligned_fasta and parse_raxml_partitions return a value with no records for empty input (the '
         'partition value then lists every site as a hole), while parse_newick, parse_relaxed_phylip and '
         'parse_phyloxml return none; and every reader returns a value with no records when it read the '
         'input but no record in it (a Newick file whose one tree is malformed, a phyloXML document with no '
         'phylogeny, a PHYLIP header with no rows). A caller tests the status, not whether a value came '
         'back.\n'
         '4. A record that fails is one diagnostic and a gap. In parse_newick and parse_phyloxml a tree that '
         "cannot be read is left out with one diagnostic at '/trees', and the diagnostics it had already "
         'raised for its nodes are taken back, so that no path points into a tree that is not in the value. '
         'The trees that were read keep their place in the file as tree_index (an index can be missing), '
         'while diagnostic paths count positions in the returned list. parse_raxml_partitions does the same '
         'by line: partition_index is the place among the non-blank lines. A sequence row with a fault stays '
         'in the rows with its diagnostic beside it.\n'
         '5. Nothing is repaired. A number that does not read is null with its token kept '
         "(phylogeny_native_number_invalid, so '1e-999' is never a zero); a negative branch length is kept "
         'as written, a qualification. Unequal FASTA rows stay unequal; an overlong PHYLIP row is kept '
         'whole; a partition site beyond the alignment is kept, never clipped; a PHYLIP continuation line '
         'with the wrong label is not moved to the row it names.\n'
         '6. Every part says where it came from: a byte range (0-based, end exclusive) and a line range '
         '(1-based, inclusive), and for XML the element path. Positions are taken on the bytes: _Text keeps '
         'a table from each character to its byte offset so a multi-byte character does not shift later '
         "offsets, and a line ends only at CR, LF or CR LF (the code's note: unlike splitlines, a vertical "
         'tab is not a new line).\n'
         "7. The value says how complete it is: 'complete', 'partial', 'truncated'. Only a format that marks "
         "its own end or declares its size can say 'truncated': Newick (a tree with no closing semicolon), "
         'relaxed PHYLIP (fewer rows or columns than the header declares) and phyloXML (the document ends '
         'inside an element). FASTA and partition files declare neither, so their readers never say '
         "'truncated': a FASTA file cut inside its last sequence reads 'ok' by read_fasta_records, and "
         'parse_aligned_fasta notices only if the cut row comes out shorter than the others. The digest '
         "check of step 1 does not settle this either: it ties the bytes to the caller's record of them, not "
         'to all that the source held.\n'
         "8. Tree records and alignment records pass the stored form's validators before they are returned "
         '(validate_tree_record, validate_alignment_document); a record the form refuses raises ValueError '
         'instead of being returned. The FASTA record list of read_fasta_records and the partition document '
         'are passed through no validator.\n'
         '\n'
         'What each format adjusts, and when a designer wants that adjustment:\n'
         '- parse_newick: records are found by one walk over the text that tracks open quotes and nested '
         "[comments] and ends a tree at the first semicolon outside both (the code's note: no regex tree "
         "splitting), because a split on ';' would cut a tree at a semicolon inside a quoted name or a "
         'comment. Want this for any nested format whose record ends can hide inside quotes or comments. The '
         "dialect is the caller's statement about the writer: in 'newick' only the single quote quotes, a "
         'label that begins with a double quote is phylogeny_newick_double_quote_dialect_required and a '
         "quote inside an unquoted label is phylogeny_newick_syntax_invalid; 'bvbrc_double_quoted_names' "
         "reads double quotes too; 'raxml_branch_labels' is read exactly as 'newick' (support values stay in "
         "labels and comments as written). A tree's nodes are listed in preorder, the root as node 0, each "
         "with its parent and child indices (validate_tree_record requires this, so parse_phyloxml's trees "
         'come the same way). A label keeps three forms: raw_label (inside the quotes, a doubled quote still '
         'doubled), decoded_label and label_token; a tip with no label has null fields, not empty strings. '
         'Comments are kept in five positions (before_tree, before_label, after_label, after_length, '
         'after_tree); comments after the last semicolon belong to the tree before them and are not a second '
         "tree. Rootedness comes only from [&R] or [&U] before the tree ('unspecified' with neither; both is "
         'phylogeny_newick_rooted_marker_conflict). With allow_multiple False (the default) a file of '
         'several trees returns nothing but phylogeny_newick_multiple_disallowed: a caller that expects '
         'several says so.\n'
         '- read_fasta_records and parse_aligned_fasta: one reading of FASTA and a variation that adds only '
         "the claim that the rows form a matrix. read_fasta_records keeps each row's raw_header, its "
         'member_label (the first whitespace token, the only id rule), its sequence with case kept, and '
         "every repeated label (the row index, not the label, is a row's identity); rows of different "
         'lengths are ordinary. parse_aligned_fasta runs the same reading, then records observed_row_count '
         'and observed_column_count, the common length, or null when the lengths differ '
         '(phylogeny_alignment_lengths_unequal, an error) or any error was found, and validates it as an '
         "'aligned_fasta' document. Choose read_fasta_records for sequences that were never aligned (inputs, "
         'hits); choose parse_aligned_fasta when a later calculation indexes columns, since the null column '
         'count tells it this is not a matrix. Empty bytes do not make a complete matrix of no rows; rows '
         'with empty sequences do make a complete matrix of zero columns. Spaces and tabs inside a FASTA '
         'sequence are removed with phylogeny_alignment_whitespace_ignored (a qualification); a header with '
         "nothing after '>' keeps its row with phylogeny_alignment_label_missing; sequence text before any "
         'header is phylogeny_fasta_header_missing.\n'
         '- parse_relaxed_phylip: the format declares its size, so the reader checks it rather than trusts '
         "it, and its layout is ambiguous from the text, so the caller names it. layout is 'sequential' "
         "(each row runs to the declared columns) or 'interleaved' (blocks in row order); continuation_ids "
         "is 'repeated' or 'absent'. The code's note on 'absent': a residue group can happen to spell a row "
         'label, and that is not evidence of an id. Labels are whole whitespace-delimited tokens, never cut '
         'at ten characters; spaces inside a sequence group residues and are removed without a '
         "qualification. With repeated ids a continuation line whose first token is not the row's label is "
         "phylogeny_phylip_continuation_id_mismatch (phase 'association'): in a sequential read it starts a "
         'row of its own without claiming to continue the last, in an interleaved read its text joins no row '
         "and the row stays short. The row count and each row's length are checked against the header "
         '(row_count_mismatch, column_count_mismatch), the widths of the pieces in one interleaved block '
         'against each other (block_width_mismatch), and lines left after the rows are trailing_data. A file '
         "of several matrices is not read as one successful alignment (the docstring's words): the lines "
         'after the first matrix are read on as more of it and reported. observed_row_count counts only rows '
         'of exactly the declared length; observed_column_count is the declared count only when nothing was '
         "wrong. 'truncated' means fewer rows or a shorter row than declared, whether the text ran out or a "
         'line could not be placed. Want this adjustment for any format with a header that declares its '
         'size: the header is a claim to compare with what was read.\n'
         "- parse_raxml_partitions: lines 'model, name = ranges' with ranges 'a', 'a-b' or 'a-b\\step', "
         'one-based and inclusive. Each partition keeps what the file wrote (model_token, name, '
         'native_ranges in file order) and adds what a calculation takes by index (columns_0based, the '
         "sorted unique zero-based sites). The caller gives the alignment's real column count; the reader "
         'takes no size from the file. The checks a later calculation needs are given as lists in the value: '
         'uncovered_columns_0based (holes) and overlapping_columns_0based (a site named twice, even within '
         'one partition), each also a diagnostic, and a site at or beyond the column count is '
         "phylogeny_partition_out_of_bounds. The docstring's rule: holes and overlap prevent using the "
         "partitions as a complete cover of the matrix, so completeness is 'complete' only when there is no "
         'diagnostic at all. A line that does not match or holds a bad range (backwards, below 1, a step '
         'below 1) is left out and the rest are read. The model token gives no alphabet. Want this '
         'adjustment for any file that assigns ranges of positions to groups: keep the written form, add the '
         'computed set, and put the coverage checks in the record so the calculation does not read the file '
         'again.\n'
         '- parse_phyloxml: the same stored tree from XML, where the adjustment is what XML brings '
         '(references that fetch or expand, nested metadata, elements with no place in the record); it has '
         'its own lesson.\n'
         '\n'
         'Who calls these: in the library only parse_aligned_fasta is called, by grade_alignment, which '
         "hashes the bytes itself, goes on only with status 'ok' and otherwise raises 'alignment_unreadable' "
         'with the diagnostic codes; a repeated label is caught there, not by the reader, whose job is to '
         'keep the rows as they were. The envelope leaves that choice to the caller: one that can use a '
         'partial read takes the value and its completeness.\n'
         '\n'
         'Fixed values: the diagnostic codes, the three statuses, the two severities, the completeness '
         "words, the dialect and layout words, the comment positions and the symbol set (letters and '*', "
         "'.', '?', '-') are the stored form's vocabulary and the formats' own rules (one-based inclusive "
         'ranges, UTF-8 for Newick and partitions, ASCII for PHYLIP, ASCII or UTF-8 for FASTA by the '
         "caller's choice). None of them takes a decision from an Episode.",
 'shows': 'import hashlib\n'
          'from function_library.readers.phylogeny_formats import parse_aligned_fasta, parse_newick, '
          'parse_raxml_partitions, read_fasta_records\n'
          '\n'
          'def artifact(data):\n'
          '    return {"raw_artifact_ref": "raw:t1", "source_ref": "src:t1", "sha256": '
          'hashlib.sha256(data).hexdigest()}\n'
          '\n'
          'data = b"(A:x,B; (C:-1,\'D;e\':1e-999); (E,F;"\n'
          'trees = parse_newick(data, artifact=artifact(data), dialect="newick", allow_multiple=True)\n'
          'print(trees["status"], trees["value"]["completeness"], [tree["tree_index"] for tree in '
          'trees["value"]["trees"]])\n'
          'print([(d["code"], d["severity"], d["path"]) for d in trees["diagnostics"]])\n'
          'wrong = parse_newick(data, artifact={**artifact(data), "sha256": "0" * 64}, dialect="newick")\n'
          'print(wrong["status"], wrong["value"], [d["code"] for d in wrong["diagnostics"]])\n'
          'cut = b">a first\\nAC GT\\n>b\\nAC"\n'
          'records = read_fasta_records(cut, artifact=artifact(cut), id_rule="first_whitespace_token")\n'
          'alignment = parse_aligned_fasta(cut, artifact=artifact(cut), id_rule="first_whitespace_token")\n'
          'print(records["status"], records["value"]["completeness"], [d["code"] for d in '
          'records["diagnostics"]])\n'
          'print(alignment["status"], alignment["value"]["completeness"], '
          'alignment["value"]["observed_column_count"], [d["code"] for d in alignment["diagnostics"]])\n'
          'ranges = b"DNA, p1 = 1-3\\nDNA, p2 = 3-6\\\\2, 9\\nnot a partition line\\n"\n'
          'partitions = parse_raxml_partitions(ranges, artifact=artifact(ranges), alignment_column_count=8)\n'
          'print(partitions["status"], [(p["partition_index"], p["columns_0based"]) for p in '
          'partitions["value"]["partitions"]])\n'
          'print(partitions["value"]["uncovered_columns_0based"], '
          'partitions["value"]["overlapping_columns_0based"])',
 'runs': 'python',
 'with': ('read_fasta_records',
          'parse_aligned_fasta',
          'parse_relaxed_phylip',
          'parse_raxml_partitions',
          'parse_phyloxml'),
 'seen_in': (('readers/phylogeny_formats.py',
              'shared by all six readers: _input (artifact, bytes and digest checked first), _parameter, '
              '_decode and _Text (byte offsets and CR/LF lines), _diagnostic (asserts the closed code), '
              '_result (status from severities and what is usable), _location'),
             ('readers/phylogeny_formats.py',
              'particular to parse_newick: _newick_segments (semicolons outside quotes and comments), '
              "_NewickReader.label, .suffix and .tree; the loop that keeps each tree's source index and "
              "takes back a failed tree's diagnostics (del diagnostics[before:]); the trailing comments "
              'given to the last tree. .tree validates the record with its place in the returned list, and '
              'the loop sets tree_index and tree_id to the source index, and adds the trailing comments, '
              'after that validation'),
             ('readers/phylogeny_formats.py',
              'particular to read_fasta_records and parse_aligned_fasta: the second calls the first and adds '
              'only _alignment, the equal-length check, the column count and validate_alignment_document; '
              '_sequence with fasta=True is where whitespace is qualified'),
             ('readers/phylogeny_formats.py',
              'particular to parse_relaxed_phylip: new_row and continuation, the sequential and interleaved '
              'branches, and the checks after the loop against the declared counts'),
             ('readers/phylogeny_formats.py',
              'particular to parse_raxml_partitions: the line and range patterns, columns_0based, and the '
              'Counter of memberships from which holes and overlaps are listed; no validator is called'),
             ('forms/phylogeny_format_contracts.py',
              'validate_tree_record and validate_alignment_document, which every tree and alignment record '
              'passes before it is returned; _artifact, the check of the artifact record; _native_number, '
              'null for a token that is not a finite number'),
             ('grading/msa_alignment_sheet.py',
              "grade_alignment: the one caller in the library, which goes on only with status 'ok'"),
             ('tools/bvbrc_msa_alignment.py',
              'where that caller sits: the aligned FASTA is fetched and graded through grade_alignment in '
              'the same unit')),
 'leads_to': (('readers/lessons/phylogeny_formats/parse_phyloxml/xml_is_read_without_resolving_anything_and_each_clade_keeps_only_its_own_annotations.py',
               'What XML adds to this pattern: no DTD or entity resolved, each clade keeping only its own '
               'annotations, elements read but not stored named, and the phylogenies closed before a break '
               'kept.'),
              ('forms/lessons/phylogeny_format_contracts/validate_tree_record/keep_the_source_token_beside_the_number_and_check_they_agree.py',
               'The stored form every tree record passes before it is returned: how the token kept beside '
               'each label and branch length is checked against its value, how locations nest, and how the '
               'preorder numbering is verified.'),
              ('forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py',
               "Why parse_aligned_fasta's null column count means 'not a matrix', and how the alignment "
               "document's observed counts and its word for completeness are held to what was read."),
              ('grading/lessons/msa_alignment_sheet/grade_alignment/an_alignment_graded_against_candidate_groups.py',
               "What the one caller does once an aligned file reads 'ok': it checks the rows are the "
               'sequences that were sent, then grades identity per reference, a score per candidate group '
               'and the conserved sites that tell groups apart.'),
              ('readers/lessons/hmmer_alignment_input_types/alignment_input_diagnostic/what_was_read_is_handed_back_addressed_by_byte_with_one_coded_fault_and_refused_unknown_and_empty_kept_apart.py',
               'The other design for a reader of alignment files: it stops at the first fault, addresses '
               "every value and fault by byte, and keeps 'cannot say what the program would do' apart from "
               'refused and empty.'))}
