LESSON = {'topic': 'Decoding the numbers of a saved model file exactly as the file declares them: shaped by the '
          'storage order it states, never rescaled, each real number decoded exactly and one too small or '
          'too large to hold reported as unavailable and never made zero, a bad array withheld whole at no '
          'cost to its neighbours, and every number handed back with a statement of what it is and nothing '
          'combined from it',
 'use_when': "numbers are worked out from a saved sheet of an outside program's model or matrix file (flat "
             'stored arrays with dimensions and a storage-order flag, real numbers stored as mantissa, base '
             'and exponent, several independent arrays any of which may be cut off, wrongly typed or the '
             'wrong size), and the step that later judges or compares them must get exactly what the file '
             'holds, know what each number is, and never be handed a false zero, a guessed layout or half an '
             'array',
 'files': ('task.py',),
 'says': 'The point: calculate_blast_pssm_components(sheet) turns the saved sheet of a scoring-matrix model '
         'into numbers and decides nothing about them. Every number is what the file declares, decoded '
         'exactly, or it is withheld with a coded issue that says why; nothing is filled in, guessed from '
         'the common case, rescaled or combined. It works from the sheet alone (no file, no process), '
         'returns copies, and gives the same result when run again on the same sheet. A designer whose '
         'Episode must read the numbers of any outside model builds its decoder the same way, so that '
         'whatever judges the numbers later judges what the file really says.\n'
         '\n'
         'Shape is read, never assumed. A matrix is stored as one flat list of M times N values (M residue '
         'rows, N positions) and comes back as N lists of M values: output[p][r] is input[r*N + p] when the '
         'file says byRow, input[p*M + r] when it does not, and the list must hold exactly M times N values. '
         "An absent byRow is false, the format's own default, and 'native_order' still shows that it was "
         "absent ('reported_by_row' null, 'effective_by_row' false). A byRow that is not a truth value, or "
         'lies under a field the parser marked malformed, leaves the order unknown, and then every matrix in '
         "the file is 'incompatible' with 'array_order_unavailable' rather than laid out one way or the "
         'other, while the vectors, which do not depend on the order, are still decoded; dimensions that are '
         "not positive integers give 'dimensions_invalid' and no matrix. The scores are not divided by the "
         "scaling factor: they stay the model's own integers, with the scaling factor beside them among the "
         'statistics. Row labels are kept apart from the values: M supplied strings are used as given and '
         "never re-sorted ('alphabet_source' 'rowLabels'); supplied labels that do not fit give "
         "'row_labels_incompatible'; with none supplied, a protein of 26 or 28 rows takes the first 26 or 28 "
         "symbols of the format's 28-symbol amino-acid table, a nucleotide model of 16 rows the format's "
         "16-symbol table, and anything else 'alphabet_unavailable'. When labels are null the matrix is "
         'still returned by row number, so a consumer that needs only the numbers loses nothing.\n'
         '\n'
         'A real number is decoded exactly and rounded once. The file writes a REAL as mantissa, base (2 or '
         '10) and exponent; a base-10 value becomes an exact Decimal, a base-2 value an exact Fraction, a '
         'decimal literal the sheet kept as a token an exact Decimal, and each is converted to a float once; '
         "a mantissa of 0 is a true 0.0. Then a value that is not finite ('real_nonfinite', the words "
         'PLUS-INFINITY, MINUS-INFINITY, NOT-A-NUMBER, NaN and Infinity included), too large to hold '
         "('real_unrepresentable'), or not zero but rounding to zero ('real_underflow') is refused; any "
         "other malformed value is 'real_invalid'. The code's words: a nonzero value rounding to zero is "
         'unavailable with an issue, never measured zero. The integer fields (the score matrix, the residue '
         'counts, the interval sizes, the counts of matching sequences and the scaling factor) are held to a '
         "plain integer, and a real, a truth value or text is 'integer_invalid'; nothing is cast to fit. The "
         'original value stays in the sheet, so nothing is lost by refusing it.\n'
         '\n'
         'Each array stands alone. Every array the format defines (four matrices, six per-position vectors) '
         "gets one word in 'array_status' under its native path: 'available' (every value decoded), "
         "'unavailable' (not in the file, or a value in it underflows, overflows or is not finite) or "
         "'incompatible' (there but not fitting: under a field the parser marked repeated, wrongly typed or "
         'cut off, not a list, the wrong count, a value of the wrong kind, or dimensions or order unknown). '
         'An array that is not available is null whole; there is never half an array. Each loss is also an '
         'issue with its code and the path of its field, with the index for a value inside an array. Because '
         'each array is decoded by its own call, a wrong-sized vector leaves the score matrix beside it '
         'fully decoded, and a record cut off in one place still gives what lies elsewhere. A bad statistic '
         'is null with its issue and the other statistics are still decoded. When the final data is present, '
         'an absent lambda, kappa or h, or one under a field the parser marked malformed, is '
         "'statistic_missing', the other statistics may simply be absent, and an absent scaling factor is 1; "
         'when the final data is absent there is no statistic issue and every statistic, the scaling factor '
         'too, is null.\n'
         '\n'
         'The statuses say how much may be relied on and are decided from the matrices. A record is '
         "'complete' when a matrix is available and the record has no issue at all, which includes the "
         "parser's own issues for the record, a missing lambda, kappa or h, an alphabet that could not be "
         'named and the master: the master (the sequence the model was built from) is decoded in the same '
         "call by the shared _master with the matrix's own column count, so a file with no query is "
         "'partial' ('master_missing') however well its numbers decoded, and a nucleotide model is never "
         "'complete', since the master is read only for a protein ('master_molecule_incompatible', or "
         "'master_missing' when there is no query). 'partial' is a record with a matrix and any issue. With "
         "no matrix the record is 'incompatible' when an array is incompatible, the dimensions were invalid, "
         "or the parser found the file's syntax bad, the file cut off, a field repeated or a field of the "
         "wrong type, and otherwise 'unavailable'; when every array is unavailable an 'array_missing' issue "
         "is added. The sheet is 'complete' only when every record is and no issue exists anywhere, "
         "'partial' when any record gave a matrix, then 'incompatible', then 'unavailable'. A consumer reads "
         "the status for how far to rely on the result and 'array_status' for which arrays it may take.\n"
         '\n'
         "Every number comes with what it is. Beside the numbers the result carries 'definitions', the same "
         'for every call because it describes the format: for each matrix, vector, statistic, the '
         'dimensions, the alphabet, the master and the native parameters, its source path in the file, its '
         'formula, its units (said to be not declared where the format does not declare them), the '
         'population it is counted over, what its absence becomes, what it is and is not, and its '
         "uncertainty ('not supplied by this format'). It names the version of the format's source files the "
         "code tables are pinned to, states the defaults as defaults while the sheet's record of what was "
         "present is left unchanged, and says under 'no_combination' that no sum, probability, annotation "
         'confidence, generated sequence, family prevalence or statistical uncertainty is made: a frequency '
         'ratio is not a probability, the number of independent observations is not independent biological '
         "replicates, the model's statistics are not annotation correctness. This is a calculation and not a "
         'judgement: it holds no threshold, grade or weight. What the numbers mean for an answer is for the '
         'step that judges, which reads from the block what each number is.\n'
         '\n'
         'The other behaviour is in the same code: a sheet that is not the shape the reader makes (its keys, '
         'finite plain JSON, unique record ordinals, known issue codes) raises ValueError before any record '
         'is read, since it is an edited sheet or not this kind of sheet; only what is wrong inside the '
         "model's own content is recorded and survived. The readers of an iterated search check each saved "
         'model sheet they hold with that same sheet check, reached through this module.\n'
         '\n'
         'The variation: a number too small to hold kept as its log. The weighing of the functions a hit '
         'list carries (calculations/*_evidence_blast_vdb_function_calculators.py, _kernel) meets the same '
         'edge from the other side and is adjusted. There the weights are powers of a score difference that '
         'the code itself works out, and all its arithmetic is done on base-2 logs (summed relative to the '
         'largest), so a weight that is positive but below what a float holds is not refused: it is kept as '
         "an exact finite log with the status 'underflow', no linear value and an issue naming the cell, "
         "while a weight that is mathematically zero is 'zero' with the value 0.0. Both keep a true zero "
         'apart from a number too small to hold and never let the second become the first; they differ in '
         'where the exact value survives. Here it survives in the saved sheet, since the decoder does no '
         'arithmetic on what it decodes; there it survives as the log, which is the quantity the later sums '
         "use. A designer wants the log when the number is made by the Episode's own arithmetic and later "
         'steps go on computing with it; the plain refusal when the number is decoded from a file whose '
         'original is kept beside the result.\n'
         '\n'
         "Fixed numbers, none of them an Episode's decision: 26, 28 and 16 and the order of the tables are "
         "the format's own code tables; base 2 or 10 is what the format allows; 1024 and -1074, compared "
         'with the size of a base-2 value before its exact fraction is built, are the edges of the 64-bit '
         "float's range; the four matrices, six vectors and eight statistics are what the format defines; "
         "the scaling factor's default of 1 is the format's.",
 'shows': 'from function_library.readers.blast_pssm_inputs import read_blast_pssm\n'
          'from function_library.calculations.sequence_homology_evidence_blast_pssm_calculators import '
          'calculate_blast_pssm_components\n'
          'import function_library.calculations.sequence_homology_evidence_blast_vdb_function_calculators as '
          'weighing\n'
          "def decode(by_row, lam='267, 10, -3', extra=''):\n"
          "    text = ('PssmWithParameters ::= { pssm { isProtein TRUE, numRows 3, numColumns 2, rowLabels { "
          '"A", "C", "D" }, byRow \' + by_row\n'
          "            + ', finalData { scores { 1, 2, 3, 4, 5, 6 }, lambda { ' + lam + ' }, kappa { 41, 10, "
          "-3 }, h { 14, 10, -2 } }' + extra + ' } }')\n"
          '    return calculate_blast_pssm_components(read_blast_pssm(text.encode(), '
          "format='scoremat_asn_text', artifact_key='k', source_ref='r'))\n"
          "assert decode('FALSE')['matrices'][0]['matrix_values']['scores'] == [[1, 2, 3], [4, 5, 6]]\n"
          "assert decode('TRUE')['matrices'][0]['matrix_values']['scores'] == [[1, 3, 5], [2, 4, 6]]\n"
          "tiny = decode('FALSE', lam='1, 2, -1100')\n"
          "statistics = tiny['matrices'][0]['native_statistics']\n"
          "assert statistics['lambda'] is None and statistics['kappa'] == 0.041 and "
          "statistics['scalingFactor'] == 1\n"
          "assert any(i['code'] == 'real_underflow' and i['field'] == 'pssm.finalData.lambda' for i in "
          "tiny['issues'])\n"
          "kept_as_log = weighing._kernel(-1100.0, 'kernel_weight')\n"
          "assert kept_as_log['linear_status'] == 'underflow' and kept_as_log['value'] is None and "
          "kept_as_log['log2_value'] == -1100.0\n"
          "bad = decode('FALSE', extra=', intermediateData { informationContent { 1, 2, 3 } }')\n"
          "record = bad['matrices'][0]\n"
          "assert record['array_status']['pssm.finalData.scores'] == 'available'\n"
          "assert record['array_status']['pssm.intermediateData.informationContent'] == 'incompatible'\n"
          "assert record['position_diagnostics']['informationContent'] is None and record['status'] == "
          "'partial'\n"
          "assert 'master_missing' in [i['code'] for i in decode('FALSE')['issues']]\n"
          "assert set(bad['definitions']['native_statistics.lambda']) == {'source', 'formula', 'units', "
          "'population', 'missingness', 'identity', 'uncertainty'}\n"
          "assert 'No sum, probability' in bad['definitions']['no_combination']",
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_blast_pssm_calculators.py',
              '_array lays out and decodes one array and gives its status word; _real decodes a REAL exactly '
              'with one rounding and its four refusals; _number holds integer fields to a plain integer; '
              "_components applies the format's defaults, names the rows, decodes the statistics, calls "
              "_master and decides the record's status; calculate_blast_pssm_components decides the sheet's "
              'status; _definitions is the statement of what each number is'),
             ('calculations/evolutionary_history_evidence_blast_pssm_calculators.py',
              'the copy for evolutionary history evidence: byte for byte the same code, so everything here '
              'holds there'),
             ('calculations/gene_context_evidence_blast_pssm_calculators.py',
              'the copy for gene context evidence: byte for byte the same code, so everything here holds '
              'there'),
             ('readers/blast_pssm_master_inputs.py',
              'what the calculator imports: _validate_sheet (the refusal of a sheet of the wrong shape), '
              '_bad_field (a field the parser marked malformed blocks what lies under it and nothing beside '
              'it), _dimension and _protein (the dimensions and the molecule flag, absent taken as protein), '
              "_master (the master decoded with the matrix's column count, whose issues count in the "
              "record's status), _add (each issue placed at its field's span) and the 28-symbol table "
              '_STDAA'),
             ('readers/blast_pssm_inputs.py',
              'read_blast_pssm makes the sheet the calculator reads: the native fields as written, REAL '
              "triples and decimal tokens unconverted, and the parser's issues that decide which arrays are "
              'incompatible'),
             ('calculations/*_evidence_blast_vdb_function_calculators.py',
              "the variation: _kernel keeps a positive weight below a float's range as its exact base-2 log "
              "with the status 'underflow', apart from a true 'zero'; _logsum does the arithmetic on the "
              'logs')),
 'leads_to': (('readers/lessons/blast_pssm_master_inputs/extract_blast_pssm_master_metadata/later_steps_decode_further_from_one_saved_sheet_and_the_query_is_bound_with_how_far_it_can_be_trusted.py',
               'the path this decoder is the last step of: one saved sheet, the master step beside it, the '
               'shared checks, and how consumers bind the query'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_function_calculators/calculate_blast_vdb_function_components/the_functions_a_hit_list_carries_are_weighed_by_their_best_score_in_each_group_under_a_model_handed_in_beside_the_saved_sheet.py',
               'the variation in full: weights kept as base-2 logs, the five-field number, and what a '
               'stratum gives up when even a log cannot be held'),
              ('readers/lessons/hmmer_model_data/extract_hmmer_models/a_model_file_is_read_cell_by_cell_each_number_keeping_what_the_file_wrote_a_value_and_a_state_in_every_encoding.py',
               "another model file's numbers read the other way: every cell keeps the token the file wrote, "
               'its value and a state, rather than the decoder withholding a whole array'))}
