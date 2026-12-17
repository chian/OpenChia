LESSON = {'topic': "Each kind's extraction instructions describe the method and what decides how much its result "
          'means, then forbid judging, guessing and computing; the same quote, identity and further-pass '
          "rules are added to every kind, and the text's own name is filled in",
 'use_when': 'writing the instructions a model is given to fill an extraction form, for many kinds of report '
             'or method; deciding what goes in the text of one kind, what is shared by all, and how several '
             'reading Episodes that read different kinds of text use the same instructions',
 'files': ('credit.py',),
 'says': "extraction_instructions assembles what the model reads before it fills one kind's form: the kind's "
         "own text (INSTRUCTIONS[kind]), then the reading Episode's own sentence on how its text states a "
         'value (empty for prose), then QUOTE_UNIQUENESS and IDENTITY_PARAGRAPH, which every kind gets '
         "alike, then, only when the same text was extracted before, CONTINUATION_PARAGRAPH. Every '{text}' "
         'in them is replaced by the name of what the Episode reads (chunk, table, window), which is also '
         'the key under which the model is shown the text, so every rule speaks of the thing in front of the '
         'model.\n'
         "A kind's own text follows one plan. It says what the experiment is and what it measures, and what "
         'decides how much its result means (its controls, its ranges, its replicates), so the model knows '
         'what to look for. It says that a fixed program will check the experiment from what is extracted, '
         'so the model extracts exactly the fields of the form, does not judge the experiment and adds no '
         'commentary: extraction is extraction, and judgement belongs to code above it. It gives the two '
         'answers of a field: stated, with value, unit and a short quote copied character for character, and '
         'unavailable, with a reason. It forbids guessing, inferring and writing 0 for a value not given; a '
         'no is given only when the text says so, silence being unavailable. Where the method tempts a '
         'calculation, the text names it and forbids it (a conductance from a current and a voltage, a '
         'kcat/Km from a kcat and a Km, a closure from the amounts); seven binding kinds (spr, itc, bli, fp, '
         'fret, mst, trp_quenching) forbid only guessing and inferring and do not name a calculation. It '
         'says which values belong in which of several look-alike fields, converts a unit only when the '
         'conversion is exact (all but four kinds say so), answers unavailable for a unit outside the '
         "field's list, and, when a text reports several experiments of the kind, takes the one that "
         'measures what the text is about (the binding of the proteins it is about, or the activity of its '
         'enzyme on its substrate). It ends with the meaning of the support word.\n'
         'The shared rules: every quote must occur once in the text, lengthened with neighbouring words '
         'until it does; a yes or no is stated only when the quote itself says it; look-alike characters '
         '(the micro sign and the Greek mu, a minus sign and a hyphen) are copied as written. The identity '
         'paragraph asks which experiment it is: the target molecule as the text names it as the one tested, '
         'its partner, and the identifiers, organism, residues and mutations written for this experiment. '
         'These paragraphs are one text for every kind.\n'
         "What a designer takes from this: keep the method's knowledge in one text per kind and the rules "
         "every kind has in shared paragraphs, so a shared rule is changed in one place and a kind's text "
         'changes alone. Several reading Episodes (one prose passage, one table, a document read window by '
         'window) call the same function with their own noun and, where their text states values in its own '
         'way, one sentence of their own; they keep nothing else of their own. The continuation paragraph '
         'tells the model, on a further pass over a text, what its earlier pass stated and left unstated, so '
         'the pass is not a blind repeat; the reading Episodes built here offer each text once (see the '
         'lesson on the held source and the input list), so they never show it.\n'
         'No number is fixed here beyond the examples of exact conversions the texts give.',
 'seen_in': (('literature/literature_leaf_extraction.py',
              'INSTRUCTIONS, QUOTE_UNIQUENESS, IDENTITY_PARAGRAPH and CONTINUATION_PARAGRAPH'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/task.py',
              "TEXT and READING: a table reader's own noun and sentence"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/credit.py',
              'the same instructions for a document read window by window')),
 'leads_to': (('literature/lessons/literature_leaf_extraction/representation_content/a_reading_episode_is_told_where_its_text_lies_and_one_extraction_serves_a_passage_a_table_and_a_document_read_in_order.py',
               'what each reading Episode adds of its own: its noun, its reading sentence, its input list'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'the code that holds the model to the quote rules the instructions state'),
              ('literature/lessons/literature_leaf_extraction/extraction_state/one_standing_record_per_experiment_and_what_its_fields_count.py',
               'where the fields stated and left unstated that the continuation paragraph shows come from'),
              ('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               'the instruction written for the other circumstance, where code reads every number from the '
               'bytes and the model only says where it is and what it means'))}
