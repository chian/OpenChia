LESSON = {'topic': 'One call and one envelope for every grammar of alignment file; each grammar adjusts only its '
          'framing: what ends a row or a block, where the width comes from, and what a character means',
 'use_when': 'reading text files that come in several related grammars into one shape of rows (FASTA-like, '
             'block formats, a format with a size header, sequential or interleaved layouts); deciding what '
             'frames a block, how later blocks are matched to the first, where the column count comes from '
             '(the first row, the sum of the blocks, a header that declares it, a grid derived after every '
             'row is read), which bytes take a column, which are padding and which stand for another '
             'character; adding a reader for a new grammar',
 'files': ('task.py',),
 'says': 'The point: every grammar is read by a decoder with the same call, (content, declared_format=, '
         'alphabet=), that returns the same envelope (see the lesson on what a reader hands back). The '
         'caller declares the grammar and the alphabet; no decoder recognises a format or infers an '
         "alphabet, and none computes weights, scores or a model map (each module's docstring says so). The "
         'grammar has to be declared because grammars read the same bytes differently: read as sequential '
         'PHYLIP, the second line of an interleaved file is more of the first row. So a new grammar is a new '
         'decoder with this call and nothing else changes downstream.\n'
         "What all of them share, each being the outside program's own rule: letters are judged in either "
         "case, all 26 for amino acids and 'ACGTURYMKSWHBVDNXI' for DNA and RNA; the white space is C's "
         '(space, tab, newline, vertical tab, form feed, carriage return); wherever the program uses its '
         "token scanner (a FASTA name, a SELEX line's name, the Clustal header's first token, the numbers of "
         'a PHYLIP header, the test for a blank line) a token is split at space, tab and NUL, because that '
         "scanner matches the NUL that ends its delimiter string (each module's comment says so); a "
         'PSI-BLAST or Clustal row line is split instead at C white space, so a NUL stays inside its name '
         "token and the row's name is cut at it, and a PHYLIP name is its first ten bytes. Every byte a "
         "grammar does not admit in a row is refused where it stands as 'invalid_sequence_byte', with the "
         'valid text before it kept (in every grammar but A2M).\n'
         'The variants, and when a designer wants each adjustment:\n'
         'AFA (aligned FASTA): rows are already as wide as the alignment, and the first row sets the width; '
         "every row must have at least one column ('empty_sequence') and that many "
         "('column_count_mismatch'). Letters and '-', '.', '_', '*', '~' are copied, a space takes no "
         "column, a NUL is an unknown residue (X for amino acids, N otherwise). Choose it when the file's "
         "columns are the alignment's columns.\n"
         "A2M: an upper-case letter or '-' is a consensus column, a lower-case letter is an insertion "
         "between two consensus columns, which has no column in the row; space, tab, '.' and 'O' (a free "
         "insertion marker) take no column. The first row's count of consensus columns is the count for "
         "every row ('a2m_consensus_count_mismatch', found as soon as a row passes it, or at the row's end "
         'when it falls short; when the first row had none, at the end of any row that has one). Only when '
         'every row is read is the grid built: each slot (before the first consensus column, between two, '
         "after the last) is as wide as the longest insertion any row has there; an 'RF' annotation is "
         "written from the grid ('x' for a consensus column, '.' for an insertion column, basis "
         "'native_format_derivation'), and each row is laid out slot by slot with '-' filled into the "
         "insertion columns it leaves empty ('native_gap', basis 'a2m_insert_slot'). The whole structural "
         'pass of a line runs before any letter on it is checked against the alphabet, as in the program, so '
         'a line with two faults is reported for the one the program reaches first. Choose it when '
         'insertions are marked by case; the width is then not in any one row and is known only at the end.\n'
         "Both FASTA-like grammars: one alignment per file, so every '>' after the first begins a row, never "
         "a new record; a line before the first header that is not blank is 'invalid_header'; the name is "
         "the first token after '>' and the description is the rest of the line; a header with no name is "
         "'invalid_header' for AFA when the line is only '>' and 'missing_name' otherwise (AFA tests the "
         'length before it scans for a token, A2M goes straight to the scan).\n'
         'The block grammars: the first block names the rows, later blocks repeat them in the same order '
         "('row_order_mismatch', 'row_count_mismatch'), and the width is the sum of the blocks' widths. In "
         'the data of a row a NUL is an unknown residue (X or N) as in AFA, and a space is a gap only in '
         'SELEX; in PSI-BLAST it is refused.\n'
         '- PSI-BLAST: blank lines end a block; a line is a name and then the whole rest of the line; the '
         "block's first line fixes where the sequence starts and how wide it is, and every later line must "
         "match ('block_geometry_mismatch'). The format has no annotation line, so 'RF' is derived from "
         "case: a capital marks the column 'x', a small letter '.', a column with neither stays '-', a "
         "column with both cases in one block is 'psiblast_case_conflict'. Its symbols are stricter: '.', "
         "'_', '*', '~', 'O' and 'o' are refused. Use it when a blank line is the only separator.\n"
         "- Clustal and Clustal-like: a header line first (for Clustal its first token begins 'CLUSTAL'; for "
         "both the word 'alignment' follows that token); a row is a name and one token, and as in PSI-BLAST "
         "every row of a block must start at the column of the block's first row and be as wide "
         "('block_geometry_mismatch'); a block ends at a consensus line, made only of space, '.', ':', '*' "
         "or NUL (an empty line counts), kept as a consensus event, and a file that ends before a block's "
         "consensus line is 'missing_consensus_line'. Use it when every block has a line that says where it "
         'ends.\n'
         "- SELEX: '#' lines that are not '#=' are comments, blank lines end a block, '#=RF', '#=MM', "
         "'#=CS', '#=SS' and '#=SA' are annotations. The first block fixes a template of line kinds in order "
         '(RF and CS once, SS and SA once after each sequence and never before the first) and every later '
         "block must match it ('annotation_order_mismatch', 'annotation_cardinality_mismatch', "
         "'row_count_mismatch'). Rows may start and end at different columns: the block's width runs from "
         'the leftmost to the rightmost data of any line, all right edges are found before any row is laid '
         "out (as in the program), and a row that stops short is filled with '-' ('native_gap', basis "
         "'selex_physical_columns'), an annotation with '.'. A space inside the data stands for a gap (an "
         "alias to '-'); repeated MM lines of a block overwrite the same stretch; CS is kept as 'SS_cons'. "
         'Use it when rows are ragged and annotations sit between them.\n'
         "PHYLIP: the first non-blank line declares the size, rows then columns, read as the program's C "
         "routine reads an integer (decimal, '0x' hexadecimal or a leading '0' octal, leading white space "
         "allowed, text after the digits ignored); fewer than two numbers is 'invalid_header', no digits or "
         "more than 32 bits is 'phylip_dimension_invalid' (with the limit as 'expected' when it is too "
         'large). The declared size is kept beside what was read and the body is held to it, never padded or '
         "trimmed: a size a file states about itself is evidence to test, not the answer. A row's name is "
         "the first ten bytes of its first line with the spaces at its ends cut and any inside turned to '_' "
         "('missing_name' for a shorter line, 'invalid_name_byte' for a byte below 32 or equal to 127); the "
         "sequence starts at byte ten. Letters and '-', '.', '*' are copied; space, tab and the digits 0 to "
         "8 take no column; a NUL is X or N, '?' is '~', and 'O' is a letter for amino acids but a gap '-' "
         'for DNA and RNA.\n'
         "- interleaved ('phylip'): the first block carries the names, later blocks only sequence; a block "
         "ends at a blank line, the file's end or the declared number of rows; a block with fewer rows than "
         "declared is 'row_count_mismatch', and every row of a block must add as many columns as its first "
         "row ('block_geometry_mismatch'); blocks go on until the width reaches the declared one. A file "
         "that ends at any other width, short of it or past it, is 'column_count_mismatch' (refused); a "
         'width that reaches or passes it with more text after it closes the alignment there (the next line '
         "begins the next record), and a width past the declared one is then 'invalid' with status 0.\n"
         "- sequential ('phylips'): each row is read whole, over as many lines as it takes to reach the "
         'declared width; a row that runs past the declared width while more text follows is '
         "'column_count_mismatch' (refused, the next line kept as an 'invalid' event and not as a row); a "
         "last row that ends the file at another width is 'invalid' with status 0; a file that ends before "
         "all rows is 'row_count_mismatch'. It has no block count (None).\n"
         'A PHYLIP file may hold several alignments one after another. Use a declared size when the format '
         'gives one, and keep the three kinds of trouble apart: refused (status 7), cannot follow the '
         'program (a high byte in the header numbers or a name, a count of zero or less: no status), '
         "accepted but the wrong width (status 0, 'invalid').\n"
         "To read a new grammar: find what frames a row or a block, fix the first block's geometry or "
         'template, hold every later block to it, take the width from where the grammar puts it, and mark '
         'text the format derives (RF from case or grid, the fills of A2M and SELEX) with a basis that says '
         'it comes from the format and not from a source byte.\n'
         'Fixed numbers: the ten-byte name, the letter sets, the ignored sets, the aliases, the 32-bit '
         "limits, and the room a first A2M row with no consensus column allots to a later row's insertions "
         "(its count plus its last line's length plus one, mirrored from the program's last allocation, as "
         "the code's comment says) are the formats' and the program's own; none takes a decision from an "
         'Episode.',
 'shows': 'from function_library.readers.hmmer_alignment_input_fasta import decode_native_fasta_alignment\n'
          'from function_library.readers.hmmer_alignment_input_blocks import decode_native_block_alignment\n'
          'from function_library.readers.hmmer_alignment_input_phylip import decode_native_phylip_alignment\n'
          '\n'
          "afa = decode_native_fasta_alignment(b'>a\\nACGT\\n>b\\nAC.T\\n', declared_format='afa', "
          "alphabet='DNA')\n"
          "assert [row['aligned_sequence'] for row in afa['records'][0]['rows']] == ['ACGT', 'AC.T']\n"
          "a2m = decode_native_fasta_alignment(b'>a\\nAC-GT\\n>b\\nACcc-GT\\n', declared_format='a2m', "
          "alphabet='DNA')['records'][0]\n"
          "print(a2m['column_annotations']['RF']['text'], [row['aligned_sequence'] for row in a2m['rows']])\n"
          "psi = decode_native_block_alignment(b'a  ACD\\nb  AC-\\n\\na  EF\\nb  GH\\n', "
          "declared_format='psiblast', alphabet='amino')['records'][0]\n"
          "assert [row['aligned_sequence'] for row in psi['rows']] == ['ACDEF', 'AC-GH'] and "
          "psi['column_annotations']['RF']['text'] == 'xxxxx'\n"
          "selex = decode_native_block_alignment(b'a ACD\\nb AC\\n\\n', declared_format='selex', "
          "alphabet='amino')['records'][0]\n"
          "assert [row['aligned_sequence'] for row in selex['rows']] == ['ACD', 'AC-']\n"
          "blocks = decode_native_phylip_alignment(b' 2 6\\nseqone    ACG\\nseqtwo    "
          "A-G\\n\\nTTT\\nCCC\\n', declared_format='phylip', alphabet='DNA')['records'][0]\n"
          "whole = decode_native_phylip_alignment(b' 2 6\\nseqone    ACG 123TT\\n          T\\nseqtwo    "
          "A-GCCC\\n', declared_format='phylips', alphabet='DNA')['records'][0]\n"
          "assert [row['aligned_sequence'] for row in blocks['rows']] == [row['aligned_sequence'] for row in "
          "whole['rows']] == ['ACGTTT', 'A-GCCC']\n"
          "assert (blocks['block_count'], whole['block_count']) == (2, None)\n"
          "wide = decode_native_phylip_alignment(b' 2 6\\nseqone    ACGTTT\\nseqtwo    AAG\\n', "
          "declared_format='phylips', alphabet='DNA')\n"
          "assert (wide['end_state'], wide['records'][0]['reader_state'], "
          "wide['records'][0]['native_status_equivalent']) == ('eof', 'invalid', 0)\n",
 'runs': 'python',
 'seen_in': (('readers/hmmer_alignment_input_fasta.py',
              'the plainest variant: afa_sequence copies a row as it stands and finish_row holds it to the '
              "first row's width; a2m_sequence counts consensus columns and insertions, and expand_a2m "
              "builds the grid, the derived RF and the 'native_gap' fills; header() reads the name"),
             ('readers/hmmer_alignment_input_blocks.py',
              '_BlockDecoder.psiblast frames by blank lines and derives RF from case; clustal reads the '
              'header and ends each block at its consensus line; selex_block and selex fix the template and '
              'lay ragged rows on common columns; sequence() holds the symbol rules, stricter for PSI-BLAST, '
              'a space as a gap for SELEX'),
             ('readers/hmmer_alignment_input_phylip.py',
              'header() and _integer read the declared size as the C routine does; named_row reads the '
              'ten-byte name; interleaved and sequential_read are the two layouts; complete() marks a width '
              "that is not the declared one 'invalid' with status 0"),
             ('readers/hmmer_alignment_input_validation.py',
              "_segments holds each grammar's copy symbols, aliases and 'native_gap' basis; _annotations the "
              'tags each admits; _native_record allows declared counts only for PHYLIP and a block count '
              'None only for AFA, A2M and sequential PHYLIP'),
             ('readers/hmmer_alignment_preparation_data.py',
              "_decoded_alignment_records picks the decoder by the declared format: 'afa' and 'a2m' to the "
              "FASTA-like one, 'phylip' and 'phylips' to the PHYLIP one, the rest of the native formats to "
              'the block one; Stockholm and Pfam keep their own parser')),
 'leads_to': (('readers/lessons/hmmer_alignment_input_fasta/decode_native_fasta_alignment/a_reader_binds_the_bytes_picks_the_grammar_and_the_alphabet_and_checks_the_decoder_s_envelope_before_use.py',
               'The path in which the declared grammar picks one of these decoders.'),
              ('readers/lessons/hmmer_alignment_input_types/alignment_input_diagnostic/what_was_read_is_handed_back_addressed_by_byte_with_one_coded_fault_and_refused_unknown_and_empty_kept_apart.py',
               'The envelope every grammar returns, and what survives a failed read in each.'),
              ('readers/lessons/hmmer_alignment_input_alphabet/infer_hmmer_alignment_alphabet/a_fact_the_program_guesses_before_reading_is_given_or_found_by_replaying_its_pre_read_as_a_recorded_scan_that_can_be_audited.py',
               'Where the alphabet every decoder is handed comes from.'))}
