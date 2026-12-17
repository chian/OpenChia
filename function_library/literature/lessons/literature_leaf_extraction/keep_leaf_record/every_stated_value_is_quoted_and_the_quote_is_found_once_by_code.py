LESSON = {'topic': 'Before a filled form is held, code checks every stated value against the text: its quote must '
          'occur there exactly once, and a form that fails is refused loudly, naming the field',
 'use_when': 'a model fills a form from a document and each value must be traceable to the words that state '
             "it; deciding what is checked by code before a model's answer is kept, what a refusal does, and "
             'what is kept rather than refused when the backing is weak',
 'files': ('credit.py', 'task.py'),
 'says': "keep_leaf_record holds a filled form only after the kind's validate_answer and the identity "
         "block's check have passed on the very text the model read. The kind's check "
         '(literature_<kind>_extraction.py: validate_answer, quote_span, ExtractionRefused) is the same for '
         'every kind: the answer must fit its schema; a stated field carries its value, its unit where the '
         'field has one, a quote and a support word, and no reason; an unavailable field carries a reason '
         'and nothing else; and every stated quote must occur in the text exactly once. The model never '
         'gives a position: code finds the quote and counts its span in UTF-8 bytes, and the record keeps '
         'that span at its place in the whole source, so every value can be found again in the document it '
         'came from.\n'
         "Anything wrong raises the kind's ExtractionRefused, or IdentityRefused for the identity block, "
         'with the field and the fault in its text '
         '(kd:quote_occurs_more_than_once:make_the_quote_longer_so_it_occurs_once). A quote that is not in '
         'the text is refused. A quote that occurs twice points to two places, so it is refused, and the '
         'instructions tell the model to lengthen it with the neighbouring words until it points to one. '
         'These are checks of what was written, done by code on the same go; they judge nothing of the '
         'experiment.\n'
         'What is kept and what is refused differ on purpose. A value whose quote only implies it, or is '
         'really about another measurement, is not refused: it is kept with that support word, and the sheet '
         'side counts what it supports for less, because weaker fields are recorded and counted for less in '
         'the score rather than dropped. Only a form that breaks the rules of the form is refused. In the '
         'reading Episodes a form that does not fit its schema is first sent back to the same model, shown '
         "every answer it gave so far and what is invalid, until the shape fits (the form's own repair, with "
         'no count); a content fault such as a missing quote ends the go as invalid with the refusal as its '
         'feedback, and that text gives no record, not even for another method named in it.\n'
         'Beyond the shared rules each kind adds only the bounds its quantities have by definition. As a '
         'rule a stated number must be above 0, and a thing the text reports as absent is a yes or no fact '
         'answered no rather than a 0; a kind sets the bound otherwise where its quantity says so: signed '
         'quantities (a voltage, an enthalpy, an entropy) keep their sign, a temperature need only lie above '
         "absolute zero, a count of puncta or a band's share may be 0, a correlation lies in its range. A "
         'share of a whole may not exceed the whole (1 as a fraction, 100 as a percent), and a series may '
         'not be empty.\n'
         'Fixed numbers: the refusal names the first schema error, in path order, and keeps 200 characters '
         'of its message, which is how much of a failure the feedback carries; 0, 273.15 for the kelvin '
         'offset and the whole of a share are definitions. None of them takes a decision from an Episode.',
 'seen_in': (('literature/literature_*_extraction.py',
              'validate_answer, quote_span and ExtractionRefused: the same rules in every kind, with the '
              "kind's own bounds"),
             ('literature/literature_identity_extraction.py',
              'validate_identity_answer: the same quote rule for the identity block'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/task.py',
              'extract: a refusal ends the go as invalid with no record')),
 'shows': 'from function_library.literature import literature_spr_extraction as spr\n'
          '\n'
          "chunk = 'SPR showed that ParB binds PopZ with a KD of 20 nM. The KD of the mutant was not "
          "measured.'\n"
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None,\n"
          "                 'reason': 'not_stated_in_passage', **({'unit': None} if name in spr.UNITS else "
          '{})}\n'
          '          for name in spr.field_names()}\n'
          "answer['kd'] = {'status': 'stated', 'value': 20, 'unit': 'nM', 'quote': 'a KD of 20 nM', "
          "'support': 'direct', 'reason': None}\n"
          'spr.validate_answer(answer, chunk)                 # the quote occurs once: accepted\n'
          "print(spr.quote_span(chunk, 'a KD of 20 nM'))      # its byte span, found by code\n"
          '\n'
          "answer['kd']['quote'] = 'KD'                       # occurs twice in the passage\n"
          'try:\n'
          '    spr.validate_answer(answer, chunk)\n'
          'except spr.ExtractionRefused as refusal:\n'
          '    print(refusal)                                 # '
          'kd:quote_occurs_more_than_once:make_the_quote_longer_so_it_occurs_once\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'what is made of a form that passes'),
              ('literature/lessons/literature_identity_extraction/validate_identity_answer/which_experiment_a_passage_describes_is_asked_as_written_and_quoted_and_code_assigns_identity.py',
               'the same quote check made of the identity block, with the further rules a name and a number '
               'must meet there'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               'what becomes of a value kept with a weak support word instead of being refused: the sheet '
               'side lowers the degree of the check it backs'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'the whole chain a checked form starts: from the leaf that holds it, through the page that '
               "groups and grades its records, to the claim's score"))}
