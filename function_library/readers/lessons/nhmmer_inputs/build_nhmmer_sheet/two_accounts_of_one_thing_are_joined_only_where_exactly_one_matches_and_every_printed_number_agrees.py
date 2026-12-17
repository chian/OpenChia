LESSON = {'topic': 'Joining two accounts of the same thing (two files of one run, a printed alignment and its summary '
          'line, the output and what the caller declares) only where exactly one candidate matches and every '
          'identifier and printed number agrees, and keeping an ambiguity, a disagreement or a contradicted '
          'claim of completeness as an issue instead of resolving it',
 'use_when': "a sheet is built from an outside program's output plus facts that live elsewhere (the "
             "operands' sequences and lengths, which file says what, whether the fetch was whole), names may "
             "repeat or two records may look alike, and a wrong join would put one item's length, sequence "
             'or taxon on another',
 'files': ('task.py',),
 'with': ('parse_nhmmer_artifacts', 'iter_nhmmer_stdout_records'),
 'says': 'Point. Wherever two accounts of one thing meet, they are joined (or one is trusted) only where '
         'exactly one candidate matches and every identifier and printed number they share agrees. Otherwise '
         "nothing is chosen: both stay, the row gets an issue (with the candidates' keys where there were "
         'several), and whatever depended on the join stays empty. A missed join leaves a value empty, which '
         'a later step can see; a wrong join puts a fact on the wrong row, which nothing later can see. The '
         "sheet keeps the caller's inputs whole beside the native result, so nothing declared is lost and "
         'nothing is mixed into what the files said.\n'
         '\n'
         '1. Two files of one run (a table and a printed report of the same hits). Nucleotide searches: a '
         'table row and a report locus are one locus only if neither is invalid, the query names are equal, '
         "the report's target is the row's name or accession, their accessions do not contradict, and the "
         'six coordinates, the length column, the strand, E-value, score and bias are all present and equal; '
         'and only when exactly one report locus matches the row and no other row claims that locus. The '
         'merged row lists both source records and takes from the report what the table lacks (alignment, '
         'inclusion flag, accuracy, boundary flags). Several matches give nhmmer_ambiguous_stdout_join with '
         'the candidates; none, while the report holds loci, gives nhmmer_stdout_join_unavailable. A row not '
         "joined to a report locus takes the report's query of its name (and accession, where both have one) "
         'only when exactly one matches; several give nhmmer_ambiguous_query_occurrence and no query. '
         'Protein searches (_merge_tables) adjust the test: query and target labels are matched by name or '
         'accession (an option of the program changes which label is printed), a hit is matched on E-value '
         'and score, a domain on its ordinal and its model and sequence ends; in an iterative search only '
         'the printed rows of the last round are candidates, since a table shows the last round only; the '
         'merge needs exactly one candidate and exactly one table row that is its twin, and the merged row '
         'fills only the numbers it lacks. In both, a printed row that joined nothing stays as a row of its '
         "own; the code's comment says consumers must not count such rows as independent observations merely "
         'because their files differ. The alignment program writes one file and has no such join.\n'
         '\n'
         "2. A printed alignment against the program's own numbers. It is rebuilt from its wrapped chunks "
         "and used only after it agrees with what the program printed beside it: each line's symbols are of "
         "its kind (model: letters and '.'; sequence: letters and '-', and '*' in the protein display), the "
         "labels name the row's own operands, no column is a gap on both lines, each chunk's printed start "
         'and end continue from the chunk before (counting letters only; a chunk of only gaps carries no '
         'endpoints, except a nucleotide model chunk of only inserts, which the program prints as k and k-1, '
         "as the code's comment says; on the minus strand the sequence walks down), and the whole ends where "
         'the summary line says. The nucleotide reader checks this as it reads a locus (the locus becomes '
         "'partial', alignment.valid false, the posterior line judged apart); the protein sheet checks it "
         "before counting (_alignment_quantities gives {'valid': False, 'reason': ...} and no count from a "
         "display that failed). The alignment reader checks that each row's pieces are as wide as their "
         'blocks and hold only alignment symbols.\n'
         '\n'
         '3. What the caller declares, joined to rows by every identifier it gives. A record is joined only '
         'if each identifier it states (name and accession; in the protein and alignment sheets also an '
         "occurrence where given) equals the row's; a record that states neither name nor accession joins "
         'nothing; more than one match is an issue and no join. A declared record that matches no row is '
         'passed over without an issue. Where a name repeats in the output, the alignment sheet uses an '
         'entry only if it gives the occurrence (and, whenever the output holds several alignments, the '
         "alignment's index), and the nucleotide sheet uses the query record only if its occurrence is the "
         "row's (nhmmer_query_metadata_occurrence_required). The protein sheet joins a description without "
         'an occurrence to every occurrence of its name. The sheets take one query record, so the record '
         "step rebuilds the protein or nucleotide sheet once for each query of a result, with that query's "
         'own record and occurrence (records/native_hmmer_*_values.py, _join_multiple_queries). A zero-hit '
         "service result with no query label keeps the caller's query beside it as supplied_query and is "
         "given no name that was not in the output (the code's comment). A container of declarations of the "
         'wrong kind raises ValueError, but one bad entry costs only itself: the alignment sheet gives '
         'hmmalign_sequence_metadata_invalid with its index, the protein sheet '
         'hmmer_target_metadata_not_object, and the nucleotide sheet passes it over. A declared length that '
         'is not a positive whole number, or a sequence whose length differs from the stated one, gives an '
         'issue: the protein sheet then drops the join; the nucleotide sheet keeps the join but takes no '
         'length from that record (nor from one of the wrong kind, or with a sequence that is not letters); '
         "the alignment sheet keeps the join with its mapping 'unavailable' (and accepts a length of 0).\n"
         '\n'
         '4. Lengths and intervals. The nucleotide sheet collects a length from every source there is (the '
         "table's length column on the axis the program gives it, the report's query length, a declared "
         "record), keeps all in length_sources with the field each came from, and sets the row's length only "
         'where they give one value; otherwise it is empty with nhmmer_conflicting_lengths. For nhmmer a '
         "model record that is not of kind 'profile' gives no model length, since the length of a sequence "
         "or alignment the program built a profile from is not the profile's length. The protein sheet, on a "
         "conflict (hmmer_operand_length_conflict), drops the caller's join of that axis and keeps the "
         "program's printed length (the report's before the domain table's). The alignment sheet takes the "
         "profile's declared length (or, when none is declared, the count of model columns in the "
         "alignment's own column mask) and leaves it empty, with an issue, when the two disagree. Printed "
         'one-based inclusive coordinates become zero-based half-open intervals with the convention named on '
         'the row; an interval that runs past its length, or an envelope that does not contain its '
         'alignment, is made empty with an issue and never repaired (protein sheet and nucleotide reader and '
         'sheet alike).\n'
         '\n'
         '5. A supplied sequence is trusted only after it matches what was printed. Nucleotide: the declared '
         "sequence is cut at the row's sequence interval, U read as T, reverse-complemented on the minus "
         'strand, and compared with the displayed sequence without gaps; equal gives '
         'sequence_metadata_alignment_validated True; unequal gives an issue and drops the target from '
         'union_identity, so hits are never merged on a sequence that is not the one searched. Where nothing '
         'can be compared (no declared sequence, no valid alignment or no interval) the flag stays empty and '
         'the target joins the identity by its name and accession alone. union_identity (query, target, '
         'strand) is set only when both actual operands are identified, never from equal display names (the '
         "code's comment): the query is the report's query record, or the declared query when the report "
         'holds no query of that name; the target is the one declared target that matches. The grader merges '
         'hits only within one identity. Protein: actual_sequence_correspondence is true only for a search '
         "of a sequence against sequences (phmmer, or jackhmmer's first round), with both operands supplied "
         "as protein sequences and each one, cut at its interval, equal to its line without gaps; the code's "
         'comment: a learned or profile consensus remains a consensus even if equal. The counts of the '
         'display are given either way; without the operands the match of real sequences is simply not '
         "claimed. Alignment: the row's residues must equal the supplied sequence (trim false) or be found "
         'inside it (trim true or unset), case ignored and DNA or RNA codes normalized; the mapping is '
         "'unique' (one place, with original positions), 'ambiguous' (every candidate interval listed, none "
         "chosen), 'incompatible', 'length_only' or 'unavailable', and the record step uses the supplied "
         "operand only when it is 'unique'.\n"
         '\n'
         '6. A claim of completeness is checked against what the files show, kept beside it, and a '
         'contradiction is an issue; neither side is preferred and the native status stays what the files '
         'show. Alignment: output_complete true while the status is missing, truncated or invalid gives '
         'hmmalign_acquisition_native_completeness_conflict. Protein: output_complete true while the reading '
         'found an end marker missing gives hmmer_completion_metadata_contradiction; hit_population_complete '
         "true while a service's stats.nreported differs from the rows marked reported gives "
         'hmmer_hit_population_incomplete (a result read from text keeps its statistics as rows, so the '
         'count is not checked there). Nucleotide: both directions are checked (true while a file is not '
         "complete, false while a file is complete give nhmmer_completeness_contradiction), the sheet's "
         "completeness status is 'missing', 'partial' or 'complete' from the files, and "
         'hit_population_complete is passed through as declared, never worked out from the files. The '
         'nucleotide sheet says in the same way what the files cannot tell it: for nhmmer, without a '
         'declared query_construction_mode it gives nhmmer_query_construction_mode_unavailable, and the '
         "operation's alphabet is set only when every declared record that names one names the same.\n"
         '\n'
         'No fixed number takes a decision from an Episode here: the one and the zero of the coordinates are '
         "conventions, and the closed words (mapping statuses, completeness statuses) are the sheet's "
         'vocabulary.',
 'shows': 'from copy import deepcopy\n'
          'from function_library.readers.nhmmer_inputs import parse_nhmmer_artifacts, build_nhmmer_sheet\n'
          '\n'
          'HDR = ("# target name accession query name accession hmmfrom hmm to alifrom ali to envfrom env to '
          'sq len "\n'
          '       "strand E-value score bias description\\n")\n'
          'ROW = "contig1 - site1 - 1 8 101 108 99 110 500 + 1e-05 30.5 0.1 -\\n"\n'
          'REPORT = "\\n".join([\n'
          '    "# nhmmer :: search a DNA model, alignment, or sequence against a DNA database",\n'
          '    "Query:       site1  [M=8]",\n'
          '    ">> contig1  ",\n'
          '    " !   30.5   0.1     1e-05       1       8 [.       101     108 ..        99     110 ..       '
          '500    0.98",\n'
          '    "",\n'
          '    "  Alignment:",\n'
          '    "  score: 30.5 bits",\n'
          '    "          site1   1 acgtacgt 8   ",\n'
          '    "                    ||||||||",\n'
          '    "        contig1 101 acgtacgt 108 ",\n'
          '    "                    99999999 PP",\n'
          '    "",\n'
          '    "//",\n'
          '    "[ok]",\n'
          ']) + "\\n"\n'
          'native = parse_nhmmer_artifacts(program="nhmmer", artifacts={"tblout": HDR + ROW + "# [ok]\\n", '
          '"stdout": REPORT},\n'
          '                                artifact_refs={"tblout": "t", "stdout": "s"}, '
          'engine_version=None)\n'
          'def locus(sequence, length=None):\n'
          '    target = {"name": "contig1", "kind": "nucleotide_sequence", "sequence": sequence}\n'
          '    if length:\n'
          '        target = {"name": "contig1", "kind": "nucleotide_sequence", "length": length}\n'
          '    return build_nhmmer_sheet(native, inputs={"query": {"name": "site1", "kind": "profile", '
          '"length": 8},\n'
          '        "targets": [target], "native_parameters": {"query_construction_mode": '
          '"hmm"}})["loci"][0]\n'
          '\n'
          'same = locus("A" * 100 + "ACGTACGT" + "A" * 392)\n'
          'assert len(same["source_records"]) == 2 and same["alignment"]["valid"] and '
          'same["native"]["included"] is True\n'
          'assert same["sequence_metadata_alignment_validated"] is True and same["union_identity"]["target"] '
          '== "inputs/targets/0"\n'
          'other = locus("A" * 100 + "ACGTACGA" + "A" * 392)\n'
          'assert other["sequence_metadata_alignment_validated"] is False and other["union_identity"] is '
          'None\n'
          'longer = locus(None, length=600)\n'
          'assert longer["sequence_length"] is None and len(longer["length_sources"]["sequence_length"]) == '
          '2\n'
          'assert "nhmmer_conflicting_lengths" in [i["code"] for i in longer["issues"]]\n'
          '\n'
          'twice = deepcopy(native)\n'
          'extra = deepcopy(twice["stdout_loci"][0])\n'
          'extra["record_key"] = "stdout:query:1:locus:2"\n'
          'twice["stdout_loci"].append(extra)\n'
          'rows = build_nhmmer_sheet(twice, inputs={})["loci"]\n'
          'assert len(rows) == 3 and all(row["joins"]["stdout"] is None for row in rows)\n'
          'assert "nhmmer_ambiguous_stdout_join" in [i["code"] for i in rows[0]["issues"]]\n'
          'says_cut = build_nhmmer_sheet(native, inputs={"acquisition": {"output_complete": False}})\n'
          'assert "nhmmer_completeness_contradiction" in [i["code"] for i in says_cut["issues"]]\n',
 'runs': 'python',
 'seen_in': (('readers/nhmmer_inputs.py',
              'build_nhmmer_sheet: _same_locus (every printed number), _metadata_match (every identifier '
              'given), the length sources, the sequence check and union_identity, the completeness block; '
              '_finish_stdout_locus checks each printed alignment against its summary line as the report is '
              'read'),
             ('readers/hmmer_search_inputs.py',
              '_merge_tables and _same_row join the table and the report; build_hmmer_search_sheet joins the '
              'declarations (_identity_match, _metadata), keeps the printed length on a conflict, makes the '
              'intervals, checks the display in _alignment_quantities and sets '
              'actual_sequence_correspondence, and sets the claims of completeness beside the result'),
             ('readers/hmmalign_inputs.py',
              'build_hmmalign_sheet: _sequence_metadata (occurrence and alignment index required where a '
              'name repeats), _sequence_mapping (unique, ambiguous, incompatible), the model length against '
              'the column mask, and the completeness conflict'),
             ('records/native_hmmer_*_values.py',
              '_join_multiple_queries rebuilds the sheet once for each query with its own record; _operands '
              "takes a supplied operand of the alignment only from a 'unique' mapping, and a carried-over "
              'row only when its join is also verified; for the searches it compares the input bytes with '
              'the displayed segment again'),
             ('grading/nhmmer_grader.py',
              'calculate_nhmmer_scores merges hits only within one union_identity'),
             ('grading/hmmer_search_grader.py',
              'reads actual_sequence_correspondence before giving an identity of real sequences'),
             ('grading/hmmalign_grader.py', 'reads the mapping and origin of each row and never the text')),
 'leads_to': (('readers/lessons/hmmalign_inputs/parse_hmmalign_stockholm/a_program_s_printed_output_is_read_in_layers_with_every_place_kept_and_a_status_that_says_whether_it_is_whole.py',
               'The reading this sheet starts from: each output read in layers into rows that keep their '
               "exact text and place, and each file's own status read from the program's end markers."),
              ('readers/lessons/hmmalign_inputs/stockholm_digital_checksum/rows_carried_over_from_an_earlier_alignment_count_as_carried_over_only_after_the_program_s_own_checksum_and_their_symbols_agree.py',
               'How rows the alignment program carried over from an earlier alignment are counted as carried '
               "over only after the program's own checksum, recomputed over the symbols, and the rows' own "
               'symbols agree.'),
              ('grading/lessons/nhmmer_grader/calculate_nhmmer_scores/unions_only_over_exactly_identified_loci_per_strand.py',
               'How the scores use union_identity: loci are merged into covered lengths only within one '
               'exactly identified query, target, strand and round.'),
              ('grading/lessons/hmmer_search_grader/calculate_hmmer_search_scores/actual_sequence_identity_only_on_proven_operands_and_no_double_counting.py',
               'How the scores use actual_sequence_correspondence: an identity of two real sequences is '
               'given only on proven operands, and rows repeated across rounds are not counted twice.'),
              ('readers/lessons/hmmer_search_inputs/build_hmmer_search_sheet/from_the_program_s_text_to_scores_each_stage_does_one_kind_of_work.py',
               "The whole path from the program's text through this sheet to scores, with what each of the "
               'three stages does and leaves to the next.'))}
