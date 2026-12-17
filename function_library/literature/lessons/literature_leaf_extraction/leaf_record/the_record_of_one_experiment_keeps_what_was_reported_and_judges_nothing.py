LESSON = {'topic': 'The record of one experiment keeps what the text reported, each value with its quote, its support '
          'word and, when absent, its reason; it holds no threshold and no verdict',
 'use_when': 'keeping what a model extracted from a document as the input of a grader written in code; '
             'deciding what the kept record holds, how a value that was not reported is kept apart from a '
             'measured zero, where weak backing and judgement go, and what shape lets records of many kinds '
             'be merged and graded by the same code',
 'files': ('credit.py', 'task.py'),
 'says': "leaf_record turns a checked answer into the record of its kind (the kind's record_from_answer, "
         'building the record declared in literature_<kind>_record.py) and adds the identity keys beside it; '
         "that record is the grader's input. Every kind's record has the same shape: version and "
         'experiment_type; experiment_ref, which is the kind, the source and the byte window read '
         '(kind:source:start-end); source_ref and assertion_ref; preparations, references to the sample '
         'records the result rests on; quantities, each an operand {value, unit, status, reason, '
         'measurement_keys, source_refs, origin, native_component, support}; any other operand at top level, '
         'such as a concentration series; the plain choices with choice_support beside them; facts {answer, '
         'source_refs, support}; and spans, which map each cited reference to its quote and its byte span in '
         'the whole source.\n'
         'A value the text did not give is never 0 and never left out: it is an operand with status '
         'unavailable, no value and its reason; a fact not stated is unknown; a choice not stated is None. '
         'So not reported, reported as absent and, where the quantity may be 0, measured as zero stay '
         'different things all the way up: an absent thing is a fact answered no, and in most kinds a '
         'quantity must be above 0. The preparations are left unknown, because no text states a reference to '
         'a record; the merger reads them later to tell which results are not independent of each other.\n'
         'The record judges nothing. It holds information about the experiment: values, units, counts, '
         "controls done, with the words that state them. The kind's grader holds no threshold either: where "
         'a criterion compares a number with a limit, the grader records the number (for example chi-squared '
         'over Rmax) and leaves the judgement to the sheet side, never to the record. The support word of '
         'each stated value is kept and not judged here: the converter turns it into a factor on the degree '
         'of the criterion it backs, so weaker fields are recorded and count for less instead of being '
         'dropped. The other obvious design, a record that already says whether a result is good, would fix '
         'one judgement into what was read, and the sheet could not weigh it against other evidence.\n'
         'How it meets the next piece: records are kept by content and never changed. At the page, records '
         'of the same source and kind are grouped into one grader per experiment and merged into one record '
         'of the same shape by structure alone (literature_grader_record.merged_record): the same value from '
         'several records counts once with all its spans, different values make the field unavailable as '
         'conflicting rather than picking one, and the support is the weakest. The merge works without '
         "knowing the kind only because every kind keeps this shape, so a new kind's record keeps it too.\n"
         'Plain choices (a fit model, a detector, a capture format) are kept for the reviewer. A choice '
         'carries no span once the leaf records are merged, so put what a criterion must read into a fact or '
         'a quantity with its quote; in several binding kinds a criterion does read the fit model or the '
         'assay format, and it then cites the references of the other fields it reads.\n'
         'What differs from kind to kind: the quantities and their units, which of them keep a sign, the '
         'choices, the facts, the preparation keys (SPR: analyte, immobilized partner, surface, dataset; '
         'ITC: syringe, cell, dataset; pull-down: bait, prey, dataset), and what a kind deliberately does '
         "not ask, with the reason in its record's docstring (a patch clamp record asks no raw current, "
         'which without its control cells is no effect; the HPLC and GC distribution records have no share '
         'of 0).\n'
         'Fixed numbers: the operand constructors default support to direct, and the extraction always '
         "passes the model's own word, so the default does not apply to what it makes; an unavailable "
         "operand carries the first unit of its field's vocabulary so that it keeps its shape, and with no "
         'value and status unavailable nothing turns on that unit. No decision of an Episode turns on '
         'either.',
 'seen_in': (('literature/literature_*_record.py',
              'the record each kind declares: QUANTITIES, UNITS, CHOICES, FACTS, PREPARATION_KEYS and the '
              'constructors point, unavailable and fact'),
             ('literature/literature_*_extraction.py',
              "record_from_answer: a checked answer made into the kind's record, spans placed at their "
              'offset in the source'),
             ('literature/literature_identity_extraction.py',
              "with_identity: the identity keys added beside the kind's record without changing it"),
             ('literature/literature_grader_record.py',
              'merged_record: records of one experiment merged by structure into the same shape'),
             ('literature/literature_quote_support.py',
              'apply_support: where the support word is judged, on the sheet side')),
 'shows': 'from function_library.literature import literature_spr_extraction as spr\n'
          '\n'
          "chunk = 'SPR showed that ParB binds PopZ with a KD of 20 nM.'\n"
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None,\n"
          "                 'reason': 'not_stated_in_passage', **({'unit': None} if name in spr.UNITS else "
          '{})}\n'
          '          for name in spr.field_names()}\n'
          "answer['kd'] = {'status': 'stated', 'value': 20, 'unit': 'nM', 'quote': 'a KD of 20 nM', "
          "'support': 'implied', 'reason': None}\n"
          'record = spr.record_from_answer(spr.validate_answer(answer, chunk), chunk, 1000, '
          "'spr:paper:1000-1052', 'paper', 'claim')\n"
          "print(record['quantities']['kd'])        # a point, its unit, its support word, the reference of "
          'its span\n'
          "print(record['spans']['span_kd'])        # the quote at its byte span in the whole source\n"
          "print(record['quantities']['koff'])      # not stated: unavailable with its reason, never 0\n"
          "print(record['facts']['binding_detected'], record['fit_model'])   # a fact not stated is unknown; "
          'a choice is None\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/extraction_state/one_standing_record_per_experiment_and_what_its_fields_count.py',
               'what a reading Episode does with the records it holds'),
              ('literature/lessons/literature_identity/group_leaf_records/records_of_one_experiment_are_grouped_by_what_both_state_and_merged_without_picking.py',
               'how records of one experiment are joined by their shared shape into one record of the same '
               'shape, a disagreement made unavailable and support kept at its weakest'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               "the grader that reads this record and states, for each of its kind's criteria, what the "
               'source answers, still judging no number'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               'where the support word kept on each value is judged, on the sheet side'))}
