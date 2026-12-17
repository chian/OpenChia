LESSON = {'topic': 'The reader of a family of measurement: the model says where each number is and what it means, and '
          "code reads the number from the source's own bytes",
 'use_when': 'reading reported measurements out of papers or other documents so that every number a '
             'calculation uses is the one the document prints, with its unit, its spread, its count and its '
             'meaning tied to an exact passage, and nothing the model typed',
 'files': ('task.py', 'episode.py'),
 'says': 'A family of measurement is one kind of reported quantity (kinetic parameters, binding parameters, '
         "rates, ratios of a signal, concentrations over a time window, an intervention's arms, and so on) "
         'read and worked out the same way in every kind. Each family is three pieces: a reader '
         '(<evidence>_literature_<family>_inputs.py, here literature_perturbation_inputs.py), a calculator '
         '(_calculations.py) and a store (_storage.py); some add a check of what was saved (_validation.py) '
         'and most have an instruction for the model (literature_<family>_prompt.py). '
         'read_perturbation_inputs shows the reader plainly, and read_<family>_inputs of every kind is built '
         'the same way.\n'
         'The reader takes the closed arguments the model filled and a callback read_source(ref, '
         'representation) that authorizes the source (received by this Episode, inside its scope) and '
         'returns its exact bytes; whatever the callback refuses passes through untouched. It then checks '
         'each witness against those bytes: a witness is a span of a source, a quotation given with it must '
         'be exactly the bytes at that span or the whole call is refused, and a span given without one takes '
         'its text from the bytes; it checks every stated meaning against its fixed vocabulary, where '
         "'unknown' is always allowed and any other meaning (or a stated orientation) needs at least one "
         'interpretation witness in the call (the kinetic reader asks two distinct quotes for '
         "'conflicting'); reads each number from retained bytes, either a selected span of printed text (the "
         'numeral, its comparator or approximation sign and its unit read from separate spans, a span that '
         'cuts a number or a unit short refused) or a retained data file of a closed form; gives each '
         'measurement an identity key hashed from where it was read, so the same measurement read twice is '
         'known to be one, and refuses one key that carries two values; and returns what it read with every '
         "source it touched. It recognizes a unit only from a table of known spellings (this family's tables "
         'list spellings of one unit and convert nothing), and does no other arithmetic, no acquisition, no '
         'calibration and no repair; it never infers independence, a missing spread or a missing count.\n'
         'Why it is built so: extraction is only extraction. Finding which passage names the experiment and '
         "which printed number is the measurement is the model's part; reading that number exactly, and "
         "doing the arithmetic, is code's. So every number in a sheet traces to the bytes it was read from "
         'and can be read again the same way. A matching quotation proves custody of the words, not that the '
         "meaning the model gave them is right; each meaning therefore stays with its quote, and 'unknown' "
         'stays unknown rather than becoming a guess. Nothing here judges whether the experiment was good: '
         'that belongs to the sheet that scores.\n'
         'Where a document gives no printed number, as with a bar in a figure, the reader measures it from '
         'the image (literature_figure_inputs), still with no number among the arguments.\n'
         'Fixed numbers: none takes a decision. The unit tables are equivalences (per hour written four ways '
         'is one unit); a spelling the table does not know is refused (unsupported unit), never converted by '
         'guess.',
 'leads_to': (('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the closed form the reader takes, which has no field where a number could be typed'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/a_printed_number_is_a_point_only_if_its_surroundings_say_so.py',
               'the checks of the bytes around a selected number, so that a cut-off sign, digit or unit '
               'cannot change what it means'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'what is done with what the reader returns: exact arithmetic into cells that judge nothing'),
              ('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               'where no number is printed: a value read by code from the bytes of a figure on what the '
               'Episode nominated'),
              ('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               "the instruction the model reads before it fills a family's form"))}
