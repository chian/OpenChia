LESSON = {'topic': 'A reader states how what it found relates to what was asked, literally, with no alignment and no '
          'tolerance, and a mark with two readings that code cannot tell apart (a hard hyphen in a sequence) '
          'is kept, compared both ways, and removed only where the Episode selects it after looking at the '
          'source',
 'use_when': 'a reader must report how a string found in a source relates to the string asked for, so that '
             'the Episode, not the reader, judges whether a tag, a fragment or a substitution is acceptable; '
             'a reader must normalise text where one mark may mean two things and the wrong guess would '
             "change the evidence (a '-' that is a wrapped line or a gap of the molecule), and the decision "
             'should be made by an Episode that can inspect the source and be kept as its choice',
 'files': ('task.py',),
 'says': 'The point: the reader states facts about what is there and judges nothing. Differences, extra '
         'residues and fragments are left explicit; where the evidence cannot separate two readings of a '
         "mark, the reader keeps the mark, gives the consequence of each reading, and takes the Episode's "
         'selection as an argument of the next call.\n'
         '\n'
         'The comparison (_comparison(query, sequence)) returns the first relation that holds, in this '
         'order: full_string_equal; source_contains_complete_query (with positions, and the extra residues '
         'before and after as source_prefix and source_suffix, which is how a tag or a longer construct '
         'shows); source_is_query_fragment (the source is a part of the query, with where it sits in the '
         'query); different_strings_equal_length (only when the lengths are equal and the candidate holds no '
         'hard hyphen: every position where the letters differ, with comparison_basis saying the positions '
         'are literal and not aligned, the first 100 listed with difference_count and '
         'differences_truncated); and no_exact_containment (only the two lengths). Nothing is scored, no gap '
         'is opened, a one-letter shift is not rescued: a candidate that differs by an insertion is simply '
         'no_exact_containment. An alignment is a separate step the Episode can choose.\n'
         '\n'
         'Hard hyphens. Inside a candidate, soft hyphens (U+00AD) and whitespace have one reading, layout, '
         'and are removed by code and recorded with their spans: there is nothing to choose. Hard hyphens '
         "('-', U+2010, U+2011, U+2013) have two. Unless the Episode listed its byte offset in "
         'formatting_hyphen_offsets, a hard hyphen stays in normalized_sequence as the character written, '
         'its offset is in unresolved_hyphen_offsets, and the candidate carries '
         'conditional_comparison_if_hyphens_are_formatting (the same comparison with every hard hyphen taken '
         'out) and a qualification to inspect the source layout first. The plain comparison is made with the '
         'hyphens in: a hyphen where the query has letters makes it read as a difference, and the '
         "equal-length comparison is not offered while a hard hyphen is there. The Episode's way through: "
         'scan; look at the source around the unresolved offsets (the window reader, for the layout); scan '
         'again with the offsets it judged to be layout. Those come out of the string and are recorded as '
         'declared_formatting_hyphen; the rest stay. Two refusals keep a selection honest: an offset that is '
         'not a hard hyphen inside the window examined (formatting_hyphen_not_in_selected_window), and a '
         'hard hyphen in no candidate reported on this page (formatting_hyphen_not_in_recognized_sequence), '
         'for example because the page stopped at its limit before it. next_query empties the list, because '
         "a selection belongs to the page it was made on. The module's words give the reason: hard hyphens "
         'remain unresolved until explicitly selected as layout separators, and no gaps, tags or '
         'substitutions are silently removed. The task text tells the Episode the same: inspect a hard '
         "hyphen's source context and select only confirmed layout hyphens.\n"
         '\n'
         'Fixed numbers: the 100 differences listed is how much of a list a reply keeps, with the true count '
         'and the flag beside it, so nothing is hidden and no decision of an Episode turns on it. The four '
         'hard hyphen characters are the marks with two readings; the soft hyphen and whitespace are the '
         'marks with one.',
 'shows': 'from function_library.readers.source_sequences import _comparison\n'
          "print(_comparison('ACDEFGHIK', 'MSACDEFGHIKLL'))\n"
          "print(_comparison('ACDEFGHIK', 'ACDEWGHIK'))\n"
          "print(_comparison('ACDEFGHIK', 'ACDEGHIK'))\n"
          "print(_comparison('ACDEFGHIK', 'ACDE-FGHIK')['relationship'], _comparison('ACDEFGHIK', "
          "'ACDEFGHIK')['relationship'])\n",
 'runs': 'python',
 'seen_in': [('readers/source_sequences.py',
              "_comparison; in scan, the loop over a candidate's characters that keeps or removes each "
              'hyphen, the conditional comparison and the two refusals of a selection'),
             ('tools/sequence_homology_evidence_tools.py',
              'the catalog description of source.sequence.scan states the hyphen rule to the Episode'),
             ('literature/literature_assay_selection_prompt.py',
              'the task text: inspect the source context of a hard hyphen and select only confirmed layout '
              'hyphens; the conditional correspondence becomes a reading of the source only with that '
              'support')],
 'leads_to': (('readers/lessons/source_sequences/scan/a_source_is_scanned_for_residue_strings_whose_every_residue_keeps_the_bytes_it_came_from_through_markup_layout_and_numbered_rows.py',
               "The scan that reports this comparison on each candidate, keeps each residue's bytes and "
               'takes the hyphen selection as an argument of the next call.'),
              ('readers/lessons/sequence_homology_evidence_source_locations/locate/an_episode_reads_a_stored_source_by_byte_position_after_a_custody_check_and_every_position_it_is_given_can_anchor_a_record.py',
               'The window reader the Episode uses to look at the layout around a hyphen before it selects '
               'it.'),
              ('literature/lessons/literature_assay_selection_prompt/literature_assay_selection_prompt/what_the_grading_instruction_says_of_found_evidence_a_lead_is_no_measurement_and_an_experiment_is_graded_as_soon_as_it_is_read.py',
               'How the instruction an Episode is given tells it to confirm a hard hyphen as layout from its '
               'context, and why a sequence match is a lead to read and not a measurement.'))}
