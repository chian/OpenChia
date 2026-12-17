LESSON = {'topic': 'A reader whose parent has not read the text is given the relation the claim states, not a kind of '
          'experiment; its model first names every offered method the text reports a result of, from a list '
          'code builds from that relation, and code then has one form filled for each method named',
 'use_when': 'an Episode pulls structured values out of a text whose kind of experiment, instrument or '
             'report is not known beforehand, and each kind has its own form; deciding what the parent '
             "passes down (a relation, not a kind), what the reader's model chooses first, how the choice is "
             'held to the forms that exist, how many kinds one text may give, and what happens when it '
             'reports none',
 'files': ('task.py', 'credit.py', 'messages/read_from_parent.py', 'goal.py'),
 'with': ('methods_of', 'method_schema', 'method_context', 'method_call'),
 'says': 'Point. The parent has not read the text, so it cannot say which method the text reports; it passes '
         'down the relation the claim states (claim_predicate, one of a fixed vocabulary: binds, catalyzes, '
         'transports), and the reader, which reads, finds the kind out. Every go of a reader starts with a '
         'naming: the model is asked which of the methods on offer the text itself reports a result obtained '
         'with, several or none. Then, in the same go and with no further choice, the form of each method '
         'named is filled and held as its own record.\n'
         'The offer. methods_of(relation) is every method of every class of evidence that lists the '
         'relation, in registry order, each with one plain line saying what it is (literature_row_contract: '
         'CLAIM_PREDICATES_BY_CLASS, experiment_types_of_predicate, EXPERIMENT_TYPE_LINES); a relation that '
         'no class lists raises. One word may span several classes: catalyzes is borne on by rate, endpoint, '
         'product-distribution and coupling experiments, so its offer is the union of their methods and much '
         'longer than that of binds or transports. Not every class applies to every text: a class none of '
         'whose methods a text reports holds no row and gives no score, so an unknown row never enters the '
         'score as zero. The offer is a list to pick from, and naming nothing is a valid answer.\n'
         "The naming. method_request is the model request: METHOD_INSTRUCTIONS with the reader's noun filled "
         'in, and method_context (the relation, the methods with their plain lines, the text under the '
         'noun). It asks for every listed method the text itself reports a result obtained with (a measured '
         'or stated value, or how the experiment was done), each once; a method the text only mentions as '
         'background, cites from other work or proposes for later is not named; and it says that nothing is '
         'extracted now, since a later step reads the text again for each method named. method_schema makes '
         'the answer one field, methods, an array whose items can only be offered methods, so the model '
         "cannot name a method that has no form. The schema does not make the items unique: 'each once' is "
         'asked in words only, and a method named twice would have its form filled twice, with only one '
         'record of that window standing.\n'
         "The call. In the reader's task, decide always asks for the naming while its input list holds a "
         'window; the one action offered is extract, so what the model chooses is the list inside the '
         "action's arguments, never a tool or a step. action first sends a naming that does not fit its "
         'schema back to the same model for the same naming in a valid form (validity_fix.valid_answer: it '
         'repairs the shape and judges nothing of the choice), then method_call turns it into the extract '
         'call: the methods in the order named, the source, the text, the window and the fields already '
         'stated.\n'
         "The fill. extract calls the reader's credit.fill_scoring_form once for each method named, one "
         "after the other: the kind's instructions, context and form, the form's own repair of a shape that "
         'does not fit, then keep_leaf_record, which checks every quote against the text and holds the '
         "record. Filling the grader's input form is where the reader's credit starts, which is why it lives "
         "in credit.py. Code picks the form by the name given (FORMS) and, through the record's own kind, "
         'the grader; the model never picks either and never calls a grader. A naming of none is a completed '
         'go with no record. If any form is refused, the go ends invalid with the refusal as its feedback '
         'and no record references at all, not even for a method already filled, and the text is used up all '
         'the same.\n'
         'The same in every reader. The passage, table and document readers make the same naming and the '
         "same fill; only the noun differs. The table's reading sentence goes into the fill of each form and "
         'not into the naming.\n'
         'No cap is set on how many methods one text may name: a text that reports results of two methods '
         'gives two records, and the number is bounded only by the offer.\n'
         'Fixed numbers: none. The three relations are the vocabulary of the claim, not a setting.',
 'seen_in': (('literature/literature_leaf_extraction.py',
              'METHOD_INSTRUCTIONS, methods_of, method_schema, method_context, method_request and '
              'method_call'),
             ('literature/literature_row_contract.py',
              'CLAIM_PREDICATES_BY_CLASS, experiment_types_of_predicate and EXPERIMENT_TYPE_LINES: which '
              'methods a relation offers and the plain line of each'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/task.py',
              'decide asks the naming, action repairs its shape and makes the call, extract fills one form '
              'per method named and holds no record when one is refused'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/credit.py',
              'fill_scoring_form: the form of one named kind filled and held'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/read_from_parent.py',
              'the commission holds claim_predicate, a choice of the three relations, and no kind of '
              'experiment'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/goal.py',
              "the goal: name every method able to support the claim, or none, and fill each one's form"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/task.py',
              'the same naming for a table; the reading sentence passed to the fill only'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/task.py',
              'the same naming for the first unread window of a document'),
             ('model_exchange/validity_fix.py',
              'valid_answer and filled_form: the shape repairs of the naming and of each form')),
 'shows': 'from function_library.literature import literature_leaf_extraction as leaf\n'
          '\n'
          "binds = leaf.methods_of('binds')\n"
          "catalyzes = leaf.methods_of('catalyzes')\n"
          "print(binds['spr'])                       # each method comes with its plain line\n"
          'print(set(binds).isdisjoint(catalyzes), len(catalyzes) > len(binds))   # a word spanning four '
          'classes offers their union\n'
          "schema = leaf.method_schema('binds')\n"
          "print(set(schema['properties']['methods']['items']['enum']) == set(binds))   # only methods that "
          'have a form\n'
          "print(sorted(leaf.method_context('binds', 'ParB binds PopZ.', text='chunk')))\n"
          "call = leaf.method_call({'methods': ['spr', 'itc']}, 'binds', 'SPR and ITC both show it.', [], "
          '[],\n'
          "                        source_ref='paper', offset=0, limit=25, assertion_ref='annotation')\n"
          "print(call.name, call.arguments['experiment_types'])   # one extract, the methods in the order "
          'named\n'
          "print(leaf.method_call({'methods': []}, 'binds', 'No experiment here.', [], [], "
          "source_ref='paper',\n"
          '                       offset=0, limit=19, '
          "assertion_ref='annotation').arguments['experiment_types'])   # none named\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'the form filled for each method named'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'what refuses a form, and so leaves the go with no record'),
              ('literature/lessons/literature_leaf_extraction/representation_content/a_reading_episode_is_told_where_its_text_lies_and_one_extraction_serves_a_passage_a_table_and_a_document_read_in_order.py',
               'what the reader is given, how its text is read, and what differs between the three readers'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/one_go_names_the_methods_then_each_form_is_filled.py',
               "the same go seen from the reading Episode's folder"))}
