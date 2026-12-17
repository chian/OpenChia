LESSON = {'topic': "The form for reading a printed relative signal straight from a paper's text or from the Episode's "
          "own image view: meanings from fixed lists with quoted witnesses, and a figure's printed number "
          "typed as the quote of a region, kept as the Episode's interpretation",
 'use_when': 'asking for a reported ratio, percentage or pair of printed signals (a band or transcript '
             'signal of a variant against a reference) to be read from a paper when the number may be '
             'printed only inside a figure, and the Episode must say both which printed literals it '
             'nominates and what the comparison is',
 'files': ('task.py',),
 'says': 'relative_signal_source_arguments_schema() is the closed form of one call (every field required, '
         "none may be added). It holds the paper's source reference; thirteen literal meanings of the "
         'comparison (subject, variant, reference, organism, genotype, construct variant and reference, '
         'preparation variant and reference, experiment, condition, endpoint, normalization), each with a '
         'status of known, unknown or conflicting, a value and witnesses; four meanings from fixed lists '
         '(signal_kind: protein band, transcript signal or other; reference_role: tagged wild-type '
         'complementation, endogenous wild type or other; arrangement: single preparation, replacement, '
         'coexistence or not applicable; signal_use: experimental comparability, measured endpoint or '
         'other); and one entry for each representation of the signal that is nominated. A representation is '
         'one of four kinds. jats_percent names a section, a paragraph, the subject the paragraph must name, '
         'the variant label and the reference literal. visual_ratio, visual_percent and visual_signal_pair '
         'name candidates read from an image: each candidate is a numerator and, for a pair only, a '
         'denominator, each an image witness (the view, a box [left, top, right, bottom] in pixels, and the '
         'printed literal as its quote); a reading state of exact, ambiguous, unreadable or conflicting; '
         'fragments for what could not be read; and, for a pair, whether the two signals share a scale '
         '(supported, different, unknown, conflicting). Every representation also states whether it is the '
         'same single reported quantity as the comparison (supported, different, unknown, conflicting) and '
         'which physical measurement and which reference measurement it is, each with witnesses.\n'
         'What is particular to this form. Where a number is printed in text, the form takes a selector and '
         'the code reads the number from the bytes. Where it is printed only in a figure, no code here can '
         'read it: the Episode types the literal it sees as the quote of a region of its own view, and the '
         "code only confirms that the region lies inside that view and keeps the literal as the Episode's "
         'interpretation, never as verified text. The code does no image reading of its own (no '
         "densitometry, no character recognition, no calibration); a band's darkness is not a printed number "
         'and has no place in this form.\n'
         "Why the meanings are asked with witnesses and 'unknown' and 'conflicting' are allowed: the "
         'instruction of this family names the traps. A label of wild type may mean complementation by a '
         'tagged plasmid and not an unmodified organism; equal values, repeated displays and a common paper '
         'prove neither that two displays are one measurement nor that they are independent; two signals may '
         'share no scale (different exposures do not automatically share one); and the figure may be '
         'unreadable or may be read two ways, which the form lets the Episode say instead of forcing one '
         'number.\n'
         'When to use it: the number is printed in a figure or in prose and an Episode has examined the '
         'source itself. Where the figure has been transcribed beforehand into a retained record that code '
         'checks, or where the number is printed text or sits in a retained data file, the other forms of '
         "this library (the ratio family's, the request form with no field for a number) are the ones to "
         'use.\n'
         'Fixed numbers: none; the box has four whole numbers because a region has four sides.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_source_storage.py',
              'ratio_source_population_schema returns this form unchanged as the request of the store'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_validation.py',
              '_validate_selection: the rules that make the choices in this form agree with each other')),
 'leads_to': [('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'The form every family builds, in which no field takes a number, of which this one is the '
               'variant for figures.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_storage/ratio_population_schema/what_a_signal_means_is_the_episodes_reading_with_unknown_and_conflicting_allowed_and_witnessed.py',
               'The same meanings of a signal in the family that reads a paragraph and retained '
               'transcriptions instead.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/read_relative_signal_source_inputs/a_printed_figure_value_is_read_from_the_episodes_own_view_by_authenticating_the_region_and_parsing_the_literal.py',
               'What the reader does with the nominated regions and literals: what it authenticates and what '
               'it never certifies.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/validate_relative_signal_source_selection/a_reading_state_must_agree_with_the_candidates_and_witnesses_the_episode_offers.py',
               'The agreement rules this form cannot state by itself, which refuse a reading state or a '
               'meaning not borne out by its candidates and witnesses.'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               'The whole path this form starts: the reader, the calculator, the saved check and the store '
               'that take what the Episode nominates here, up to the cell a grader takes.')]}
