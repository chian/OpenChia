LESSON = {'topic': 'A profile model file is read cell by cell: each number keeps what the file wrote, the value made '
          'of it and a state, in one cell shape for every encoding, adjusted for text logarithms, binary '
          'floats and rounded integer scores',
 'use_when': 'reading the numbers an outside program writes (a profile model, a matrix, a scored table) into '
             'controlled data that later steps recalculate from, when the same object can come in several '
             "encodings (text, binary, an older version's text), when a zero must be told from a number too "
             'small to hold and a missing value from a malformed one, and when a saved cell must later be '
             'checked against the source it was read from',
 'files': ('task.py',),
 'says': 'The point: every number of the file becomes one cell that keeps, side by side, what the file wrote '
         '(the token, or for binary the raw bytes and their byte span), the value made of it (the '
         'probability, and the logarithm or score the file stored) and a state saying how it came out. The '
         "probability is filled only for the states 'structural_zero' and 'finite'; for every other state it "
         'is None and the source stays. The reader only extracts: it normalises nothing, rounds no number '
         "the file wrote, converts no model into another program's, and never repairs or drops a cell. A "
         'cell it cannot use stays with its state, and the fault (unless the state is left for the '
         'calculation to judge, as some older text cells are, below) is an issue from one closed list '
         '(ISSUE_CODES, which _issue asserts on, so a new kind of fault means a new code) beside the data, '
         'naming the record, field, position and line. Because the source stays in the cell, a later step '
         'can rebuild the cell from it and tell a zero from a number too small to hold, a missing reference '
         'from a malformed one, and a fault in one position from a fault in the whole file.\n'
         '\n'
         'One cell shape, three encodings: every cell has token, negative_log_probability, probability and '
         "state; the binary and older text cells add a 'source'. What is adjusted in each:\n"
         "- Text of the third version (the base, inside extract_hmmer_models, _Reader.record's "
         "distribution): the file writes minus the natural logarithm. '*' is 'structural_zero' with "
         "probability 0.0; a number not below 0 is 'finite' with probability exp(-x); a number so large that "
         "exp(-x) is 0.0 is 'underflow', the number kept, the probability None, issue "
         "'probability_underflow' (the number is known and the probability is not 0); anything else is "
         "'invalid' with 'probability_token_invalid'. Only '*' gives a zero. The token is the source, so "
         'there is no source block.\n'
         '- Binary floats (binary_probability_cell, called for every cell by both binary readers): the file '
         'stores the probability itself as four bytes of IEEE 754 binary32, in the byte order the reader '
         'found from the magic number. The token is None; the source keeps the encoding, the bytes in hex '
         'and their byte range. The value is a probability only if it is finite and from 0 to 1: exactly 0 '
         "is 'structural_zero' (a binary file has no star, so a stored zero is the zero), above 0 'finite'. "
         'Anything else (not finite, out of range, not four bytes, an offset that is not a non-negative '
         "integer, a byte order other than little or big) is 'invalid' with the bytes kept: the number is "
         "not clipped, rounded or replaced, and the readers issue 'binary_probability_invalid'. Nothing is "
         'computed, so there is no underflow state.\n'
         "- The older version's text (hmmer2_probability_cell, called for every score token by the older "
         'text reader): the file stored only a rounded integer log-odds score in thousandths of a bit '
         'against a reference, so the probability cannot be recovered, only rebuilt nominally as q * '
         "exp(score * 0.00069314718) rounded to binary32, the retained reader's own expression "
         '(0.00069314718 is the natural logarithm of 2 over 1000). The source keeps the integer, the '
         'reference and the nominal value, and the cell calls it nominal. The reference is one of three '
         "closed forms: 'unit' (q is 1), 'uniform_alphabet' with a positive denominator (q is 1 over it in "
         "binary32), and 'nule' with a cell index (q is the null emission cell passed in, which is accepted "
         'only if it is a whole cell of this kind with a uniform_alphabet reference and equals what this '
         'function gives for its own token: rebuilt and compared, never trusted). The reader picks the form '
         "by field: null emissions are uniform over the alphabet's width, every transition row (special, "
         "null, begin and each position's) is unit, match and insert cells are nule. Every way the "
         "arithmetic can come out has its own state: 'structural_zero' (only '*'), 'finite' (above 0 up to "
         "1), 'quantized_out_of_range' (above 1: the nominal value stays inspectable, no probability), "
         "'underflow' (rounds to 0 although the score is finite, or the reference cell is itself an "
         "underflow), 'reference_missing' (nule and no reference cell), 'invalid' (a malformed token, "
         'reference or reference cell, or arithmetic that overflows). A finite score against a reference '
         "that is exactly 0 has no defined answer: the nominal value is 0.0, the state stays 'invalid', and "
         'it is deliberately not called underflow. The older text reader issues only '
         "'probability_token_invalid' and 'probability_underflow'; out-of-range, missing-reference and "
         'arithmetic-invalid cells are kept without an extraction issue, because their numerical '
         "qualification is the calculation's task (the validator maps them to "
         "'nominal_probability_out_of_range' and 'probability_reference_missing').\n"
         'When a designer wants which: keep and check the token where the file writes a transform that is '
         'recomputed exactly from the text; keep the bytes and their span where the value is stored in '
         'binary and there is no token; keep the integer, its reference and a value named nominal where the '
         'file stored only a rounded transform, so that the cell does not pretend to hold the original '
         'number, and give each way the rebuild can fail a state of its own so that the calculation decides '
         'what each is worth.\n'
         '\n'
         'One decoder for reading and for checking. binary_probability_cell and hmmer2_probability_cell are '
         'each called by the reader for every cell and again by validate_hmmer_probability_cell on the saved '
         'source, which requires the saved cell to equal the rebuild. A saved cell then passes only if it is '
         'exactly what decoding its own source gives; a hand-edited probability or changed bytes fail by '
         "comparison, and no second copy of the decoding can drift from the reader's. (A binary cell moved "
         'to another offset is refused before the comparison: the validator first requires its byte span to '
         "lie inside the record's locator and to be the very slot of that field, position and cell; for an "
         'older text cell it works out the reference the field must have and refuses any other.) Build a '
         'decoder of a stored value this way whenever a saved record will later be checked against what it '
         "came from. The third version's text cell is not built so: its rule lives inline in the reader, and "
         'the validator holds a second copy of it (the token read again, exp(-logarithm) required to equal '
         'the probability), so a change to one has to be made in the other.\n'
         '\n'
         'Names and units only where the source establishes them. The same care goes for numbers that come '
         "as a calibration. hmmer2_evd_calibration turns the older version's one pair into a calibration: "
         'the file writes mu then lambda and uses them as exp(-lambda * (score - mu)) on a bit score, so mu '
         "has unit 'bit', lambda 'inverse_bit', and the mode is None, since the older format implies no "
         "calibration of the newer format's search stages and none is made up. It returns None for anything "
         'that is not exactly two finite numbers, each equal to its token, with lambda above 0; nothing is '
         'repaired and no partial calibration is given, and the original rows stay separately in the '
         "record's legacy block with their defects. The older text reader issues 'calibration_invalid' when "
         "it gets None; the older binary reader calls it once both numbers were read. In the third version's "
         "text a STATS line's parameters are named by the statistic the line names (VLAMBDA lambda, VMU mu, "
         'FTAU tau; MSV and VITERBI mu and lambda, FORWARD tau and lambda), and the revision says which '
         'statistics and how many tokens a line must have (revision a: VLAMBDA, VMU, FTAU on three tokens; '
         "the later ones: MSV, VITERBI, FORWARD on four, each LOCAL); a parameter past the statistic's names "
         'gets name and unit None, a malformed line is kept as a calibration entry with '
         "'calibration_invalid', and a set that is not all three is 'calibration_incomplete'.\n"
         '\n'
         'The rest of the text reading keeps what was written beside what was made of it. Headers are kept '
         'in order with their tag, value, tokens and line; a header that must occur once and occurs twice '
         "reads as absent with 'header_duplicate', never as the first of them; a header a revision does not "
         "have is a fault when present ('header_revision_incompatible': MAXL before c, CONS before e, MM "
         'before f); a header number of the wrong width, not a number or out of its range keeps its header '
         "and gets value None with its own code. A row is taken as the next position's by its first token "
         "being an integer and the row being at least as wide as a match row with the revision's "
         "annotations, so a missing insert or transition row is reported ('distribution_missing') at the "
         "position it belongs to and the next position's row is not read as the missing one; a position "
         'number that is not the previous plus one, and a length header that is not the number of positions '
         "read, are issued ('position_order_invalid', 'length_mismatch') with every position kept. Bytes "
         "that are not UTF-8 are kept through reversible escapes and reported ('text_encoding_invalid').\n"
         '\n'
         'Records and how many there are. Every encoding names a record by the occurrence that carried it '
         "and its zero-based ordinal ('<occurrence_id>#model/<n>') with a locator (the artifact, the "
         'ordinal, the byte span, and for text the line span; None for binary): names and identical bytes '
         'never collapse two records. The eight-field occurrence is copied unchanged and refused unless its '
         'fields and types are exact; arguments of the wrong shape give the issues and no record, and no '
         'identity is invented. The population says how many were read and whether that is all, so that a '
         "caller never reads a short count as the whole: {'decoded_count', 'complete', 'state'}, the count "
         "including records that carry faults, and the state 'decoded', 'partial' (records and a fault, such "
         "as a record not closed by '//', which is kept with 'record_unterminated'), 'invalid', or "
         "'unsupported' (no record and a revision tag or magic number the reader does not know; in the text "
         'readers the count is then None, not 0). A size or digest that does not match the bytes makes the '
         "state 'invalid', because the records' tie to that artifact can no longer be trusted, while the "
         'decoded records are still returned; a capture that is not complete makes the population not '
         "complete. Both text readers leave 'probability_underflow' out of the faults, so a model whose only "
         'issue is an underflow still reads as complete. More than one alphabet or revision in a file is an '
         'issue, not a stop.\n'
         '\n'
         "The circumstance: an outside program's file is the evidence, and numbers calculated from it later "
         '(perhaps by another Episode, from a saved copy) will be relied on. None of these functions raises '
         'for a bad file or a bad cell; each returns a cell, None (the calibration) or the envelope with its '
         "issues. The numbers fixed here are the formats' own (seven transitions, the alphabets' letters, "
         'the revision letters, the 32-bit checksum range, four bytes, the range 0 to 1, the constant of the '
         "older reader's expression, the three reference forms); no Episode makes a decision that any of "
         'them takes away.',
 'shows': 'import hashlib, struct\n'
          'from function_library.readers.hmmer_model_data import extract_hmmer_models\n'
          'from function_library.readers.hmmer_model_source_cells import binary_probability_cell, '
          'hmmer2_evd_calibration, hmmer2_probability_cell\n'
          '\n'
          "text = '\\n'.join(['HMMER3/f [3.4 | Aug 2023]', 'NAME toy', 'LENG 1', 'ALPH DNA', 'RF no', 'MM "
          "no', 'CONS yes', 'CS no', 'MAP yes',\n"
          "    'HMM A C G T', 'm->m m->i m->d i->m i->i d->m d->d',\n"
          "    'COMPO 1.38629 1.38629 1.38629 1.38629', '1.38629 1.38629 1.38629 1.38629', '0.0 * 0.0 "
          "0.69315 0.69315 0.0 *',\n"
          "    '1 0.69315 1.38629 x 2000.0 1 a - - -', '1.38629 1.38629 1.38629 1.38629', '0.0 * * 0.69315 "
          "0.69315 0.0 *', '//', ''])\n"
          'raw = text.encode()\n'
          "occurrence = {'occurrence_id': 'o1', 'direction': 'output', 'role': 'models', 'ordinal': 0, "
          "'artifact_ref': 'a.hmm',\n"
          "    'sha256': hashlib.sha256(raw).hexdigest(), 'size_bytes': len(raw), 'completeness': "
          "'complete'}\n"
          "result = extract_hmmer_models(raw, occurrence=occurrence, format='hmmer3_ascii')\n"
          "record = result['records'][0]\n"
          "assert record['record_key'] == 'o1#model/0'\n"
          "cells = record['positions'][0]['match']['cells']\n"
          "assert [c['state'] for c in cells] == ['finite', 'finite', 'invalid', 'underflow']\n"
          "assert cells[2]['token'] == 'x' and cells[3]['probability'] is None and "
          "cells[3]['negative_log_probability'] == 2000.0\n"
          "assert [i['code'] for i in result['issues']] == ['probability_token_invalid', "
          "'probability_underflow']\n"
          "assert result['population'] == {'decoded_count': 1, 'complete': False, 'state': 'partial'}\n"
          '\n'
          "zero = binary_probability_cell(struct.pack('>f', 0.0), byte_start=0, byte_order='big')\n"
          "assert zero['state'] == 'structural_zero' and zero['token'] is None\n"
          "big = binary_probability_cell(struct.pack('<f', 2.0), byte_start=8, byte_order='little')\n"
          "assert big['state'] == 'invalid' and big['probability'] is None and big['source']['raw_hex'] == "
          "struct.pack('<f', 2.0).hex()\n"
          '\n'
          "unit = {'kind': 'unit'}\n"
          "assert hmmer2_probability_cell('0', reference=unit)['probability'] == 1.0\n"
          "up = hmmer2_probability_cell('1000', reference=unit)\n"
          "assert up['state'] == 'quantized_out_of_range' and up['probability'] is None and "
          "up['source']['nominal_probability'] > 1\n"
          "assert hmmer2_probability_cell('-5', reference={'kind': 'nule', 'cell_index': 0})['state'] == "
          "'reference_missing'\n"
          "null_zero = hmmer2_probability_cell('*', reference={'kind': 'uniform_alphabet', 'denominator': "
          '4})\n'
          "against_zero = hmmer2_probability_cell('100', reference={'kind': 'nule', 'cell_index': 0}, "
          'reference_cell=null_zero)\n'
          "assert against_zero['state'] == 'invalid' and against_zero['source']['nominal_probability'] == "
          '0.0\n'
          '\n'
          "evd = hmmer2_evd_calibration(['-10.5', '0.25'], [-10.5, 0.25], line=7)\n"
          "assert evd['mode'] is None and [p['unit'] for p in evd['parameters']] == ['bit', 'inverse_bit']\n"
          "assert hmmer2_evd_calibration(['1', '2'], [1, 3]) is None",
 'runs': 'python',
 'seen_in': (('readers/hmmer_model_data.py',
              'extract_hmmer_models and _Reader.record: the base cell rule (distribution), the headers kept '
              'with their tokens and lines, the STATS names by statistic and the statistics expected by '
              "revision, the row that is taken as the next position's (match_like, take), the record key and "
              "locator, and the population that leaves 'probability_underflow' out of the faults; _issue and "
              'ISSUE_CODES are the one closed list every encoding uses; _occurrence_valid is the one test of '
              'the eight occurrence fields'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              "calls the reader's _occurrence_valid to refuse a source or output occurrence whose eight "
              'fields are not exact, so the occurrence is judged by one test wherever it travels'),
             ('readers/hmmer_model_source_cells.py',
              'the adjusted cell decoders shared by reader and validator: binary_probability_cell (bytes and '
              'span kept, 0 to 1 or invalid), hmmer2_probability_cell (integer score, closed reference '
              'forms, nominal value, a state for every way the rebuild can fail, the nule reference cell '
              'rebuilt and compared), and hmmer2_evd_calibration (names and units only for an exact pair, '
              'otherwise None)'),
             ('tools/hmmer_model_binary.py',
              "the third version's binary reader: binary_probability_cell for every cell in the byte order "
              "of the magic number, 'binary_probability_invalid' for an invalid one, the calibration named "
              'by its layout slots, the same record key'),
             ('tools/hmmer_model_binary2.py',
              "the older version's binary reader: the same cell decoder, and hmmer2_evd_calibration once "
              'both numbers were read'),
             ('tools/hmmer_model_legacy.py',
              "the older version's text reader: the reference picked by field, the reference cell passed for "
              'nule, only token and underflow faults issued, other states kept for the calculation; '
              "'calibration_invalid' when the calibration is None; underflow left out of the faults"),
             ('calculations/hmmer_model_calculations.py',
              'validate_hmmer_probability_cell: the binary and older text cells rebuilt with the same '
              "decoders and required equal; the third version's text cell checked by a second copy of its "
              'rule; each state mapped to a validation state')),
 'leads_to': (('readers/lessons/hmmer_model_data/extract_hmmer_models/the_model_extraction_is_the_one_envelope_for_three_encodings_and_is_checked_against_its_bytes_before_it_is_used.py',
               'The path these cells travel: one envelope for the three encodings, the recalculation that '
               'checks every saved cell again, and the check that a supplied extraction is what its bytes '
               'give.'),
              ('calculations/lessons/hmmer_model_calculations/validate_hmmer_probability_cell/a_saved_cell_is_accepted_only_if_rebuilding_it_from_its_own_source_gives_exactly_the_saved_cell.py',
               'The other side of the shared decoders: how a saved cell is rebuilt from its own source and '
               'what each state becomes there.'))}
