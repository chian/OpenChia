LESSON = {'topic': 'A sequence view: cut, join and reverse-complement a sequence under a molecule model the caller '
          'states and the result marks as an assumption, then publish it with the exact path of its letters '
          'and grade it from what was saved',
 'use_when': 'building a step that takes a piece of a sequence, joins several pieces or reverse-complements '
             'them, where the molecule (DNA, RNA or protein) may not be known and must not be guessed, and '
             'where later steps must follow each position of the new piece back to the material it came from',
 'files': ('task.py',),
 'says': 'view_sequence(sequence, molecule=, segments=, orientation=) makes a new value and changes nothing '
         "it was given. The caller must state the molecule model, 'dna', 'rna' or 'protein'; anything else "
         'is refused (explicit_sequence_model_required), and the letters are never looked at to decide it. '
         'The result says so: beside the selected sequence it carries molecule_model, molecule_assignment '
         "'not_performed' and the limitation 'selected_processing_model_does_not_establish_input_identity'. "
         'Choosing a model to process a sequence under is an assumption of this operation, not a finding '
         'about what the material is. The result also returns what the caller needs to place every letter: '
         "input_segments as given, the input and output lengths, coordinate_system 'zero_based_half_open' "
         'and operation_version. The function knows nothing of stores, scopes or other coordinates; the '
         'caller builds the source path from what it returns.\n'
         '\n'
         'The cut. Segments are {start, end} rows, exactly those two keys, ints (a bool is refused), with 0 '
         "<= start < end <= the sequence's length; they are cut in the order given and joined, so a view may "
         'reorder, repeat or overlap pieces, and with segments not given the whole sequence is taken. A '
         'malformed, empty or out-of-range segment, or an empty list of segments, is refused with one code '
         '(view_interval_outside_subject); an empty or non-string sequence and an orientation other than '
         "'as_is' or 'reverse_complement' are refused too, each with its own code. The reverse complement is "
         "taken on the joined pieces, after joining; it is refused for 'protein' and for any selected "
         "letter, upper-cased, outside the IUPAC nucleotide letters; 'rna' gives the RNA complement (A pairs "
         "with U), 'dna' the DNA one. Every refusal is loud: nothing is repaired and no partial view comes "
         'back.\n'
         '\n'
         "The step around it, as the sequence.view branch of _derive walks it, in this order: the subject's "
         'letters are taken (a feature on the minus strand is itself a reverse-complement view, taken under '
         "the subject's own molecule when that is known and under the caller's model only when it is "
         "'unspecified'); the requested segments are mapped to the original material they cover and checked "
         'against the scope the Episode was given, before anything is cut; view_sequence makes the view, and '
         "a refusal is re-raised as the step's contract error with the same code; the extraction grader is "
         'run on the result in the same go, with the request as it ran and its defaults filled in. Then the '
         'result is published: a source with the operation version, a processing context '
         "'sequence_view_model' recording the model chosen, a feature for the region (its segments and "
         "strand), and a product whose mapping is extract_path over the parent's path, the segments "
         "multiplied by the parent's units_per_symbol and strand '-' when the view was reverse-complemented, "
         'so each position of the view follows back through reversals and joined pieces to the material. The '
         'product record is given the stated model as its molecule, with the context beside it naming that '
         "as the view's model, and later steps read it as the product's molecule: a minus-strand feature on "
         'the view is reverse-complemented under it, and an alignment operand of the view carries it. The '
         "step's description says that it does not classify the input and is not a prerequisite for direct "
         'searches: a view is taken on purpose, where a later step (a search, an alignment, a translation) '
         'needs a bounded or oriented operand.\n'
         '\n'
         'The check is apart from the maker. The extraction grader never calls view_sequence: it is handed '
         'the input, the saved result and the request in force, recomputes the cut and the complement with '
         'its own fixed complement table, so that a later version of the sequence library cannot change what '
         'an old result is held to, and compares letter by letter. A result of another operation version is '
         'refused as not this operation. It reports whether the saved result and its path agree and judges '
         'nothing else, so it can be run again from the saved sheet alone.\n'
         '\n'
         'Fixed sets: the IUPAC nucleotide letters define what may be complemented, a letter outside them is '
         'a refusal and not a guess; the operation version string is what the grader holds a result to. '
         'Neither takes a decision from an Episode.',
 'shows': 'from function_library.readers.sequence_views import view_sequence\n'
          'from function_library.readers.sequence_mapping import extract_path\n'
          '\n'
          "v = view_sequence('AACCGGTT', molecule='dna', segments=[{'start': 0, 'end': 2}, {'start': 4, "
          "'end': 8}], orientation='reverse_complement')\n"
          "assert v['sequence'] == 'AACCTT'\n"
          "assert v['molecule_assignment'] == 'not_performed' and v['input_length'] == 8 and "
          "v['output_length'] == 6\n"
          "# the caller builds the path of the view's letters from what it returned\n"
          "parent = [{'subject_ref': 'g', 'start': 0, 'end': 8, 'unit': 'nt', 'strand': '+'}]\n"
          "path = extract_path(parent, v['input_segments'], strand='-')\n"
          "assert [(r['start'], r['end'], r['strand']) for r in path] == [(4, 8, '-'), (0, 2, '-')]\n"
          "assert view_sequence('AUGC', molecule='rna', orientation='reverse_complement')['sequence'] == "
          "'GCAU'",
 'runs': 'python',
 'seen_in': (('readers/sequence_views.py',
              'view_sequence: the model is a required argument, the result marks it as an assumption and '
              'returns the segments and lengths the caller needs for the path'),
             ('tools/sequence_homology_evidence_tools.py',
              '_derive (sequence.view): scope check before the cut, refusal to contract error, grading on '
              'the same go, the published source, context, feature and product with its mapping; _sequence '
              "takes a minus-strand feature's letters through view_sequence"),
             ('readers/sequence_mapping.py', "extract_path builds the published path of the view's letters"),
             ('gene_annotation_episode/state.py',
              "subject_molecule returns a product's molecule, which for a view is the model the caller "
              'stated'),
             ('grading/sequence_extraction_grader.py',
              'recomputes the view from the input, the saved result and the request in force; '
              'frozen_reverse_complement is its own complement table')),
 'leads_to': (('readers/lessons/sequence_mapping/map_interval/a_derived_sequence_maps_back_to_its_sources_through_the_path_its_making_reported.py',
               'The path the view is published with, how it is read back on every use, and what a reader '
               'reports when it is missing or does not fit.'),
              ('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               'The two-step grading the extraction grader follows on the go that made the view: a kept '
               'sheet, then scores worked out from it alone, measuring and judging nothing.'),
              ('grading/lessons/sequence_translation_grader/calculate_translation_scores/a_saved_sheet_checks_the_same_later_its_rule_kept_with_it_and_a_changed_cell_made_unknown.py',
               'Why the extraction grader checks a saved view by its own frozen complement table and makes a '
               'changed cell unknown, so a later library cannot change what an old view is held to.'))}
