LESSON = {'topic': 'A derived sequence maps back to its sources through the path the operation that made it reported: '
          'kept as ordered, oriented stretches, checked on every use, and read back into states that keep '
          "'no path', 'a path that does not fit' and 'nothing to map' apart",
 'use_when': 'keeping where a derived sequence (an extract, a join of several segments, a reverse '
             'complement, a translation, a view) came from, so that a position or interval found on it later '
             '(a hit, a gene, an alignment column, a residue) can be placed on the sequences it was made '
             'from; deciding what a reader reports when that origin is missing, wrong or not applicable; '
             "saying which of the caller's own inputs a result stands on when its derivation also passes "
             'through outside sequence',
 'files': ('task.py', 'credit.py'),
 'with': ('path_length',
          'slice_path',
          'reverse_path',
          'extract_path',
          'validate_mapping',
          'translation_mapping',
          'mapping_footprint'),
 'says': 'A derived sequence keeps, beside its letters, a mapping {version, units_per_symbol, symbol_length, '
         'path}. The path is the ordered list of the stretches of its sources that its letters were read '
         'from, laid end to end, each exactly {subject_ref, start, end, unit, strand}; units_per_symbol is '
         '1, or 3 when each symbol is a residue read from a codon. Any interval of the derived sequence is '
         'then carried back by arithmetic alone (map_interval: multiply by units_per_symbol, cut the path) '
         'and comes back as the ordered stretches it lies on, so a split feature, a repeat, a reverse strand '
         'or several sources come back as they are, where a pair of offsets would lose them. Three things '
         'make it trustworthy: the path is taken from what the operation that made the sequence did and '
         'reported, never worked out from a length that happens to fit; the mapping is checked every time it '
         "is used; and the reader that asks keeps apart what one 'no mapping' state would mix: no path was "
         'given, the path given does not fit, and there is nothing to map.\n'
         '\n'
         "The arithmetic. A stretch is stored with start below end in its source's own half-open "
         "coordinates; strand '-' means it is read from its end down, so slice_path takes from a '-' stretch "
         'counted from the far end. slice_path cuts across stretch borders, so a join comes back as several '
         'stretches in path order. reverse_path gives the path of the reverse complement: the stretches in '
         'the opposite order, each strand flipped, the bounds untouched. extract_path cuts the given '
         "segments in the order given, joins them, and with strand '-' reverse-complements the whole: it "
         'does to the path what was done to the letters, so the path of the result stays true to its '
         'letters. path_length checks the form and every function calls it, directly or through '
         'validate_mapping, before cutting anything, so a malformed path is refused before any arithmetic '
         "('.' as the strand of extract_path is taken as '+'). validate_mapping requires the path to be "
         'exactly units_per_symbol x symbol_length long, so a mapping whose path was cut to another length '
         "cannot pass. That length is the mapping's own: whether the mapping fits the sequence in hand is "
         "the reader's check. Wherever a new path is built from a parent's (a feature's mapping in the "
         'store, a view, the joined stretch of a feature about to be translated), segments counted in the '
         "parent's symbols are multiplied by the parent's units_per_symbol before they are cut, so a piece "
         'of a protein keeps three source units per residue.\n'
         '\n'
         'Where the numbers come from. translation_mapping is the one place where a path is shortened, and '
         "every number it uses is the translator's own: start and end are the interval the translator "
         'reports (already without its frame offset and the trailing bases it did not use), '
         'omitted_terminal_stop says that a final stop the translator itself reported was left out of the '
         "protein (in CDS mode the translator drops it; the translation of a feature reports a final '*' and "
         'the step leaves it out), protein_length is the length of the protein kept. The stretch between '
         'start and end must be 3 x (protein_length, plus 1 if the stop was omitted) long or the mapping is '
         'refused (translation_mapping_length_mismatch): it is never decided that a stop was dropped because '
         "the lengths differ by three. Its stretches must be in 'nt' or 'symbol' "
         '(translation_requires_nucleotide_input_mapping): a protein is not translated from amino acids. On '
         "'-' the path is turned before it is cut to 3 x protein_length, so residue i lies 3i to 3i+3 below "
         'the highest position of the translated stretch. The pathway for a feature of several segments: '
         'take the mapping of the sequence the feature lies on, extract_path to the segments in the order of '
         "their positions with strand '+' (so the path matches the letters that were joined), translate the "
         'joined letters, call translation_mapping with what the translation reported, and store the result '
         'with the protein. The store takes a mapping on a product only together with the source record of '
         'the tool run that made it (a view, a translation or a gene prediction), and checks that its '
         "symbol_length is the length of the product's letters, that each stretch lies inside the paths of "
         "the product's parents, and that the product's footprint is the one the mapping gives. A product "
         'with no mapping has none: nothing fabricates a map for a part of it.\n'
         '\n'
         'Reading back is where the members differ. The functions of sequence_mapping raise a ValueError '
         'with a plain reason (invalid_sequence_mapping, mapping_length_mismatch, '
         'interval_outside_mapped_sequence) and decide nothing about what a refusal means; whoever asks '
         'decides, by who is told and what must still be recorded when the mapping is not usable.\n'
         '- map_operand_interval (alignment_site_mapping) is the reader adjusted to return a state instead '
         "of raising, for one side of an alignment: 'available' with the ordered stretches; 'not_applicable' "
         'when the interval is None, which is how a gap or a skipped position is recorded (intervals [], no '
         "reason); 'unavailable' when no mapping was supplied (intervals None, reason "
         "site_original_mapping_unavailable); 'incompatible' when the supplied mapping does not fit this "
         'operand (intervals None, reason site_original_mapping_conflict). Before mapping it checks the fit: '
         "a valid mapping, symbol_length equal to the operand's length when the operand has one, and units "
         "that agree (three units per symbol need an operand in 'aa' or 'symbol' and stretches in 'nt' or "
         "'symbol'; one per symbol needs stretches in the operand's unit or 'symbol', and an operand in "
         "'symbol' takes any). Any ValueError, TypeError or KeyError raised while checking or using the "
         "supplied path becomes 'incompatible'; what it still raises is the caller's own mistake (an operand "
         'that is not exactly its five fields, anything not plain finite JSON, an interval that is not two '
         'ints with 0 <= start < end inside the operand), for which no state is honest. Its readers write '
         'three fields per side on each row (<role>_original_intervals, <role>_mapping_status, '
         "<role>_mapping_reason) and add each reason once to the sheet's issues. A designer wants this "
         'adjustment where one result holds many rows and a row whose origin cannot be given must still be '
         'written, with why.\n'
         '- The translation and extraction graders keep the same distinction in their own words: the parent '
         "mapping is 'missing' when none was supplied and 'incompatible', with its reason, when it fails "
         'validate_mapping or does not fit the sequence in hand (its length and units), and the rest of the '
         'sheet still holds. An output symbol counts as mapped only where the whole chain was verified: the '
         'extraction grader takes source paths only for the runs where the output and the expected letters '
         'agree, the translation grader counts mapped residues only when geometry, product, mapping and the '
         "translator's stop setting (cds) all check out, and a missing mapping counts as unverified, not as "
         'absent.\n'
         '- A claim grader handed the mapping of the sequence it searched (gene finding, family search, '
         "similarity search) calls map_interval and catches nothing: there the mapping is the record's own, "
         'and a refusal is a failure reported as one. There no mapping means that the searched sequence is '
         'itself the one the statements are about.\n'
         "- The step that builds mappings for views and translations turns a refusal into its interface's "
         'contract error with the same code; the translation of one feature catches nothing, so a refusal '
         "there is the unit's failure as the runner records it.\n"
         'The strand on the original is read from what comes back: a reader flips its strand when the '
         "returned stretch runs '-' (a gene on the plus strand of a sequence extracted in reverse lies on "
         'the minus strand of the original, and its lower and upper edges swap), and applies reverse_path '
         'where the original must run in the direction of a reverse-complemented request. An empty interval '
         'is not treated alike: slice_path and map_interval take start equal to end and return an empty '
         'list, while map_operand_interval, extract_path and view_sequence refuse an empty interval or '
         'segment, and translation_mapping refuses an empty cut as a length mismatch.\n'
         '\n'
         "Outside sequence keeps its identity. A path may pass through sequence that is not the caller's (a "
         'database hit, a reference read alongside); its stretches stay in the path under their own '
         'subject_ref, so the full derivation can still be read. mapping_footprint(mapping, input_refs=) '
         "projects a validated mapping onto the caller's own inputs: the stretches whose subject_ref is one "
         'of input_refs, as {target_ref, start, end, unit}, in path order, others left out, the mapping '
         'untouched. Examining a sequence does not make it a target: the footprint says which of the '
         "caller's inputs, and which stretches of them, a result stands on, for ownership and credit, and "
         "draws that line by each stretch's reference alone. In the store the same projection is "
         'footprint_from_mapping (eligible inputs and read subjects kept, library records left out, '
         'stretches merged): a footprint is a merged union, while the path keeps order and orientation. '
         'Nothing in the library calls mapping_footprint itself.\n'
         '\n'
         "Fixed numbers: units_per_symbol 1 or 3 (3 is the codon), the one version string, the units 'nt', "
         "'aa' and 'symbol' (symbol: the unit was not stated), the strands and the half-open form are the "
         'vocabulary of the format. None takes a decision from an Episode that knows the situation.',
 'shows': 'from function_library.readers.sequence_mapping import extract_path, translation_mapping, '
          'map_interval, mapping_footprint\n'
          'from function_library.readers.alignment_site_mapping import map_operand_interval\n'
          '\n'
          "def stretch(ref, start, end, strand='+'):\n"
          "    return {'subject_ref': ref, 'start': start, 'end': end, 'unit': 'nt', 'strand': strand}\n"
          '\n'
          "# a feature of two segments on the input 'g': the path of the joined letters, in the order of "
          'their positions\n'
          "joined = extract_path([stretch('g', 0, 300)], [{'start': 100, 'end': 106}, {'start': 200, 'end': "
          '209}])\n'
          "assert [(r['start'], r['end']) for r in joined] == [(100, 106), (200, 209)]\n"
          '# the translator reports 4 residues kept and a final stop it dropped\n'
          "protein = translation_mapping(joined, start=0, end=15, strand='+', protein_length=4, "
          'omitted_terminal_stop=True)\n'
          "assert [(r['start'], r['end']) for r in map_interval(protein, 1, 3)] == [(103, 106), (200, 203)]\n"
          'try:\n'
          "    translation_mapping(joined, start=0, end=15, strand='+', protein_length=4)\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'translation_mapping_length_mismatch'\n"
          'else:\n'
          "    raise AssertionError('a dropped stop must be stated, not inferred from lengths')\n"
          '\n'
          "operand = {'subject_ref': 'p', 'length': 4, 'unit': 'aa', 'alignment_unit': 'aa', 'molecule': "
          "'protein'}\n"
          "assert map_operand_interval(operand, protein, [1, 3])['status'] == 'available'\n"
          "assert map_operand_interval(operand, protein, None)['status'] == 'not_applicable'\n"
          "assert map_operand_interval(operand, None, [1, 3])['status'] == 'unavailable'\n"
          "assert map_operand_interval({**operand, 'length': 5}, protein, [1, 3])['status'] == "
          "'incompatible'\n"
          '\n'
          "mixed = {'version': 'oriented_source_subject_path', 'units_per_symbol': 1, 'symbol_length': 15,\n"
          "         'path': [stretch('g', 0, 10), stretch('database_hit', 5, 10)]}\n"
          "assert mapping_footprint(mixed, input_refs=['g']) == [{'target_ref': 'g', 'start': 0, 'end': 10, "
          "'unit': 'nt'}]",
 'runs': 'python',
 'seen_in': (('readers/sequence_mapping.py',
              'the format and its arithmetic: path_length checks the form, slice_path and reverse_path cut '
              'and turn, extract_path mirrors cutting, joining and reverse-complementing, validate_mapping '
              "ties the path's length to units_per_symbol x symbol_length, translation_mapping shortens a "
              'path only by what the translator reported, map_interval validates on every call, '
              "mapping_footprint projects onto the caller's inputs; every refusal is a raised ValueError"),
             ('readers/alignment_site_mapping.py',
              'the variation: the same map_interval wrapped so that a refusal becomes a state; a None '
              "interval is 'not_applicable', a None mapping 'unavailable', a mapping that fails the length "
              "or unit check or the arithmetic 'incompatible'; only the caller's own malformed operand or "
              'interval is raised'),
             ('readers/alignment_site_inputs.py',
              '_attach writes the three fields for the query and the reference side and adds the reason to '
              "the sheet's issues; for a side known to have no geometry it writes 'unavailable' itself "
              'without calling'),
             ('readers/blast_hsp_site_inputs.py',
              "each column of a window is mapped; a column with no interval but a residue is 'unavailable', "
              "a gap column is 'not_applicable', and the operand's unit is replaced by the column's "
              'processing unit before the check'),
             ('tools/alignment_site_native.py',
              "original_mappings hands the reader the store's mapping of each operand, or None when the "
              "store has no exact mapping, which the reader reports as 'unavailable'"),
             ('tools/feature_translation.py',
              "the whole making of a protein's mapping: extract_path to the feature's segments with strand "
              "'+', translate, translation_mapping from the translator's reported interval and terminal "
              "stop, stored with the protein; the translation grader is given the joined stretch's mapping "
              "(not the protein's) to check the translation's interval and strand against it"),
             ('tools/sequence_homology_evidence_tools.py',
              "_derive builds the mapping of a view (extract_path, segments times the parent's "
              'units_per_symbol) or of a translation (translation_mapping), and turns a refusal into the '
              'contract error; mapping_footprint is imported and not called; _check_sequence_operand lets '
              'registered outside evidence, and what is derived from it, be examined though it has no '
              'footprint of the inputs: having none is no bar to investigating it'),
             ('gene_annotation_episode/state.py',
              "sequence_mapping gives an input its whole-length path and a feature its parent's path cut by "
              'extract_path; a product is given a mapping only with the tool source that made it and it is '
              'checked when saved; has_exact_mapping is False for a product with none; '
              "footprint_from_mapping is the store's projection"),
             ('grading/sequence_translation_grader.py',
              "the parent mapping as a 'missing' or 'incompatible' state of the sheet; map_interval and, on "
              "'-', reverse_path give each codon's original stretches"),
             ('grading/sequence_extraction_grader.py',
              "the parent mapping checked against the input's length and units; source paths only for the "
              'runs where output and expectation agree'),
             ('grading/prodigal_calls.py',
              'map_interval uncaught; strand and the partial-edge flags swap when the returned stretch runs '
              "'-'"),
             ('grading/infernal_calls.py',
              'the same carry-back for the hits of a family search on a derived sequence'),
             ('grading/blast_claims.py',
              "the searched interval of a hit carried back through the product record's mapping")),
 'leads_to': (('readers/lessons/sequence_views/view_sequence/a_view_is_cut_under_a_stated_model_and_published_with_the_path_of_its_letters.py',
               'The derivation step whose published mapping is built here with extract_path, and how a view '
               'marks the molecule model it was cut under as an assumption.'),
              ('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/one_alignment_read_into_rows_for_chosen_positions_or_a_window_of_columns_adjusted_to_how_the_program_hands_it_over.py',
               'The reader that writes a mapping state on every row of an alignment (available, unavailable, '
               "incompatible, not applicable) and adds each reason to the sheet's issues."),
              ('tools/lessons/feature_translation/translate_feature_call/protein_with_mapping_to_original.py',
               "The whole making of a protein's mapping in one step: the feature's segments joined in "
               'position order, translated, and the mapping kept with the protein, three letters of the '
               'original per residue.'))}
