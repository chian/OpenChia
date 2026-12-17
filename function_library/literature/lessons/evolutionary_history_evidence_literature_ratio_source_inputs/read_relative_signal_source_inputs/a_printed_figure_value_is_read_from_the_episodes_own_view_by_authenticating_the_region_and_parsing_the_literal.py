LESSON = {'topic': "Reading a printed figure value: code authenticates the Episode's view and the region it named and "
          'parses the literal it typed, but never certifies that the literal is what the picture shows',
 'use_when': 'turning a number that is printed in a figure (a normalized ratio, a percentage, a pair of '
             'printed signals) into an exact value when an Episode has looked at the picture and nominated '
             'the literal, and the calculation must be able to show which pixels the literal was taken from '
             'without trusting the typing',
 'files': ('task.py',),
 'says': 'read_relative_signal_source_inputs(selection, read_source=, read_view=, evidence_origin=) turns '
         "the Episode's selection into a saved extraction in three steps. First it asks the callbacks for "
         'every source and every view the selection depends on, before any decoding or parsing; a source or '
         'view whose callback raises an OS error of kind file missing, input/output failure or timeout is '
         'kept as unavailable with a diagnostic, and any other failure is raised (a callback that returns '
         'nothing is not a signal of absence). Second it authenticates what came back. A view is the stored '
         "original image with the frame, mode, size and format the view's metadata states, and a display "
         'image that is a one-frame PNG whose pixels are those of the selected frame (colour converted only '
         'as the metadata says); the view must carry the receipt of the action that made it (run, Episode, '
         'operation, result hash). A quote taken from text is found again at its exact byte span, and one '
         'differing character refuses the whole call. Third it parses each nominated literal itself: an '
         'optional comparator (less than, at most, more than, at least), a signed decimal, a percent sign '
         'where the kind says percent, into an exact fraction, a float and the interval of values the '
         'printed literal allows (the arithmetic is in the lesson on exact bounds). A literal that cannot be '
         "parsed, a negative one or the limit 'less than 0' keeps a diagnostic and no value; 'ND' on its own "
         'gives no limit.\n'
         'What is authenticated and what is not. For a figure witness the code proves that the region lies '
         "inside the view's pixels and that the view's bytes are the ones named; it stamps the witness as an "
         "interpretation of the investigating Episode, with authentication 'native_view_bytes_and_geometry'. "
         "The literal typed as the quote is not checked against the pixels: the reader's own words are that "
         'visual literals remain episode interpretations, never verified character recognition. For a text '
         "witness the quote is proved against the bytes ('exact_utf8_span', attributed to the literal source "
         'record). Each reading also carries a key hashed from where it was read (the original image, frame, '
         "region and quote, or the paragraph and the expression's span), so a display read twice is known to "
         'be one reading by the sheet that follows.\n'
         'Why it is built so: the instruction of this family tells the Episode to examine the native view it '
         'itself received, to nominate the complete numerator and reference regions, and to keep the '
         'complete literal with its percent sign or inequality; code then holds what code can hold (the '
         'bytes, the geometry, the arithmetic) and leaves the reading of the picture to the Episode. A pair '
         'is divided only where the Episode has said, with witnesses, that the two signals share a scale; a '
         'state that is exact, ambiguous, unreadable or conflicting is carried as it was stated, with every '
         'alternative, so nothing is chosen by code.\n'
         'A nominated region that falls outside its view is refused; a region of a view that is unavailable '
         'gives no locator and the reading is reported unavailable, not guessed. The result is checked again '
         "by the extraction's own validation before it is returned.\n"
         'Fixed numbers: none takes a decision. The set of failures counted as absence is the set that means '
         "the source could not be read; the digit limit of the parse is the interpreter's own integer-string "
         'limit (4300 when the interpreter sets none), used only so that a literal with an enormous exponent '
         'is reported out of range and not expanded.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_source_validation.py',
              '_operand, _literal and _ratio_reading: the parse of a literal and the arithmetic the reader '
              'calls'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_storage.py',
              'populate: the two callbacks read_source and read_view, which authorize each source and each '
              "view in the Episode's scope before handing bytes to the reader")),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/relative_signal_source_arguments_schema/a_printed_figure_value_is_typed_by_the_episode_as_a_quote_of_a_region_of_its_own_view.py',
               'The form whose regions and typed literals this reader takes, with the meanings and reading '
               'states the Episode states.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_calculations/populate_relative_signal/a_printed_relative_signal_is_a_ratio_only_as_an_exact_point_and_its_readings_give_one_value_only_when_all_agree.py',
               'What the calculator makes of the readings this reader returns: one value only when every '
               "selected reading is resolved and agrees, and how this reader's prose grammar differs from "
               "the first reader's."),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_validation/validate_relative_signal_saved/a_printed_literal_becomes_exact_bounds_and_a_ratio_of_bounds_widens_outward_to_floats.py',
               'How a parsed literal becomes exact bounds and a ratio of bounds, the arithmetic this reader '
               'calls.'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'The reader of every family, where the number is printed text and code reads it from the '
               'bytes; this reader carries that over to figures.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_source_or_an_image_view_is_used_only_if_inside_the_scope_in_the_pages_lineage_and_made_by_the_tool_for_this_episode.py',
               "The store's callbacks, which authorize each source and each view before any bytes reach this "
               'reader.'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_visual_inputs/read_binding_visual_inputs/a_number_printed_in_an_image_is_nominated_by_the_episode_authenticated_by_code_and_read_only_when_exact.py',
               'The same rule for numbers printed in images in the binding family, with crops of a page and '
               'one custody class shared by several readers.'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               "The whole path this reader is the second step of: the Episode's form before it, and the "
               'calculator, the saved check and the store after it, each taking only what the one before '
               'saved.')]}
