LESSON = {'topic': 'The criteria file of a kind: the one readable declaration of every question its grader asks, what '
          'each reads, its rule in words and every status it can give',
 'use_when': 'writing quality checks that experts who do not read code must be able to read and correct, and '
             'keeping the code that answers the checks from drifting away from what the checks are said to '
             'be',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_*_criteria.py', 'the same declaration for every kind'),
             ('literature/literature_*_grader.py',
              "one evaluating function per entry, in the declaration's order")),
 'says': 'Every kind of experiment has a criteria file, literature_<kind>_criteria.py; this one, for '
         'isothermal titration calorimetry, shows it plainly, and every kind has the same. It holds one '
         "tuple with an entry per criterion: id (its name, and its key in the grader's answer), question "
         '(the plain question it answers), reads (the record fields it reads: quantities.<name>, '
         'facts.<name> or a plain choice), rule (the rule in one or two sentences an expert can check), '
         'thresholds (the names of the constants the rule uses) and returns (every status, reason code and '
         'case it can give; a status listed as never cannot occur). It is the single source of what the '
         'grader asks: the grader evaluates exactly these entries, one function each in the same order, and '
         'gives no status and reason the declaration does not list. The point is that the criteria, and the '
         'numbers they turn on, sit in their own part of the code, where people can read them and correct '
         'them with experts. The returns show where each judgement lies: a reason ending in '
         '_recorded_for_the_sheet means the number is handed to the converter, which judges it, and its '
         "status is 'unknown' because the grader does not judge it. Any other 'unknown' means the record "
         "does not say, so missing information is never read as met and never as unmet; 'conflicting' means "
         'the record shows the standard is not met. The reads list does work too: the quote support of '
         'exactly those fields is what the sheet side uses later to lower a supported verdict, so a field a '
         'criterion depends on and does not list goes unseen. The only constants a criteria file may hold '
         'are physical constants and exact unit conversions marked FIXED_BY_DEFINITION (here the gas '
         'constant, kcal to kJ, 0 C in kelvin), and many kinds hold none; every value that judges lives in '
         'the converter, so nothing here is a setting anyone would tune. What differs from kind to kind is '
         "the list of questions, drawn from that method's own controls, calibration, regime of measurement "
         'and replicates; the form of the declaration does not differ.',
 'shows': 'from function_library.literature.literature_itc_criteria import ITC_CRITERIA\n'
          'from function_library.literature.literature_itc_grader import grade_itc\n'
          'from function_library.literature.literature_itc_record import FACTS, QUANTITIES, UNITS, fact, '
          'point, unavailable\n'
          '\n'
          '# A record that states only an injection count and that the replicate titrations were not '
          'independent.\n'
          "record = {'experiment_ref': 'e1', 'source_ref': 's1', 'assertion_ref': 'a1',\n"
          "          'preparations': {'syringe_preparation_ref': None, 'cell_preparation_ref': None, "
          "'dataset_ref': None},\n"
          "          'quantities': {n: unavailable(UNITS[n][0], n, 'not_stated_in_passage') for n in "
          'QUANTITIES},\n'
          "          'facts': {n: fact('unknown') for n in FACTS},\n"
          "          'spread_kind': None, 'fit_model': None, 'titration_mode': None,\n"
          "          'choice_support': {'spread_kind': None, 'fit_model': None, 'titration_mode': None}}\n"
          "record['quantities']['injection_count'] = point(12, 'count', 'injection_count', ['span_1'])\n"
          "record['facts']['independent_titrations'] = fact('no', ['span_2'])\n"
          'graded = grade_itc(record)\n'
          "declared = {c['id']: {(status, reason) for status, reason, _ in c['returns']} for c in "
          'ITC_CRITERIA}\n'
          "assert list(graded['criteria']) == [c['id'] for c in ITC_CRITERIA]\n"
          "assert all((v['status'], graded['reasons'][k]) in declared[k] for k, v in "
          "graded['criteria'].items())\n"
          '# the count is recorded for the sheet, not judged; the stated no is conflicting; silence is '
          'unknown\n'
          "assert graded['reasons']['injections_sufficient'] == 'injection_count_recorded_for_the_sheet'\n"
          "assert graded['native']['injection_count'] == 12\n"
          "assert graded['criteria']['replicate_titrations_independent'] == {'status': 'conflicting', "
          "'support_refs': ['span_2']}\n"
          "assert graded['criteria']['buffer_matching'] == {'status': 'unknown', 'support_refs': []}",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the grader that evaluates exactly these entries, one function each in the same order, and '
               'records a number for the sheet instead of judging it'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               "where a reason ending in _recorded_for_the_sheet is judged: the converter's researched "
               'values, made gradual, which this file leaves out'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               "what the 'reads' list does later: the quote support of exactly those fields lowers a "
               'supported verdict on the sheet'))}
