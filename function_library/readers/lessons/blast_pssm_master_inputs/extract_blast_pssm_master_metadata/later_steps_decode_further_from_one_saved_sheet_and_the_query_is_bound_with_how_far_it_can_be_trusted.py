LESSON = {'topic': "One saved sheet of an outside program's file, decoded further by later steps that each decode "
          'only what they need: the master step decodes the query a saved profile was built on and says how '
          'far it can be trusted, the calculator decodes the numbers, a bad field blocks only what lies '
          'under it, and each consumer chooses how strict it is',
 'use_when': "an outside program's file (a saved profile model, a scoring matrix) is read for several "
             'purposes, such as the sequence it was built from and the numbers it holds, and you must decide '
             'which step decides what: where defaults are applied, where numbers are converted, how much a '
             'damaged field costs, and how a sequence taken from it is bound to a search with a statement of '
             'how far it can be trusted',
 'files': ('task.py',),
 'says': 'The path is three steps over one saved sheet, and the point is where each decision sits. (1) '
         'read_blast_pssm reads the bytes once into a sheet that keeps the text, the ordered tree with '
         'spans, the projected fields and the issues, and decides no meaning. (2) '
         'extract_blast_pssm_master_metadata(sheet) decodes one meaning, the master: the sequence the matrix '
         'was built from, its column map, and a status. (3) calculate_blast_pssm_components decodes the '
         'numbers. Neither later step opens the file; each works from the sheet alone, can be run again on '
         'it, and adds its own issues in the same form. Consumers then take what was decoded and apply their '
         "own acceptance; they do not decode again. The module's docstring says why the master step is its "
         'own function: the master decoder and the structural checks are shared with the numerical '
         'calculator (the calculator imports _master, _bad_field, _dimension, _protein, _validate_sheet, '
         "_add and the table _STDAA from it), so a matrix's numbers and its master are judged by one set of "
         'checks.\n'
         '\n'
         'Each later step first refuses a sheet that is not one the reader makes (_validate_sheet): exactly '
         'the expected keys, only finite JSON, record ordinals unique and not negative, each key equal to '
         '[artifact_key, ordinal], every issue code of a record inside ISSUE_CODES; anything else raises '
         'ValueError before a record is read: the docstring calls this a malformed saved-sheet structure, '
         "which is not a finding about the matrix. Everything merely wrong in the matrix's own content never "
         'raises: it is an issue on the record and a status, and the next record is read. Everything '
         'returned is a copy, so changing the result never changes the sheet.\n'
         '\n'
         "A bad field blocks what lies under it and nothing beside it (_bad_field). Three of the reader's "
         "codes block, for the field they name and its descendants ('pssm.query' blocks "
         "'pssm.query.seq.inst.length'): asn_duplicate_field, asn_field_type_invalid, asn_field_truncated. "
         "The code's comment says it: a malformed ancestor blocks its descendants while independent siblings "
         'survive, and a truncated outer record alone does not erase complete arrays. So a matrix cut off in '
         'its scores still gives its query, and a record with a repeated query gives none. A blocked field '
         'is not read as absent: a blocked query gives master_shape_invalid; a blocked numColumns is '
         'unknown, so the length check fails; a blocked isProtein makes the master '
         'master_molecule_incompatible, while an isProtein truly absent is taken as protein (_protein), so '
         "the grammar's default for that one field is applied in the shared master code, the calculator's "
         'other defaults in the calculator. A group with repeatable names becomes a dictionary only when '
         'every entry has one field and no name repeats (_plain_fields); otherwise the shape is invalid and '
         'no repeat is picked. Each issue a later step adds is placed by walking the saved tree for its path '
         "(_node_at: a choice by its name, a group's entry by index or by a unique name); a path that is not "
         'in the tree gets the span None, never a guess.\n'
         '\n'
         'What the master step decodes is exact and narrow: a raw protein sequence in ncbistdaa (a hex token '
         "whose every byte indexes the format's own 28-symbol table, _STDAA, a fact of the format), iupacaa "
         "(A to Z) or ncbieaa (A to Z, '-' and '*'). The two status words keep their meaning: 'unavailable' "
         'for what is not there or not read by this code (no query, a set of sequences, another encoding or '
         "representation, a missing reported length); 'incompatible' for what is there and does not hold "
         'together (a mol other than aa or an isProtein that is FALSE, a bad code, a shape that is not one '
         'plain sequence, a length that disagrees). The sequence and the map are held to different '
         "standards, as the function's docstring says: once the codes decode the sequence is kept even when "
         'the reported length differs from the decoded length or from numColumns, and then the status is '
         "'incompatible' with master_length_incompatible and the map is None; the map exists only when the "
         "status is 'complete'. It gives every column its native number and symbol, and master_position "
         "equal to that number, or None where the symbol is '-'; positions after a gap are not renumbered. "
         'So a consumer that needs only the residues takes them and reads the status, and no consumer ever '
         'gets a map that was not checked.\n'
         '\n'
         'How far the query can be trusted is decided by each consumer, not decoded again. The binder of a '
         'search against a database of profile models (readers/*_evidence_native_blast_database_metadata.py) '
         'parses query_pssm and checkpoint_asn files and extracts masters only from query_pssm; every record '
         'with a sequence becomes a query candidate, compatible only when the master is complete (and its '
         "symbols are in the binder's protein alphabet); a candidate that is not compatible is still listed, "
         'with its sequence, and no operand is made from it. The binder of a plain search '
         '(readers/*_evidence_native_blast_standard_database_metadata.py) takes the master as the query '
         "itself and asks more: complete, and every map entry the column's own number with the sequence's "
         'own symbol, that is no gap column; a record with no sequence is noted as pssm_master_unavailable, '
         'and the whole extraction is kept as a relation of the sheet, checked again when the saved record '
         'is read back. The binding points back into the sheet at /pssms/<index>/native_pssm/query.\n'
         '\n'
         'Use this split when one outside file serves several purposes: the reading step keeps what was '
         'written, and each purpose decodes only what it needs, from the saved sheet, with its own issues '
         'placed in the original text. When all that is wanted is a plain sequence with no model behind it, '
         'none of this is needed and a sequence file is read directly, as the binders do for a query of the '
         'sequence kind. There are no fixed numbers an Episode decides on this path: the table of 28 '
         "symbols, the token form and the three blocking codes are the format's and the parser's own.",
 'shows': 'from function_library.readers.blast_pssm_inputs import read_blast_pssm\n'
          'from function_library.readers.blast_pssm_master_inputs import extract_blast_pssm_master_metadata\n'
          'def master(text):\n'
          "    sheet = read_blast_pssm(text, format='scoremat_asn_text', artifact_key='m1', "
          "source_ref='model.asn')\n"
          '    result = extract_blast_pssm_master_metadata(sheet)\n'
          "    return sheet['status'], result['records'][0]['master'], [(i['code'], i['field'], "
          "i['character_span']) for i in result['issues']]\n"
          "text = (b'Pssm ::= { numRows 28, numColumns 3, query seq { inst { repr raw, mol aa, length 3, '\n"
          '        b\'seq-data iupacaa "MKV" } }, finalData { scores { 1, 2 }, lambda { 267, 10, -3 }, kappa '
          "{ 41, 10, -3 }, h { 14, 10, -2 } } }')\n"
          'print(master(text))\n'
          'print(master(text[:-40])[:2])\n'
          "print(master(text.replace(b'numColumns 3', b'numColumns 4')))\n"
          "print(master(text.replace(b'query seq', b'query seq { inst { length 3 } }, query "
          "seq'))[1]['status'])\n",
 'runs': 'python',
 'seen_in': (('readers/blast_pssm_master_inputs.py',
              'extract_blast_pssm_master_metadata and _master: the master decoded with a status, the '
              'sequence kept when lengths conflict, the map only when complete; _validate_sheet, _bad_field, '
              '_plain_fields, _node_at and _add: the shared checks and the placing of issues'),
             ('readers/blast_pssm_inputs.py',
              "read_blast_pssm makes the sheet: native_pssm, the tree with spans, and the parser's issues "
              'that _bad_field reads to decide what may be trusted'),
             ('calculations/*_evidence_blast_pssm_calculators.py',
              "calculate_blast_pssm_components: the numbers decoded from the same sheet, the grammar's "
              "defaults applied and said, the master decoded by the imported _master with the matrix's own "
              'column count, and defined as the supplied master decoded, not a consensus made from the model '
              "and not the sequence of a search's subject; the three files are the same code"),
             ('readers/*_evidence_native_blast_database_metadata.py',
              "the binder of searches against profile models: a master's 'complete' is the compatible flag "
              'of a query candidate, an incompatible one is listed and not bound; the binding points to '
              '/pssms/<index>/native_pssm/query'),
             ('readers/*_evidence_native_blast_standard_database_metadata.py',
              'the binder of a plain search: complete status and an identity map both required; '
              'pssm_master_unavailable for a record with no sequence; the extraction kept as a relation and '
              'checked again on read back')),
 'leads_to': (('readers/lessons/blast_pssm_inputs/read_blast_pssm/a_nested_text_is_kept_as_a_located_tree_and_only_the_fields_its_grammar_defines_are_read_with_every_fault_placed.py',
               'The first step, which reads the bytes once into the sheet every later step works from, and '
               'the issue form all the steps share.'),
              ('readers/lessons/blast_pssm_inputs/read_blast_msa_master/an_alignment_master_is_mapped_column_by_column_after_its_block_geometry_is_checked_line_by_line.py',
               'The same query bound from a multiple alignment instead of a saved model, where the position '
               "counts only the master's letters and trust is read from the whole sheet."),
              ('calculations/lessons/sequence_homology_evidence_blast_pssm_calculators/calculate_blast_pssm_components/a_model_files_numbers_are_decoded_exactly_as_the_file_declares_and_what_cannot_be_held_is_withheld_with_its_reason.py',
               'The third step: the numbers decoded array by array from the same sheet, with the same test '
               'of which fields a fault blocks.'))}
