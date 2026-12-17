LESSON = {'topic': "The form a model fills for one kind of experiment is derived field by field from that kind's "
          'grader input form, with no free text and no second schema',
 'use_when': 'a model pulls structured values out of documents for code that grades them, and there are many '
             'kinds of thing to pull (one per method, instrument or report type); deciding what the '
             'extraction form holds, where it comes from, and how a new kind is added without the extractor '
             'and the grader drifting apart',
 'files': ('credit.py',),
 'says': "For each kind of experiment the answer the model fills is generated from the kind's own record "
         'declarations: its quantities with their unit vocabularies, its plain choices with theirs, and its '
         "yes or no facts. Each kind's extraction module (literature_<kind>_extraction.py: field_names, "
         'answer_schema and the per-field MEANING) builds one object per field the record names, in the '
         "record's own order, and this function adds the identity block that says which experiment the text "
         'reports. So the extraction asks exactly what the grader reads and nothing else, and there is no '
         'second schema to keep in step by hand: change the record and the form changes with it.\n'
         'Every field object has the same parts. status is stated or unavailable. value is typed by the '
         'field: a number, a whole number for a count, a list of numbers for a series, or one word of the '
         "field's vocabulary for a choice or a fact. unit is one of the field's units, where the field has a "
         'unit. quote is the exact words of the text. support is one of direct, implied or '
         'about_something_else. reason is one of not_stated_in_passage, unit_not_in_vocabulary or '
         'ambiguous_or_conflicting_in_passage. Every part is required and no other key is allowed, so the '
         'answer can be validated whole. No field holds free text: everything the model fills is a '
         "controlled feature, a number, a word of a fixed list, or a copy of the source's own words. The "
         'words a fact may be answered with leave out unknown and not_applicable: unknown is what '
         "unavailable already says, and not_applicable is a judgement of the grader's question, never "
         'something a text states.\n'
         'Each field carries a description, shown to the model with the schema, that says what the value is '
         'and, as often, what it is not and which neighbouring field it belongs in instead: the fitted '
         'stoichiometry is not the expected one, a share given after the control was taken away is the net '
         "conversion, a current in pA is none of the patch clamp's three effect fields. The descriptions are "
         "where a kind's knowledge of its method goes; they are written for that method and are the main "
         'thing that differs from kind to kind.\n'
         'Why it is built so: the extractor is tied to the grader so that it extracts exactly the '
         "information that fills the grader's input. Extraction is purely extraction: it judges nothing, and "
         'what it brings is judged afterwards by whether it is what was asked of it, which is literal here '
         "because what was asked is the grader's own field list. The other obvious design, one general "
         "extraction form with a converter into each grader's input, is a second schema kept in step with "
         'the first by hand; this design has none.\n'
         'Adding a kind means writing its record and deriving its extraction from it in the same shape, '
         "putting the extraction in FORMS and its instructions in INSTRUCTIONS under the kind's name, and "
         'listing the name in the row contract with its class and the plain line the model is shown when it '
         'names the methods a text reports. Code picks the form by the name the model gave when it named the '
         'methods the text reports; the model never picks a form and never calls a grader. The filled answer '
         'then goes to keep_leaf_record, which checks it against the text, and to leaf_record, which makes '
         "the kind's record from it.\n"
         'Fixed numbers: a quote must have at least one character, a guard so that an empty string is never '
         'a quote; the three reasons and the three support words are the same fixed vocabularies for every '
         "kind (the identity block's reasons come from the row contract and are two: not stated, and "
         'ambiguous or conflicting). No decision of an Episode turns on them.',
 'seen_in': (('literature/literature_*_extraction.py',
              "field_names, answer_schema and MEANING: one object per field of the kind's record"),
             ('literature/literature_spr_extraction.py',
              'a kind to read first; its docstring says how the form and the grader are linked'),
             ('literature/literature_identity_extraction.py',
              "answer_schema_with_identity: the identity block added beside every kind's form"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/credit.py',
              'fill_scoring_form: the form filled for each method named')),
 'leads_to': (('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'what is checked of a filled form before it is held'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               "what the filled form becomes: the grader's input"),
              ('literature/lessons/literature_identity_extraction/validate_identity_answer/which_experiment_a_passage_describes_is_asked_as_written_and_quoted_and_code_assigns_identity.py',
               "the identity block added beside every kind's form, and what it asks and refuses"),
              ('literature/lessons/literature_leaf_extraction/method_request/the_reader_first_names_the_methods_its_text_reports_and_code_then_fills_one_form_for_each.py',
               "how code knows which kind's form to fill: the model first names the methods its text "
               'reports'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/the_form_filled_is_the_graders_input_checked_by_code.py',
               'the same form seen from the reading Episode that fills it, where the fill sits in its '
               "credit.py and grading is the parent's next go"))}
