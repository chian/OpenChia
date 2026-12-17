LESSON = {'topic': 'A translation returns the product with the stretch it came from, the strand, frame and code it '
          'was made under and what was left over, and refuses an unclear request; adjusted for the other '
          'strand and for a stretch that must be one whole coding sequence',
 'use_when': 'deriving a protein from a stretch of nucleotides (on either strand, in any frame, or as one '
             'whole coding sequence from start to stop) where the product will be graded, mapped back onto '
             'the original sequence or compared later, and which genetic code applies is the choosing '
             "Episode's decision",
 'files': ('task.py',),
 'says': 'translate(sequence, code=, strand=, frame=, start=, end=, cds=) translates one stretch under a '
         'code the caller names and returns a record that says exactly what was translated, so nobody has to '
         'guess the stretch, the strand, the frame, the code or the library that made it. It decides nothing '
         "about the product: a stop inside is kept in it as '*' and listed, not cut, and the whole stretch "
         'is translated whatever the stops.\n'
         '\n'
         'The record: the product (sequence), the code, strand, frame and cds asked for, input_interval (the '
         'stretch asked for), translated_interval (the part actually read, in the coordinates of the input '
         'sequence, zero-based and half-open), trailing_untranslated_bases (the 0, 1 or 2 bases after the '
         "last whole codon), internal_stop_positions (where '*' stands before the last letter), "
         "terminal_stop, the library version, and genetic_code_snapshot: the code's names, start and stop "
         'codons, its whole forward table and the library version, copied at the moment of translating. The '
         "code's own comment gives the reason for the snapshot: saved-result calculations must not silently "
         'adopt a later installed table, including its dual-coding stops or alternative starts. Both callers '
         'hand the grader this snapshot, so every codon is checked against the table the translation used '
         'and never against the one installed that day. The leftovers are stated so a product is never '
         'silently shorter than its stretch and can be mapped back.\n'
         '\n'
         "The code has no default: it is a required keyword, and the tool that offers it says 'derive one "
         "translation under an explicitly chosen code, interval and orientation'. Which code applies (the "
         "organism's table, or the one a gene caller used) is the caller's decision; translation_codes lists "
         'the choices from the same table translate checks against.\n'
         '\n'
         "The adjustment for the other strand: with strand '-' the chosen interval is reverse-complemented "
         'first and the frame is counted along that reverse-complemented stretch, that is from the '
         "interval's end. translated_interval is nevertheless given in the coordinates of the input ('+': "
         "[start + frame, start + frame + used]; '-': [end - frame - used, end - frame]), so the product of "
         'either strand maps back to one interval of the one sequence given. A reader that handles both '
         "strands reads translated_interval and never works out the frame's side itself.\n"
         '\n'
         'The adjustment for a whole coding sequence: with cds=True the translation itself tests that the '
         'stretch is one gene from start to stop. The first codon must be a start codon of the code and '
         "reads as 'M', the last must be a stop and is left out of the product (so terminal_stop is False), "
         'and a stop inside is not allowed. The function refuses a frame other than 0, or a stretch that '
         "does not divide into whole codons, as 'cds_translation_requires_complete_codon_interval'; a "
         "stretch without a start, without a final stop or with a stop inside raises Biopython's own "
         'TranslationError unchanged, which is not a ValueError and not one of the fixed codes. A designer '
         'asks for cds where the stretch is meant to be a whole gene and a stretch that is not should be '
         'refused; leaves it False to translate any stretch and see where its stops fall. The sequence tool '
         'records omitted_terminal_stop whenever cds is set, so the mapping back counts the stop codon that '
         'was cut; the feature translation tool leaves cds False and takes a terminal stop off the product '
         'itself.\n'
         '\n'
         'What it refuses, each as a ValueError whose text is a short fixed code a caller can pass on '
         "unchanged: an unknown code ('unknown_translation_code'), a strand not '+' or '-' or a frame not 0, "
         "1 or 2 ('invalid_translation_orientation'), an interval not inside the sequence "
         "('invalid_sequence_interval'), letters that are not nucleotide letters "
         "('translation_requires_nucleotide_sequence'), and an interval with no whole codon after the frame "
         "('no_complete_codon_in_interval'): unlike an alignment that finds nothing, a stretch with nothing "
         'to translate is refused, not returned empty. RNA letters are read as T. The letter check is only '
         'that every letter is A, C, G, T, U or an ambiguity letter, so a protein written in letters that '
         "are also ambiguity codes, such as 'MKV', passes and translates to 'X': whether the sequence is "
         'nucleotide is for the caller to have settled.\n'
         '\n'
         "How the callers keep it. The sequence tool passes the Episode's code, strand, frame, interval and "
         "cds straight through, then binds translate's own signature with its defaults to hand the grader "
         "the request as it was made (as the alignment recorder binds align_pair's), so no second copy of "
         "the defaults is kept. The feature translation tool translates a feature's joined segments on the "
         "feature's strand and writes the same request out (frame 0, the whole stretch, cds False). Both "
         'keep the record whole as the source and grade it by code on the same call.\n'
         '\n'
         "Fixed numbers: the frames 0 to 2 and the three bases of a codon are the genetic code's own, not a "
         'choice.',
 'shows': 'from function_library.calculations.sequence_ops import translate\n'
          '\n'
          "made = translate('ATGAAATAGTG', code=11)\n"
          "assert made['sequence'] == 'MK*' and made['terminal_stop'] and made['internal_stop_positions'] == "
          '[]\n'
          "assert made['input_interval'] == [0, 11] and made['translated_interval'] == [0, 9]\n"
          "assert made['trailing_untranslated_bases'] == 2\n"
          "assert made['genetic_code_snapshot']['stop_codons'] == ['TAA', 'TAG', 'TGA']\n"
          "assert translate('ATGTAAAAATGA', code=11)['internal_stop_positions'] == [1]\n"
          "minus = translate('ATGAAATGAC', code=11, strand='-', frame=1)\n"
          "assert minus['sequence'] == 'SFH' and minus['translated_interval'] == [0, 9]\n"
          "assert translate('ATGAAATGAC', code=11, frame=1)['translated_interval'] == [1, 10]\n"
          "whole = translate('ATGAAATGA', code=11, cds=True)\n"
          "assert whole['sequence'] == 'MK' and whole['terminal_stop'] is False\n"
          '\n'
          'def refusal(**asked):\n'
          '    try:\n'
          '        translate(**asked)\n'
          '    except Exception as error:\n'
          '        return error\n'
          '\n'
          "unknown = refusal(sequence='ATG', code=999)\n"
          "assert isinstance(unknown, ValueError) and str(unknown) == 'unknown_translation_code'\n"
          "no_stop = refusal(sequence='ATGAAAAAA', code=11, cds=True)\n"
          'assert no_stop is not None and not isinstance(no_stop, ValueError)',
 'runs': 'python',
 'seen_in': (('calculations/sequence_ops.py',
              'translate: the record, the snapshot and its comment, the strand and frame arithmetic, the cds '
              'flag and the refusals'),
             ('tools/sequence_homology_evidence_tools.py',
              "sequence.translate's description; _derive passes the Episode's choices straight through, "
              "binds translate's signature for the grader's request, grades with the record's snapshot and "
              'keeps omitted_terminal_stop when cds is set'),
             ('tools/feature_translation.py',
              "translate_feature_call: the joined stretch on the feature's strand with cds left False, the "
              'request written out, the grader given the snapshot, the terminal stop cut off the product '
              'here; it imports translate from the older copy gene_annotation_episode/sequence_ops.py, whose '
              'translate is the same code'),
             ('grading/sequence_translation_grader.py',
              'grade_translation: every codon checked against the snapshot the record carries')),
 'leads_to': (('calculations/lessons/sequence_ops/translation_codes/the_codes_offered_and_the_codes_accepted_come_from_one_table.py',
               'where the choices of code come from, and why none is marked as the default'),
              ('grading/lessons/sequence_translation_grader/calculate_translation_scores/a_saved_sheet_checks_the_same_later_its_rule_kept_with_it_and_a_changed_cell_made_unknown.py',
               'how the saved snapshot of the code is used to check every codon later, and what a changed '
               'cell becomes'),
              ('grading/lessons/sequence_translation_grader/grade_translation/grading_a_translation_in_the_same_unit_that_made_it.py',
               'the two places the library translates, each grading the product on the same step that made '
               'it'),
              ('readers/lessons/sequence_mapping/map_interval/a_derived_sequence_maps_back_to_its_sources_through_the_path_its_making_reported.py',
               'how the translated interval and the omitted stop become the map of every residue back to the '
               'original sequence'))}
