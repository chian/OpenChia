LESSON = {'topic': 'A sequence measurement returns what it measured with the terms it was made under, marks what it '
          'could not measure as a value, and leaves what it means to the Episode: a pairwise alignment, the '
          "letters at chosen positions of it, and a sequence's composition",
 'use_when': 'comparing two sequences, looking at chosen positions of a comparison, or measuring what a '
             'sequence is made of, where the result is graded, kept and read again later and the Episode, '
             'not the calculation, decides what it means (whether two sequences are related, what a '
             'difference at a site does, what kind of molecule a sequence is)',
 'files': ('task.py',),
 'with': ('compare_sites', 'inspect_sequence'),
 'says': 'These three calculations measure and do not interpret. Each returns what it measured, with what '
         'could not be measured written as a value (None, False, a plain word), not raised as an error and '
         'not filled in; align_pair and inspect_sequence also write into their record the terms it was made '
         "under and its limits in words (compare_sites' rows carry neither: its terms are those of the "
         'alignment it reads). None of them chooses a follow-up, changes an input, selects an annotation or '
         "decides whether the work goes on: the module says so of itself. What it means is the Episode's to "
         'decide from the numbers. All positions are zero-based and intervals half-open, the end not '
         'included.\n'
         '\n'
         'align_pair(query, reference, molecule=, mode=) keeps the best alignment the aligner finds as one '
         "record: the two gapped strings ('-' for a gap), the coordinates path, the native score, the "
         'aligned interval of each sequence (from the first to the last of its positions that stand in the '
         'alignment, a letter opposite a gap included), both full lengths, and the model it was made under: '
         "the mode, the matrix, the gap-open and gap-extend scores, the aligner library's version and the "
         "format name 'biopython_pairwise_native' the grader looks for. Its 'limitations' say that a "
         'pairwise alignment is not a database significance test and that one alignment is not an orthology '
         'or function assignment. Protein pairs are scored with BLOSUM62; DNA and RNA pairs with match 2 and '
         'mismatch -1 after U is read as T (the aligned strings of an RNA pair are written with T). Local '
         'mode scores the best stretch the two share, global mode aligns them end to end. Two sequences that '
         'share nothing under local mode are a result, not an error: aligned is False, native_score is None, '
         'and the record still holds both lengths and the whole model; the pairwise grader reads it as '
         "'no_alignment', a measured result. Only the first alignment the aligner yields is kept (equal ties "
         'are not reported), and both sequences are aligned as given: the reverse complement is never tried, '
         'so a caller that wants the other strand orients the query first. Letters are not checked against '
         "the molecule (a protein given as 'dna' is scored as nucleotides): which molecule a sequence is, "
         'the caller has settled (inspect_sequence, below, measures which alphabets the letters fit and does '
         'not settle it either). Refused, as a ValueError whose text is a short fixed code: a molecule other '
         "than protein, dna or rna or a mode other than local or global ('invalid_alignment_model'), and an "
         "empty sequence ('empty_alignment_sequence').\n"
         '\n'
         'compare_sites(alignment, reference_positions) reads that record at positions chosen on the '
         'reference and returns one row for each position asked, in the order asked, repeats included: the '
         'reference position and letter, the query position and letter, and one plain word for the relation, '
         "'identical', 'substituted', 'gap' (the query has a gap there; its fields are None) or "
         "'outside_alignment' (the position lies outside the aligned stretch; every other field is None). It "
         'walks the two gapped strings from the start of each aligned interval, so the positions are '
         'positions in the original sequences, not columns; a query letter opposite a reference gap belongs '
         'to no reference position and is not reported. It never aligns again and says nothing of what a '
         'substitution does. It refuses a record whose aligned is not true '
         "('site_comparison_requires_alignment') and a position that is not an integer inside the reference "
         "('invalid_reference_site'). In this library the site tool does not call it: the site reader does "
         "the same on the grader's checked sheet rebuilt from the same kept record, with more words "
         "('query_gap', 'reference_skip', 'unavailable', inserted query positions), denominators for "
         "identity and coverage, and a refusal of a record whose aligner version differs from its source's. "
         'compare_sites is the plain form, for where the letters at the positions are all that is wanted; '
         'the reader is for a result that is graded, kept, or must say what could not be read.\n'
         '\n'
         'inspect_sequence(sequence) upper-cases the letters and returns counts, not a verdict: the length, '
         'every letter with its count, compatible_alphabets, gc_fraction with gc_denominator, the positions '
         "of literal '*', and two statements, coordinate_system 'zero_based_half_open' and interpretation "
         "'alphabet_compatibility_is_not_biological_identity'. compatible_alphabets lists every alphabet the "
         'letters fit, not one answer: dna (A C G T and the ambiguity letters R Y S W K M B D H V N), rna '
         "(the same with U for T) and protein (the amino-acid letters with B X Z J U O and '*'). 'ACG' fits "
         "all three, 'ACGT' dna and protein, 'MKV*' only protein; the Episode that knows where the sequence "
         'came from decides which it is. GC is worked out only where it means something: the denominator '
         'counts A, C, G, T and U (ambiguity letters are in the length but not in it), and where the letters '
         'fit neither dna nor rna the fraction is None and the denominator 0, so a protein never gets a GC '
         'value that looks like a number; a nucleotide sequence of only ambiguity letters also gives None. '
         'Nothing is refused: an empty string has length 0 and fits all three alphabets.\n'
         '\n'
         'How the sequence tool uses them, which is the path a designer copies. align_pair is handed only '
         'the two complete sequences, read in the molecule the Episode chose, and the mode the Episode '
         'chose; the matrix and the gap scores stay at what the function sets. It runs in a separate process '
         'on copied operands with no record store (jobs/sequence_w*.py); the tool refuses to start it while '
         'a database transaction is open, and a refusal comes back as its short code with its own exit '
         'status. The record that comes back is kept whole as the source and graded by code on the same call '
         "(the pairwise grader), never by an Episode's choice; the Episode is shown identity and coverage "
         "from the grader's sheet beside it. The recorder of how long alignments take binds align_pair's own "
         'signature and defaults (jobs/ordinary_execution.py), so the model recorded is the one the function '
         'used and no second set of settings is kept beside it. Chosen positions are read later from the '
         'kept record; another alignment is never run to answer a question about sites. inspect_sequence '
         "runs in the tool's own process; the molecule recorded beside its counts is the subject's own, not "
         'one inferred from the alphabets; the gc_fraction and gc_denominator shown are the ones the '
         "composition grader calculated on the same call, with this function's other counts kept beside "
         'them; and since this record names no library version, the tool writes the version onto the '
         'source.\n'
         '\n'
         'Fixed numbers: BLOSUM62, 2 and -1, and the gap defaults -10.0 (open) and -0.5 (extend) are '
         'settings of an automatic scoring calculation, each written into the result it produced; the letter '
         "sets are the alphabets' own meaning. None of them takes a decision from an Episode: the "
         'calculations take no threshold and award no credit.',
 'shows': 'from function_library.calculations.sequence_ops import align_pair, compare_sites, '
          'inspect_sequence\n'
          '\n'
          "whole = align_pair('MKVLQ', 'MKVALEQ', molecule='protein', mode='global')\n"
          "assert whole['aligned_query'] == 'MKVL--Q' and whole['aligned_reference'] == 'MKVALEQ'\n"
          "assert whole['matrix'] == 'BLOSUM62' and whole['gap_open'] == -10.0 and whole['native_format'] == "
          "'biopython_pairwise_native'\n"
          "assert whole['query_interval'] == [0, 5] and whole['reference_interval'] == [0, 7]\n"
          "nothing = align_pair('AAAA', 'CCCC', molecule='dna')\n"
          "assert nothing['aligned'] is False and nothing['native_score'] is None and "
          "nothing['reference_length'] == 4\n"
          'rows = compare_sites(whole, [0, 4, 3, 3])\n'
          "assert [row['relationship'] for row in rows] == ['identical', 'gap', 'substituted', "
          "'substituted']\n"
          "local = align_pair('XXMKVLQ', 'GGMKVALEQ', molecule='protein', mode='local')\n"
          "assert compare_sites(local, [0])[0]['relationship'] == 'outside_alignment'\n"
          "assert compare_sites(local, [2])[0]['query_position'] == 2\n"
          "assert inspect_sequence('ACG')['compatible_alphabets'] == ['dna', 'rna', 'protein']\n"
          "seen = inspect_sequence('MKV*')\n"
          "assert seen['compatible_alphabets'] == ['protein'] and seen['gc_fraction'] is None and "
          "seen['gc_denominator'] == 0\n"
          "dna = inspect_sequence('acgtn')\n"
          "assert dna['gc_denominator'] == 4 and dna['gc_fraction'] == 0.5 and dna['length'] == 5",
 'runs': 'python',
 'seen_in': (('calculations/sequence_ops.py',
              "the module's docstring, then align_pair, compare_sites and inspect_sequence: the same in all "
              'three is one record with its terms and what could not be measured as a value; particular to '
              'align_pair is the model written in and the empty result, to compare_sites the walk over the '
              'gapped strings in original positions, to inspect_sequence the list of every alphabet that '
              'fits and the GC fraction left None where it means nothing'),
             ('tools/sequence_homology_evidence_tools.py',
              'the descriptions of sequence.align, sequence.sites and sequence.inspect say what is not '
              "decided; _alignment_arguments hands align_pair the Episode's molecule and mode only; "
              '_align_one grades the record that came back and keeps it whole; the sequence.inspect branch '
              "keeps the subject's own molecule and the composition grader's GC beside the counts"),
             ('jobs/sequence_w*.py',
              'the separate process align_pair runs in: copied operands, no record store, exit status by how '
              'it ended'),
             ('jobs/ordinary_execution.py',
              "alignment_class binds align_pair's own signature and defaults, so the model recorded is the "
              'one the function used'),
             ('grading/*_biopython_pairwise_grader.py',
              "reads the 'biopython_pairwise_native' record into a sheet; an unaligned record is the status "
              "'no_alignment'"),
             ('readers/alignment_site_inputs.py',
              'extract_biopython_reference_sites: the fuller reading of chosen positions, from the sheet '
              'rebuilt from the kept record'),
             ('grading/sequence_composition_grader.py',
              'grade_sequence_composition: the composition graded on the same call as inspect_sequence')),
 'leads_to': (('grading/lessons/evolutionary_history_evidence_biopython_pairwise_grader/grade_biopython_pairwise/every_aligner_graded_through_one_common_correspondence_sheet.py',
               'how the alignment record is read into a sheet that marks what is missing or conflicting '
               'instead of filling it'),
              ('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/one_alignment_read_into_rows_for_chosen_positions_or_a_window_of_columns_adjusted_to_how_the_program_hands_it_over.py',
               'the fuller form of the site observation, for results that are kept and graded'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'why the record that comes back is graded by code on the go that made it and never by a '
               'choice of the model, and where grading goes when a result comes from children'))}
