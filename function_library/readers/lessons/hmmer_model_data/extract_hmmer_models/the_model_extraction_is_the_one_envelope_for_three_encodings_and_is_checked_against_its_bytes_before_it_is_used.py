LESSON = {'topic': "From a model file's bytes to the numbers calculated from it: one envelope for the text and binary "
          'encodings, a recalculation that revalidates every saved cell, and a check that a supplied '
          'extraction is what its bytes give',
 'use_when': 'an outside program writes the same kind of object in more than one encoding (text, binary, an '
             "older version's text), and calculations and records downstream must work from one shape of "
             'data whichever way it was written, without trusting a saved copy of the numbers that nothing '
             'ties to the bytes',
 'files': ('task.py',),
 'says': 'The path has three steps, and what holds it together is that nothing is trusted because it was '
         'saved.\n'
         '(1) One entry, extract_hmmer_models(content, occurrence=..., format=...), takes the bytes, the '
         "eight-field occurrence and one of three declared formats ('hmmer3_ascii', 'hmmer2_ascii', "
         "'hmmer_binary') and hands back one envelope: schema, occurrence, format, records, population, "
         'issues. The text of the third version of the program (HMMER3/a to f) is read in this file. The '
         'other encodings are read by decoders that live in tools (decode_hmmer3_binary, '
         'decode_hmmer2_binary, decode_hmmer2_ascii) and return records of the same shape; for the binary '
         "format the entry looks at the first four bytes, takes them as the older version's magic number in "
         'either byte order if they are, and sends everything else to the other binary decoder. Those '
         "records add a 'representation' block that says which encoding they are, in which byte order, with "
         "which layout, and their cells carry a 'source' (for binary, the raw bytes and their byte span; for "
         "the older version's text, the integer score and its reference); the decoders borrow this file's "
         'issue maker, alphabets and transition labels (the older text decoder its number reader as well), '
         'so that one list of codes serves all of them. The entry then adds to their population what the '
         "occurrence says: a size or digest mismatch makes it 'invalid', a capture that is not complete "
         "makes a 'decoded' population 'partial'.\n"
         '(2) The calculation (calculate_hmmer_model_components) takes only a saved extraction, with no '
         'reading of any file, and recalculates from the arrays: the mass and the residual of the emissions, '
         'their entropy and, only with an explicit background supplied, their relative entropy, and the mass '
         'of each of the three outgoing groups of transitions (from a match state, from an insert state, '
         'from a delete state), never one normalization of all seven. It does not trust the saved data: the '
         "record's key, artifact and ordinal must belong to the occurrence, its byte span must lie inside "
         "the artifact's size and its line span (none for binary) must be whole numbers in order "
         "('record_invalid' otherwise); every cell is validated again by the rules of its own encoding, so "
         'that a saved token, state, raw bytes or byte locator that was changed cannot take the meaning of '
         "another encoding; the encoding is read from the declared 'representation' and never inferred from "
         'the values. Nothing is normalized or rounded: a tolerance only decides whether a mass check '
         "passes, and the result says 'present', 'missing', 'incomplete', 'incompatible' or 'nonfinite' for "
         'each component. A means needs every declared match position and a closed record.\n'
         '(3) The preparation of a model-building run (populate_hmmer_alignment_preparation_sheet, for a run '
         "of the model-building program) is given the extraction the caller holds and the output model's "
         'bytes, and calls extract_hmmer_models on those bytes again; if the two are not equal the sheet '
         "carries 'model_extraction_mismatch' and the extraction is not kept. The reason is in the code's "
         'own comment: identity metadata alone cannot prove that supplied arrays match the bytes. Only an '
         'extraction that equals a fresh reading of the bytes is put on the sheet, and its issues are copied '
         "there as 'model_extraction_issue'.\n"
         '\n'
         'The circumstance. Use this where a saved extraction travels (it is stored, passed to another '
         'Episode or handed to a calculation later) and a number built from it will be relied on: a reader '
         'should be re-run on the bytes, or the saved cells revalidated against their source, at the point '
         'where the number is used. The design pays in repeated reading. The tolerance of the mass checks '
         '(default 1e-4) is a setting of the calculation, not of an Episode: it changes which checks pass '
         'and never changes a value. Nothing here takes a decision from an Episode.',
 'seen_in': (('readers/hmmer_model_data.py',
              'extract_hmmer_models: the one entry and the dispatch on the declared format'),
             ('tools/hmmer_model_binary.py',
              "decode_hmmer3_binary: the binary records of the third version, with their 'representation' "
              'block and raw source bytes per cell'),
             ('tools/hmmer_model_binary2.py',
              "decode_hmmer2_binary: the older version's binary records, told apart by their magic number in "
              'either byte order'),
             ('tools/hmmer_model_legacy.py',
              "decode_hmmer2_ascii: the older version's text, kept as source data and not converted to the "
              'newer model'),
             ('calculations/hmmer_model_calculations.py',
              'calculate_hmmer_model_components: _identity_valid, validate_hmmer_probability_cell and '
              '_representation_encoding revalidate what was saved'),
             ('readers/hmmer_alignment_preparation_data.py',
              'populate_hmmer_alignment_preparation_sheet: the model-building branch re-extracts from the '
              'output bytes and compares with the extraction supplied')),
 'leads_to': (('readers/lessons/hmmer_model_data/extract_hmmer_models/a_model_file_is_read_cell_by_cell_each_number_keeping_what_the_file_wrote_a_value_and_a_state_in_every_encoding.py',
               "How one model is read into the cells checked here, and how the record's identity and the "
               'population are made.'),
              ('calculations/lessons/hmmer_model_calculations/validate_hmmer_probability_cell/a_saved_cell_is_accepted_only_if_rebuilding_it_from_its_own_source_gives_exactly_the_saved_cell.py',
               'The second step in detail: how each saved cell is rebuilt from its own token, bytes or score '
               'by the rule of its encoding and accepted only if equal.'),
              ('calculations/lessons/hmmer_model_calculations/calculate_hmmer_model_components/a_model_s_numbers_are_worked_out_from_saved_cells_a_number_made_of_others_takes_the_worst_state_of_its_parts_and_a_reference_the_data_lacks_is_supplied_never_assumed.py',
               'What the calculation works out from the saved cells once they pass, and how a number made of '
               'others takes the worst state of its parts.'),
              ('readers/lessons/hmmer_alignment_preparation_data/populate_hmmer_alignment_preparation_sheet/one_run_of_a_program_is_read_into_one_sheet_where_every_fault_is_a_coded_issue_and_every_join_says_how_sure_it_is.py',
               "The third step: where the preparation sheet runs the extraction again on the model's bytes "
               'and leaves out a supplied one that differs.'))}
