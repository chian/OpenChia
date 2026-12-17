LESSON = {'topic': "A duration is read from the source's bytes with its number and its unit selected apart, the unit "
          'converted to minutes only from a short table, and a time that cannot be converted left as an '
          'explained empty value',
 'use_when': 'building the reader of a time reported in a document (a time to completion, to equilibrium, an '
             'incubation needed for a stated state) for two preparations that are to be compared, where the '
             'unit must be exact, a unit cut short or a rate must not pass for a time, and a measurement '
             'printed twice must be known to be one',
 'files': ('task.py', 'episode.py'),
 'with': ('completion_time_arguments_schema', 'time_unit_scale', 'measurement_location'),
 'says': 'Point: read_completion_time_inputs is the reader of the completion-time family. The pattern (the '
         'model says where each number is and what it means, code reads the number from the bytes, and the '
         'form has no field for a number) is in the two lessons on the reader and its request form, and the '
         "amount family's reader is the nearest variation; this lesson is what is particular to times. From "
         'the closed arguments the model filled and the sources a callback returns, it gives for a numerator '
         'and a denominator the time in exact minutes, its bound, whether it is approximate, its origin, two '
         "keys, and the model's meanings each tied to quotes.\n"
         'The form (completion_time_arguments_schema). Everything is required and a missing thing is stated: '
         'a quantity is null when no time was found. A quantity holds six literals as quotes or null '
         '(subject, construct, preparation, condition, endpoint, and the passage that identifies the '
         'measurement), one measurement (the numeral selected by its character positions inside a quote, and '
         'the unit selected as a passage of its own, or two or more passages that disagree, or null) and a '
         'qualification chosen from a fixed list (reported point, qualified as approximate by the source, '
         'unknown, conflicting). Above the quantities sit the experiment, the intended change, the list of '
         'other changes, and four stated relationships, each a value from a fixed list with the quotes that '
         'support it: the endpoint relation and the preparation relation (same, different, unknown, '
         'conflicting), the pair relationship (supported, unknown, conflicting) and the status of other '
         'changes (described, partial, unknown, conflicting). A value other than unknown needs at least one '
         "quote and conflicting needs two quotes at different places; that check is the amount family's, "
         'which this reader reuses.\n'
         'The number is read by the same reader the rate families use, in the role of a rate, for its '
         "guards: a limit written before the numeral ('less than', 'at least', an inequality sign) is read "
         "as the number's relation, 'about' and its signs as approximate, and a percent, a range, a number "
         'inside arithmetic or a partly selected numeral is refused.\n'
         'The unit is converted by exact fractions from a table of known spellings, markup and entities '
         'removed first: min, mins, minute(s) are 1; s, sec, secs, second(s) are 1/60; h, hour(s) are 60 '
         'minutes. A unit that is not in the table (milliseconds, days) is kept as written and the time is '
         'empty with unsupported_source_time_unit; no unit gives source_time_unit_unreported; passages that '
         'disagree give source_time_unit_conflicting; a time that is negative, or zero with no lower limit, '
         'gives nonpositive_physical_time. These are explained empty values and not refusals, so the other '
         'operand and the comparison that does not need this one are not lost. What is refused is a unit cut '
         "short: letters, an underscore, a slash or a caret directly before the selected passage, a 'per' "
         "before it, or after it a letter, a percent sign, a slash, a power, a minus one or 'per' and a time "
         "unit (partial_source_time_unit), since 'per min' names a rate and not a duration. If the numeral "
         'is directly followed on the page by a printed unit of another scale, or by a percent or a unit of '
         'concentration, mass, amount or volume, the reader refuses (source_time_unit_mismatch). A unit '
         'printed once in a header and not after the numeral is not checked: it stays an interpretation the '
         "model selects. A time converted from seconds or hours has origin 'derived', one in minutes "
         "'reported', one from a test fixture 'synthetic'.\n"
         'Two keys, as in the amount reader and for the same reason: the measurement key is made from the '
         'exact position of the numeral in the source (measurement_location), so one printed number read '
         'twice is one measurement; the physical observation key is made from the passage the model named as '
         'identifying the measurement, so a time printed in two places can still be known to be one. The '
         'calculator refuses a pair that shares either.\n'
         'The reader returns what it read with the list of every source it opened and opens none but through '
         'the callback; it makes no model call, no scientific judgement and no arithmetic beyond the unit '
         'scale.\n'
         'Fixed numbers: none takes a decision. The unit table is equivalences; the two keys are identities; '
         "the form's lists are closed vocabularies.",
 'seen_in': (('literature/evolutionary_history_evidence_literature_amount_inputs.py',
              'read_amount_inputs, the nearest variation: a concentration or mass amount with its own unit '
              'table and the same two keys; _interpret, _saved_interpretation and _keys are the pieces of it '
              'this reader reuses for its meanings'),
             ('literature/evolutionary_history_evidence_literature_rate_native_inputs.py',
              '_number, the reader of a numeral with its limit and approximation, and _field_contexts, the '
              'text on either side of a selection inside its own table cell or paragraph, which the unit '
              'checks read'),
             ('literature/evolutionary_history_evidence_literature_completion_time_calculations.py',
              "what the reader's per-operand reason, bound and keys become: the cells and the order of "
              'checks'),
             ('literature/experimental_activity_evidence_literature_completion_time_inputs.py',
              'the same code, made for the other kind of evidence; nothing differs in what it does'),
             ('literature/literature_completion_time_prompt.py',
              'the instruction that tells the model what a completion time is and is not before it selects '
              'spans')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the pattern this reader follows: the model says where each number is and what it means, code '
               'reads the number from the bytes and returns every source it opened'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'why the request form holds places, quotes and meanings from fixed lists and has no field '
               'where a time could be typed'),
              ('literature/lessons/evolutionary_history_evidence_literature_amount_inputs/read_amount_inputs/an_amount_is_read_from_the_bytes_and_a_unit_cut_short_is_refused.py',
               'the nearest variation: the amount reader, with its own unit table and the same two keys, '
               "whose checks of the model's meanings this reader reuses"),
              ('literature/lessons/evolutionary_history_evidence_literature_completion_time_inputs/validate_completion_time_extraction/a_saved_time_extraction_is_checked_by_deriving_each_time_again_from_what_it_kept.py',
               'how what this reader saves is checked later by deriving each time again from the kept number '
               'and unit, with no source read'),
              ('literature/lessons/evolutionary_history_evidence_literature_completion_time_calculations/populate_completion_time_components/a_time_is_a_positive_duration_so_a_printed_limit_on_it_is_an_interval_above_zero.py',
               'what the calculator makes of the exact minutes and the bound: an interval above zero for '
               'each time, and their ratio and its inverse'))}
