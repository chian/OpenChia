LESSON = {'topic': 'Accepting a saved probability only if rebuilding it from its own retained source (token, bytes or '
          'integer score and reference) gives exactly the saved cell, and what is adjusted for each of the '
          'three encodings of a model',
 'use_when': 'using a number from a saved record that has travelled (stored, passed on, edited by hand or by '
             'another program) when the number must still mean what its source says: checking a stored value '
             'against the token, bytes or score it was made from, for formats whose cells are stored as text '
             'logarithms, as binary floats at a fixed place, or as rounded integer scores against a '
             'reference',
 'files': ('task.py',),
 'says': 'The point: validate_hmmer_probability_cell(cell, record=, field=, position_ordinal=, cell_index=) '
         'never trusts that a saved cell is right because it has the right shape. It rebuilds the cell from '
         'what the saved cell says it came from, by the same rule that read the file, and accepts it only if '
         'the rebuilt cell equals the saved one. It does no acquisition and returns {probability, state, '
         'issue_code, qualification, inputs}, never raising: the probability is None unless the state is '
         "'present'. Its docstring says why: a changed token, integer, reference, byte locator or "
         'probability must not be able to take the meaning of a different encoding when the numbers are '
         'recalculated.\n'
         '\n'
         "The encoding comes from the record's declared representation (a record that has none counts only "
         "as the text of the third version when its format tag is 'HMMER3/' and a letter a to f), and each "
         'encoding has its own rule, which is what is adjusted:\n'
         '- Text negative logarithms (the third version): the cell has exactly the fields token, '
         "negative_log_probability, probability and state. A '*' with state structural_zero must have "
         "probability 0; a finite one must have its logarithm equal to the token's number and its saved "
         'probability equal, exactly, to exp(minus the logarithm), and above 0; an underflow (a logarithm so '
         "large that exp gives 0) must have no probability and is reported as state 'nonfinite' with "
         "'distribution_underflow'. The number is exact because the rebuild is one call of exp on the saved "
         'logarithm.\n'
         '- Binary floats (the third version in binary, and the older version in binary): the cell also '
         'holds a source with the encoding, the four bytes in hex and their byte range. The range must lie '
         "inside the record's locator, be four bytes long, and start exactly where the layout puts this "
         'field, position and cell index (_binary_probability_start: after the 16 bytes of magic, flags, '
         'length and alphabet type, the match rows, then the insert rows with the initial one first, then '
         'the seven transitions per node, then the composition, which starts where the last native field, '
         'NC2, ends; the older binary format asks its own reader for the place). The cell is then rebuilt by '
         'decoding the saved bytes with binary_probability_cell in the recorded byte order and compared. So '
         'a cell moved to another place, or whose bytes or value were changed, is refused.\n'
         '- The older version in text (rounded integer scores in thousandths of a bit): the cell keeps its '
         'score and a reference that says what it is relative to, and the reference must be the one this '
         'field requires, which the validator works out itself: a match or insert cell is relative to the '
         "null emission of that cell index ('nule'), the null emissions are relative to a uniform alphabet "
         "of the alphabet's size, and the remaining cells to 1. The null emission cell it points to is "
         'itself validated first by this function (its inputs are added to the result), and the dependent '
         'cell is rebuilt by hmmer2_probability_cell with that reference cell and compared. A reference that '
         "is malformed or incompatible with the record's alphabet makes the dependent cell incompatible even "
         'if the cell agrees with itself, because self-consistency of the source cannot override the '
         "record's actual relationship; a missing reference gives 'probability_reference_missing'.\n"
         'After the rebuild, the saved probability must be finite when there is one, and a zero must carry '
         'the same sign as the rebuilt zero. The state of the rebuilt cell is mapped to a validation state: '
         "finite and structural zero are 'present'; underflow is 'nonfinite' with 'distribution_underflow'; "
         "a nominal value above 1 is 'incompatible' with 'nominal_probability_out_of_range'; a missing "
         "reference is 'missing'; anything that differs from its rebuild stays 'incompatible' with "
         "'distribution_invalid'.\n"
         '\n'
         'The qualification in the result names what kind of number it is, and is carried into the inputs of '
         "everything calculated from it: 'hmmer2_quantized_nominal' for the older text (a probability "
         "recovered from a rounded score is nominal), 'binary_layout_interpretation' for the binary "
         'encodings (the number is the float read at a computed place of the file), none for the third '
         "version's text.\n"
         '\n'
         'The circumstance. Use this design where one saved record may be re-read later by something that '
         'did not read the file and the encodings differ in how much of the source they keep: the validator '
         'is as strong as the source kept beside the cell, so a design that stores only the probability '
         'cannot be checked this way. For the binary and the older text encodings the reader and this check '
         "call the same decoders, so the two cannot disagree about the arithmetic; for the third version's "
         "text the check repeats in its own lines the reader's rule (distribution in "
         "readers/hmmer_model_data.py: '*' is 0, any other token gives exp of minus its number).\n"
         '\n'
         'Fixed numbers: none takes a decision from an Episode. The 16 bytes of the binary header, the width '
         "of four bytes and the conversion of the older text's integer score are the formats' own; the exact "
         'equalities leave no tolerance.',
 'shows': 'import math\n'
          'from function_library.calculations.hmmer_model_calculations import '
          'validate_hmmer_probability_cell\n'
          "record = {'format_tag': 'HMMER3/f', 'record_key': 'k'}\n"
          "cell = {'token': '1.38629', 'negative_log_probability': 1.38629, 'probability': "
          "math.exp(-1.38629), 'state': 'finite'}\n"
          "ok = validate_hmmer_probability_cell(cell, record=record, field='match', position_ordinal=0, "
          'cell_index=0)\n'
          "assert ok['state'] == 'present' and ok['probability'] == cell['probability'] and "
          "ok['qualification'] is None\n"
          "edited = validate_hmmer_probability_cell({**cell, 'probability': 0.3}, record=record, "
          "field='match', position_ordinal=0, cell_index=0)\n"
          "assert edited['state'] == 'incompatible' and edited['probability'] is None and "
          "edited['issue_code'] == 'distribution_invalid'\n"
          "zero = {'token': '*', 'negative_log_probability': None, 'probability': 0.0, 'state': "
          "'structural_zero'}\n"
          "assert validate_hmmer_probability_cell(zero, record=record, field='match', position_ordinal=0, "
          "cell_index=1)['probability'] == 0.0\n",
 'runs': 'python',
 'seen_in': (('calculations/hmmer_model_calculations.py',
              'validate_hmmer_probability_cell: one branch for each encoding; _binary_probability_start '
              'gives the byte place each cell must have; _binary_scalar_value does the same for the retained '
              'scalar fields (length, alphabet type, counts) of a binary record, decoding the saved bytes '
              'again and requiring the saved value and state to match'),
             ('readers/hmmer_model_source_cells.py',
              'binary_probability_cell and hmmer2_probability_cell are the decoders this validator calls '
              'again on the saved source'),
             ('tools/hmmer_model_binary.py',
              'the reader whose cells are validated here for the third version in binary'),
             ('tools/hmmer_model_binary2.py',
              'the reader of the older binary version; its binary2_header and binary2_probability_start say '
              'where its fields and cells must lie'),
             ('tools/hmmer_model_legacy.py',
              'the reader of the older text version whose cells, with their references, are validated here')),
 'leads_to': (('readers/lessons/hmmer_model_data/extract_hmmer_models/a_model_file_is_read_cell_by_cell_each_number_keeping_what_the_file_wrote_a_value_and_a_state_in_every_encoding.py',
               'the shared decoders this validator calls again for the binary encodings and the older text '
               'encoding, and the states they give'),
              ('calculations/lessons/hmmer_model_calculations/validate_hmmer_probability_vector/a_distribution_is_checked_to_sum_to_one_only_where_the_format_really_has_that_whole_distribution.py',
               'how the cells of one distribution are validated together, and which distributions the older '
               'format does not have'),
              ('calculations/lessons/hmmer_model_calculations/calculate_hmmer_model_components/a_model_s_numbers_are_worked_out_from_saved_cells_a_number_made_of_others_takes_the_worst_state_of_its_parts_and_a_reference_the_data_lacks_is_supplied_never_assumed.py',
               'the calculation that runs this check on every cell before adding it into a mass or an '
               'entropy, and the worst-state rule by which a number made from those cells comes back empty'))}
