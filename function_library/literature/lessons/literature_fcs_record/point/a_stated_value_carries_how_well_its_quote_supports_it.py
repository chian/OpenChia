LESSON = {'topic': 'A stated value carries how well its quote supports it, and a constructor refuses a support it '
          'does not know',
 'use_when': 'building the operands and facts of a record whose values are quoted from a text, where the '
             'extraction says for each stated value how directly its quote states it, a later step turns '
             'that into a degree, and a record built by hand for a test must still be well formed',
 'files': ('task.py',),
 'with': ('unavailable', 'fact'),
 'seen_in': (('literature/literature_spr_record.py',
              'the plain constructors point, unavailable and fact that these wrap'),
             ('literature/literature_quote_support.py',
              'SUPPORTS and SUPPORT_DEGREE: the vocabulary checked here, and apply_support, which turns the '
              "weakest support of a criterion's fields into a degree on the sheet side"),
             ('literature/literature_fcs_extraction.py',
              'record_from_answer builds each operand and fact with the support the model gave'),
             ('literature/literature_fcs_grader.py',
              'criterion_supports keeps the supports for the sheet and judges none')),
 'leads_to': (('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               "what the support word becomes on the sheet side: the weakest among a criterion's fields "
               'lowers the degree of a supported criterion and never its status'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'what a fact holds and why silence is unknown'),
              ('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               'the titrations in solution the fcs record belongs to, each asked the same questions of '
               "regime against the paper's own constant")),
 'says': 'point, unavailable and fact of this record wrap the plain constructors of the SPR record, which '
         'already hold a support, and add its check and its refusal for an unknown fact. A stated value or '
         'fact carries one word of a fixed vocabulary: direct (the quote itself states it), implied (it '
         'states it only by implication), about_something_else (the quote is on the topic but is about '
         'another measurement or condition). point and fact check the word against that vocabulary and raise '
         'an error on any other, so a wrong word never reaches the sheet. An unavailable operand carries no '
         "support, and neither does an unknown fact: fact('unknown') accepts no support but the default or "
         "None and carries None, because there is no quote to support. The default 'direct' exists only so "
         "that a record built by hand for a test need not name it; the extraction always passes the model's "
         'own word, and for a plain choice field the word is kept beside the record in choice_support.\n'
         'Why carry it at all: how directly a quote states a value is a fact about the extraction, and what '
         'it is worth is a judgement. The record keeps the fact; the grader reads it out beside the '
         'criterion that reads the field and judges nothing; the converter lowers the degree of a supported '
         'criterion by the weakest support among the fields it read, and never changes a status.',
 'shows': 'from function_library.literature.literature_fcs_record import fact, point, unavailable\n'
          '\n'
          "print(point(20, 'nM', 'kd', ['span_kd'], support='implied')['support'])   # a quote that states "
          'it only by implication\n'
          "print(unavailable('nM', 'kd', 'not_stated_in_passage')['support'])         # nothing stated, "
          'nothing to support\n'
          "print(fact('unknown')['support'])                                          # silence carries no "
          'support\n'
          'try:\n'
          "    point(20, 'nM', 'kd', ['span_kd'], support='probably')\n"
          'except ValueError as refused:\n'
          "    print('refused:', refused)",
 'runs': 'python'}
