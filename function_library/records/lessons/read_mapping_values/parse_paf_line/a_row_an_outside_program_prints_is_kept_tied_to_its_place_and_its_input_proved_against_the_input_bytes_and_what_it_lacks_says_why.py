LESSON = {'topic': 'A row an outside program prints becomes a plain record that keeps where it came from, which input '
          "record it stands on (found only when exactly one fits), proof that the input's own residues are "
          'what the program printed there, and a reason for every value it lacks; one design, adjusted for a '
          'pairwise search, a profile search suite and a read mapper by what each program prints',
 'use_when': 'reading the rows an outside program printed (alignments, hits, domains, loci, placements) into '
             'records that later steps select from, when each row must be shown to stand on an input that '
             'was really given, must be found again by where it came from, must say why a number it lacks is '
             'missing, and one bad row must not lose the others',
 'files': ('task.py',),
 'says': "The point. A row of an outside program's output is turned into a plain record of values, and the "
         "record carries, beside the program's own numbers, four things: its place (where in the output it "
         'came from, so it can be found again); the input record it stands on, found by name, accession and '
         "place and only when exactly one record fits, never the first of several; proof that the input's "
         'own residues are what the program printed for that row; and, for every value the row cannot give, '
         'a reason, never a zero or a guess. A row that fails any of this is kept with its failure and the '
         'rows beside it go on. Three programs are read this way: a pairwise sequence search (BLAST, one row '
         "for each alignment segment and one for the union of a search's segments), a profile search and "
         'alignment suite (HMMER: protein searches, nucleotide searches, and an alignment program), and a '
         'read mapper (minimap2, one PAF line for each placement). The design is the same; what is adjusted '
         'is how the proof is made, because each program prints something different.\n'
         '\n'
         'What all three do.\n'
         "- The program's values are read, not judged again. The pairwise search keeps its bit score, raw "
         'score and e-value exactly as printed, with no summing over segments, and the e-value is kept but '
         'not used as a measure of how paired two sequences are; the other numbers of a segment are copied '
         "from counts already calculated, nothing is recalculated where the row is made. A placement's "
         'mapping quality is carried with a flag saying whether it is available (the program writes 255 for '
         "'not available'). A base quality is the character's value under a named encoding (phred33 takes 33 "
         "from it, phred64 and solexa64 take 64; 'unspecified' keeps the character and gives no number), "
         'never a recalibrated accuracy.\n'
         '- Every row and every input record keeps its place. A placement gets its line number and the byte '
         'offsets where it starts and ends in the original file. Each input record of the profile tools '
         'keeps its line number and byte span (for a record read from an alignment, those of its first '
         'line), its ordinal in its file, its role and the reference of its file. A pairwise row is placed '
         'by its search, hit ordinal and segment ordinal, and a malformed segment keeps its ordinal and its '
         "own failure (the code's comment). An input record that cannot be used stays in the list marked "
         "invalid and a diagnostic is written for it, so the ordinals of the usable ones are the file's own "
         'and asking for a record by ordinal gives the right one or none.\n'
         '- The raw text is left in the original file and the record carries a description of its input, not '
         "the input. The PAF reader drops the raw line and its list of issues ('raw lines remain in the "
         "original PAF artifact'; long alignment strings are not put into the short view of a placement). A "
         "pairwise row keeps its operands' descriptors with the sequence text removed. A profile-tool row "
         'carries the role, ordinal, file reference, name, accession, kind, alphabet, length, the sha256 '
         'digest of the upper-cased sequence and the locator, not the sequence; the later publication checks '
         "kind, length and digest against the sequence the parent holds. The profile tools' grader is given "
         'the sequence, but only of usable records: _meta gives None for a record that cannot be used, so '
         "the grader's description of its inputs never holds one.\n"
         '- One bad row never loses its neighbours: a placement that does not read, or names an operand that '
         'was not staged, goes to an error file with its place; a pairwise segment whose proof fails is '
         'written marked invalid with a binding failure; a profile-tool row whose binding fails or raises is '
         'written with its measurements and an empty subject; a diagnostic is written when the binding '
         'raises, and in the search families when a record was found but its residues do not match.\n'
         "- Errors are typed codes. The PAF reader keeps the strict reader's own codes, except that a "
         'duplicate tag and a tag of wrong syntax or value all become invalid_native_paf_row with the '
         'precise code kept in the detail as native_parser_code, so a caller sees one category for a row '
         'that does not parse and the exact reason stays beside it.\n'
         '\n'
         'Which input a row stands on: exactly one, or none. In the profile tools, _match looks only at '
         "usable records; a name matches a record's name or its accession, an accession when given must "
         "equal the record's, and an ordinal when given keeps only the record at that place; the answer is "
         'the record only if exactly one is left, otherwise None, and the row is still reported, unbound. So '
         'a name that two records of one file share is joined only when the row also gives the ordinal. The '
         "query ordinal is the query's place in the program's own query stream, never its place in the "
         "sorted hits (the code's comment); for the nucleotide programs one is subtracted from the "
         'occurrence the sheet carries to give that place. Which role holds the query depends on the program '
         'and how the query was built (_query_role). A binding the caller supplied is attached only when '
         "exactly one was supplied for that role and ordinal and the names it carries are the record's; one "
         "that names neither or names something else is reported and left off. The read mapper's equivalent "
         'is at reading: the query name with its length and the reference name with its length must be an '
         'operand staged for that role with that length, else the row is refused.\n'
         '\n'
         'The proof, and what was adjusted for each program.\n'
         '- Pairwise search, both sides, by residues (_traceback_intervals). The interval the program '
         'reports on each operand is made zero-based and half-open and must lie inside the interval the '
         "request selected (the whole operand when none was). The operand's own residues there are cut out, "
         "reverse-complemented if the alignment runs backward, translated with the request's genetic code "
         'for that side (code 1 when none is named) when the alignment is in amino acids over nucleotides, '
         'and compared with the residues the program printed for that side with gaps removed; for plain '
         "nucleotides U and T count as one. A difference on either side refuses the row's intervals with an "
         'error that names the side; the job keeps the row with no intervals, marked invalid, with a binding '
         'failure. Wanted when the program prints both aligned sequences and both are inputs that were '
         'supplied.\n'
         '- Profile tools, one side only (_operands). The subject is the side that holds a supplied '
         'sequence: the target for the programs that search a sequence database, the query for the two that '
         "scan a profile database. The printed text compared is the domain's aligned sequence line (protein "
         "programs) or the locus's aligned sequence (nucleotide programs, where U and T count as one and a "
         'minus-strand segment is complemented, IUPAC symbols included, and reversed); a row with no printed '
         "text is checked only for its interval and the sequence's length. In the first round of the "
         'iterative protein search, when no supplied binding gives the target a subject, the subject is the '
         "query on the model's axis and the row is bound only if its own quantities say an actual sequence "
         "correspondence exists, because a model's consensus never proves a segment of the original query "
         "(the code's comment). Wanted when one side of the row is something the program built or learned: "
         'only the side that is a supplied input can be proved, and never by text the program learned.\n'
         '- The alignment program: the comparison is made earlier, by the sheet builder. It takes each '
         'printed row with its gaps removed and looks for it in the supplied sequence (case aside, and U and '
         "T taken as one for nucleotides); the row's mapping is 'unique' when it fits at exactly one place, "
         'and its original interval is that place. _operands compares no text: the sequence is found by name '
         'and the supplied ordinal among the sequences already in the alignment (only where the join to that '
         'inherited alignment was verified) or among the newly aligned ones, and is attached only where the '
         "mapping says unique; the interval is the mapping's original interval, and every record of the "
         'profile input is a related operand. Wanted when the residue check already belongs to reading the '
         "program's output: the binding then only reads its result.\n"
         '- Read mapper: the row carries no bases, only a path (CIGAR, cs). The proof at reading is the '
         'staged name and length. When bases are wanted, compare_paf_sites walks the CIGAR once over the '
         "original sequences, and first refuses a query or reference whose length is not the row's (the "
         'operands changed) and a row with no CIGAR (no sites are invented). Each asked position comes back, '
         "in the order asked, as 'identical' or 'substituted' (compared case-insensitively; U and T are NOT "
         "taken as one here), 'gap', 'reference_skip' or 'outside_alignment'. On the minus strand the walk "
         'runs backward through the query, the query_residue is complemented (IUPAC, both cases) to face the '
         'reference, and query_original_residue and the query positions and quality indices stay those of '
         'the original read. An insertion is not a reference base: it is returned at a reference boundary '
         'with its query interval, sequence and quality characters, only when an asked position lies on '
         'either side. It never calls a variant; what the bases mean is left to the Episode that reads them. '
         'Wanted when the program prints a path and not strings.\n'
         '\n'
         'A reason for every absent value. A pairwise row is built for the whole list of measures of its '
         "family, and each measure with no value is entered under 'unavailable' with one closed reason, "
         'taken in this order: invalid_native_row (the row is marked invalid), missing_input (a query_ or '
         'reference_ measure whose operand was not read), incompatible_input (the search is partial), '
         'not_measured. The union row takes its observed counts only when the alignment report was readable, '
         "because an unreadable report has no observed zero counts, only no counts (the code's comment); its "
         'lengths always come from the input records. The profile tools come to the same four reasons later, '
         'when rows are selected, from the reason text the grader left. A site of the read mapper says '
         "'outside_alignment', and a quality under 'unspecified' gives no number. The four reasons are never "
         "folded together and no uncertainty is inferred in their place ('Missing inputs, incompatible "
         "inputs, invalid rows and unmeasured quantities retain separate closed reasons').\n"
         '\n'
         'Adjustments only one program has, and when a designer wants each.\n'
         "- A name made from the place (pairwise search, record_key): a hash of the bundle's identity, the "
         'search key, the family (pairwise_hsp or pairwise_union) and the hit and segment ordinals (None for '
         'the union), written as the kind word and the first 24 hex characters of a sha256. The publication '
         'recomputes the name of every saved row of the family it reads and refuses a mismatch or a name '
         "seen twice; the reader that re-checks one observation recomputes it from the observation's marker. "
         'A row cannot be moved to another hit without the check failing, and a selection may ask for rows '
         'by name or by offset and limit. Wanted when rows are asked for later by name by readers that '
         "recompute it rather than trust the file. (The profile tools' sheet builders key a row by where it "
         'stands in the output, not by a hash: the protein programs by file reference, role and position, '
         'the nucleotide programs by table line or by query and locus occurrence. A placement has only its '
         'locator.)\n'
         '- A table of what each number counts (pairwise search, metric_definitions): one sentence for every '
         'measure, written into the saved scores beside the rows, so the words travel with the numbers '
         "('document concrete inputs and denominators without a second scoring language'). It holds the "
         'distinctions a reader would otherwise guess: paired identity is identical pairs over paired '
         'columns and alignment identity identical pairs over all columns; paired coverage is over the full '
         'captured length and selected coverage over the width of the selected interval (a complete zero-hit '
         "output gives zero, incomplete geometry gives unavailable); aligned positions are in the operand's "
         'original units, a translated residue counting three nucleotides; the conflict and identical-group '
         'counts are diagnostics, not evidence or confidence; the four reasons for absence are kept apart. '
         'No code reads the table back. Wanted when measures share names but differ in denominator.\n'
         '- Inputs of several formats read into one shape (profile tools: _fasta, _profiles, _stockholm). '
         'Each record has name, accession, kind, locator and valid, so later steps treat them alike. A '
         "sequence is usable with a name, a sequence and only letters and '*'; a sequence line before any "
         'header makes the whole file unparsed. A profile is usable only when its closing line was seen and '
         'it has a name, a positive integer length and an alphabet of amino, dna or rna; its GA, TC and NC '
         'cutoffs are read as bit scores (a cutoff that is not a finite number is left out); its alphabet is '
         "kept as written and as the library's word (protein becomes amino); its per-position map is kept "
         'only when the file declares MAP yes; a length or checksum that does not read becomes None, not an '
         'error. An alignment given as the query is one record for the whole alignment, named by its single '
         'ID line; any other alignment gives one record per row with gaps removed, usable when the alignment '
         'reader found its geometry, symbols and identity sound. A sequence that is not ASCII cannot be '
         'digested and makes the whole file unparsed. A fourth format needs only a reader that gives the '
         'same fields.\n'
         '- Several queries for a grader built for one (profile tools, _join_multiple_queries). The grader '
         'is given at most one query description. When the query role holds more than one record, each query '
         'the sheet found is matched to its own record as above, the sheet is built again from only that '
         "query's rows with that record as the query input (protein programs filter hits, domains and "
         "iterations by the query's key; nucleotide programs keep the loci of that query and the table rows "
         'and printed loci those loci name), the rebuilt rows replace the rows of the same key, a query with '
         'no one usable record keeps its first rows, and the scores are calculated again over the whole '
         'sheet. The complete output stays in the sheet; only the input facts joined to each row change. Not '
         'needed for one query or for the alignment program.\n'
         '\n'
         'Fixed numbers: none takes a decision from an Episode. The 24 characters are the shared identity '
         "function's length; genetic code 1, the factor three, the quality offsets 33 and 64, the 255 for an "
         'unavailable mapping quality, the accepted symbols, cutoff names and alphabets are facts of the '
         'formats and of translation.',
 'shows': 'from function_library.records.read_mapping_values import parse_paf_line, compare_paf_sites\n'
          '\n'
          'row = '
          "parse_paf_line('q1\\t20\\t0\\t20\\t+\\tr1\\t100\\t10\\t28\\t18\\t20\\t60\\ttp:A:P\\tcg:Z:8M2I10M\\n')\n"
          "assert row['reference_interval'] == [10, 28] and 'native_line' not in row and 'issues' not in "
          'row\n'
          "query = 'ACGTACGTAAGGCCTTACGT'\n"
          "reference = 'N' * 10 + 'ACGTACGTCCTTACGTAC' + 'N' * 72\n"
          'found = compare_paf_sites(row, [10, 18, 30], query=query, reference=reference)\n'
          "assert [s['relationship'] for s in found['sites']] == ['identical', 'substituted', "
          "'outside_alignment']\n"
          "assert found['insertions'][0]['query_sequence'] == 'AA' and "
          "found['insertions'][0]['reference_boundary'] == 18\n"
          'try:\n'
          '    compare_paf_sites(row, [10], query=query[:-1], reference=reference)\n'
          'except Exception as error:\n'
          "    assert str(error) == 'native_alignment_operand_length_changed'\n"
          'else:\n'
          "    raise AssertionError('a changed operand was accepted')\n"
          'try:\n'
          "    parse_paf_line('not a row')\n"
          'except Exception as error:\n'
          "    assert str(error) == 'invalid_native_paf_row'\n"
          'else:\n'
          "    raise AssertionError('a malformed row was accepted')",
 'runs': 'python',
 'with': ('cigar_operations', 'cs_operations', 'compare_paf_sites'),
 'seen_in': (('records/read_mapping_values.py',
              "the read mapper's variant: parse_paf_line (the raw line and issues dropped), _paf_error (tag "
              'errors grouped under one code), cigar_operations and cs_operations, and compare_paf_sites '
              '(bases observed along the CIGAR over the original sequences, the minus strand complemented '
              'with _COMPLEMENT, no U for T)'),
             ('records/native_blast_pairwise_*_values.py',
              'the pairwise variant: record_key (the name from the place), metric_definitions (the table of '
              'what each number counts), _hsp_values and _union_values (values copied, observed counts only '
              'from a readable report), _traceback_intervals (both sides proved by residues, with reverse '
              'complement, translation and U for T), _row (the closed reasons and the operands without their '
              'sequence)'),
             ('records/native_hmmer_*_values.py',
              'the profile-tool variant: _fasta, _profiles and _stockholm (inputs of three formats in one '
              'shape), _digest and _alphabet, _match (exactly one or none), _query_role, _meta and _binding '
              '(the description that travels instead of the sequence), _join_multiple_queries (several '
              'queries for a one-query grader), _operands (the one-sided proof by family)'),
             ('readers/read_mapping.py',
              'project_output: each PAF line gets its line number and byte window, is read with '
              'parse_paf_line, checked against the staged operands by name and length, and written to the '
              'placements or, with its place, to the error file'),
             ('grading/minimap2_grading_inputs.py',
              'parse_minimap2_paf_row: the strict reader parse_paf_line wraps; mapping quality 255 read as '
              'unavailable'),
             ('jobs/native_blast_result_*.py',
              'run: names each segment row and the union row with record_key, calls _traceback_intervals and '
              'on a refusal records a binding failure and marks the row invalid; malformed segments keep '
              'their ordinal'),
             ('jobs/native_hmmer_result_*.py',
              '_input_records numbers the records in file order, adds role, file reference and digest, and '
              'writes a diagnostic for each unusable record; run calls _join_multiple_queries after the '
              'first grading and _operands for each selected row, leaving empty operands and a diagnostic '
              'when it raises'),
             ('readers/blast_pairwise_result_views.py',
              'NATIVE_BLAST_METRICS: the measures of each family that _row gives a value or a reason; '
              'projected_measurements carries the stored reasons to a view'),
             ('readers/hmmer_native_result_views.py',
              'family_for_program picks the branch of _operands; projected_measurements works out the same '
              "four reasons from the grader's reason text"),
             ('readers/hmmer_search_inputs.py',
              '_key: a profile-tool row keyed by file reference, role and position; '
              'build_hmmer_search_sheet, the one-query sheet builder rerun per query'),
             ('readers/nhmmer_inputs.py', 'build_nhmmer_sheet: the same for the nucleotide programs'),
             ('readers/hmmalign_inputs.py',
              'parse_hmmalign_stockholm: the alignment reading _stockholm builds its records from'),
             ('grading/hmmer_search_grader.py',
              'calculate_hmmer_search_scores: the scores calculated again after the queries are joined'),
             ('grading/nhmmer_grader.py', 'calculate_nhmmer_scores: the same for the nucleotide programs'),
             ('records/native_blast_result_publication.py',
              'recomputes record_key for every saved row of the family it reads and refuses a mismatch or a '
              'repeat'),
             ('readers/native_blast_hsp_views.py',
              "re-derives a row's values with _hsp_values and its name from an observation's marker, and "
              'refuses what differs'),
             ('records/native_hmmer_result_publication.py',
              '_validate_sequence_binding: compares kind, length and digest of the travelling description '
              'with the sequence held'),
             ('records/sequence_homology_evidence_domain.py', 'identity: the hash record_key is made with')),
 'leads_to': (('readers/lessons/read_mapping/project_output/what_the_program_finished_is_kept_and_what_failed_is_recorded_with_its_place.py',
               'where every PAF row of a run is read with this reader, checked against the staged operands, '
               'and kept or refused with its place'),
              ('grading/lessons/minimap2_grading_inputs/parse_minimap2_paf_row/reading_one_mapped_placement_row.py',
               'the strict reader underneath: which faults reject a row and which are kept as issues'),
              ('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'how the reasons written into a pairwise row reach what an Episode is shown, and how the '
               'profile tools work out the same four reasons when rows are selected'),
              ('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'the whole path from a captured run to published rows, of which this reading is one step'))}
