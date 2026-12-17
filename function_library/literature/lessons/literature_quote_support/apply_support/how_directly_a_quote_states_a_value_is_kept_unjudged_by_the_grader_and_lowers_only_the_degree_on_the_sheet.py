LESSON = {'topic': 'How directly a quote states a value is kept as a word beside each criterion by the grader, '
          'unjudged, and on the sheet side the weakest word among the fields a criterion reads lowers the '
          'degree of a supported criterion and never its status; kinds differ in where that factor is '
          'applied (to the combined criterion or to each of its checks)',
 'use_when': 'values are taken from quoted text and each carries how directly its quote states it; a grader '
             'must pass that on for each of its checks without judging it, and a later scoring step must '
             'give a thinly quoted finding less weight without throwing it away or turning it into a '
             'conflict; or choosing whether a weak quote lowers each check on its own or the combined '
             'criterion as a whole',
 'files': ('task.py', 'credit.py'),
 'with': ('criterion_supports', 'field_support'),
 'seen_in': (('literature/literature_quote_support.py',
              'the three words and SUPPORT_DEGREE with the reason of each value beside it; field_support '
              'finds the word of one field by the shape of its path, criterion_supports gathers them for '
              'each criterion, apply_support turns them into a degree'),
             ('literature/literature_*_grader.py',
              "every grader of every kind keeps native['support'] = criterion_supports(record, "
              '<KIND>_CRITERIA) beside its native values, commented that it is kept for the sheet and the '
              'grader does not judge it'),
             ('literature/literature_*_criteria.py',
              "each criterion's 'reads' names the fields it takes ('quantities.<name>', 'facts.<name>', a "
              'series such as concentration_series, or a plain choice such as fit_model): the support a '
              'criterion carries is drawn from these and from no others'),
             ('literature/literature_spr_record.py',
              'point and fact carry the word on each stated value and fact; an unavailable operand and an '
              'unknown or not_applicable fact carry None'),
             ('literature/literature_alpha_record.py',
              'the word of a plain choice field is kept beside the record in choice_support'),
             ('literature/literature_bli_converter.py',
              'the plain form, applied once to the combined sheet criterion: the smallest member degree, '
              'then apply_support with the words of every member that is not not_applicable (64 kinds are '
              'built so)'),
             ('literature/literature_dsf_converter.py',
              'the adjustment, applied to each member before the members combine; then the smallest member '
              'degree is taken. The same in auc, bret, cetsa, colocalization, coupling_oxygen_product, '
              'dialysis, emsa, endpoint_colorimetric, endpoint_time_course_completion, pla, proximity, '
              'pulldown, sec, spa, split_reporter, transport_planar_bilayer and y2h'),
             ('literature/literature_alpha_converter.py',
              '_variance_supports: variance_correspondence too is lowered, by the words of the spread, of '
              'the spread kind and, for a standard deviation, of the replicate count; elisa, fcs and '
              'radioligand do the same (in radioligand a variance resting on a standard deviation already '
              'carries the degree of the replicates criterion, and the quote factor multiplies it); auc, '
              'bret, cetsa, dialysis, dsf, emsa, sec, spa and split_reporter take the words of the spread '
              'and the replicate count only. Every other kind that sets variance_correspondence sets it '
              'supported with no quote factor; colocalization, pla, proximity, pulldown, y2h and zymogram '
              'set none'),
             ('literature/literature_row_contract.py',
              "SUPPORT_CLASSES and SUPPORT_FACTORS are SUPPORTS and SUPPORT_DEGREE under the contract's "
              'names; its header says the degree and the quote factor are applied once, in the converter, '
              'and never again by a merger or the main sheet'),
             ('literature/literature_direction.py',
              "_effect_support: the same words price the result's own magnitude, from the field that fixed "
              'its direction (direction_field_support; the weakest word where several fields did, as '
              'EFFECT_SUPPORT_FIELD in the row contract declares), apart from the criteria'),
             ('literature/literature_resolution.py',
              'criterion_resolution and criterion_resolved read the lowered degree: it lowers the weight of '
              'the row in the score and what the criterion counts toward credit')),
 'says': 'How directly a quote states a value is a fact about the extraction; what that is worth is a '
         'judgement made on the scoring side. So the fact is recorded, carried unjudged through the grader '
         'beside each criterion that reads the field, and judged once, in the converter, where the weakest '
         'word among those fields lowers the degree of a supported criterion. It never changes a status: a '
         'thinly quoted value is still stated, so supported stays supported, conflicting stays conflicting, '
         'unknown stays unknown, and nothing is thrown away.\n'
         'The words. Each stated value, fact and plain choice carries one of three: direct (the quote itself '
         'states it), implied (it states it only by implication: a reader would probably accept it, but the '
         'source does not say it in so many words) and about_something_else (the quote is on the topic but '
         'is really about another measurement or condition, so the value is more likely borrowed than '
         'reported). A field that was not stated carries none.\n'
         "The grader's half, the same in every kind. criterion_supports(record, criteria) gives, for each "
         "criterion, the words of the fields its declared 'reads' names, in that order. field_support finds "
         "one word by the shape of the path: 'quantities.x' and 'facts.x' from that operand or fact; a name "
         "with no dot that is a dict of the record (a series) from that dict's own word; any other name from "
         "record['choice_support']. A field with no word is left out, so a criterion whose fields were all "
         'unstated has an empty list, which the sheet reads as no doubt. A path naming a quantity or fact '
         'the record does not hold raises a KeyError, so a criterion that declares a field its record lacks '
         'is refused loudly; a choice name missing from choice_support is read as unstated. The grader drops '
         "no criterion for a thin quote and decides nothing about it: the words travel as native['support'], "
         'beside the facts.\n'
         "The sheet's half. apply_support(verdict, supports) takes the factor of the weakest word (an empty "
         'list gives 1.0). A verdict that is not supported, or a factor of 1.0, comes back as it was, with '
         'no degree added; otherwise the degree becomes the factor where there was none, and the product '
         'with the old degree where there was one, so a measured degree and a weak quote both lower the '
         'result. A word outside the three raises a KeyError. The words of a member whose status is '
         "not_applicable are never taken. The factor is applied once: the merger of a row and the claim's "
         'sheet read the degree and do not apply it again.\n'
         'The adjustment: where the factor is applied. In 64 kinds (bli is the plain one) the members of a '
         'sheet criterion combine first (the smallest member degree) and apply_support then takes the '
         "weakest word among all those members' fields: one factor for the whole criterion. In 18 kinds (dsf "
         'and the others listed under seen_in) apply_support is applied to each member with its own words, '
         'and the smallest of the lowered member degrees is taken. The two give the same number when the '
         'weak quote and the low measured degree sit on the same member, or when no member has a measured '
         'degree; they differ when they sit on different members. Two members, one with a measured degree of '
         '0.5 and all its quotes direct, the other with no degree and an implied quote: on the whole '
         'criterion the result is 0.5 x 0.7 = 0.35; member by member it is min(0.5, 0.7) = 0.5. Applied to '
         'the whole, a thin quote anywhere in the criterion compounds with the weakest measurement anywhere '
         'in it; applied member by member, a thin quote lowers only the check whose fields it backs. A '
         "designer copies the one that matches how far one check's quote should speak for the others.\n"
         'A second adjustment: in 13 kinds the variance an effect carries is itself a quoted value, so '
         'variance_correspondence is passed through apply_support with the words of the spread and, for a '
         'standard deviation, of the replicate count (in four kinds also of the spread kind); elsewhere, '
         'where it is set, it is supported with no factor.\n'
         'Fixed numbers: 1.0, 0.7 and 0.3 are settings of the automatic scoring, each marked EXPERT_REVIEW '
         'with its reason beside it; they set how much a quote that only implies, or is about something '
         'else, costs. No decision of an Episode turns on them.',
 'shows': 'from function_library.literature.literature_quote_support import apply_support, '
          'criterion_supports\n'
          '\n'
          "record = {'quantities': {'kd': {'support': 'implied'}, 'dose': {'support': None}},\n"
          "          'facts': {'bound': {'support': 'direct'}},\n"
          "          'choice_support': {'spread_kind': 'about_something_else', 'fit_model': None}}\n"
          "criteria = [{'id': 'effect', 'reads': ('quantities.kd', 'facts.bound', 'quantities.dose', "
          "'spread_kind', 'fit_model')}]\n"
          "assert criterion_supports(record, criteria) == {'effect': ['implied', 'direct', "
          "'about_something_else']}\n"
          '\n'
          "criterion = {'status': 'supported', 'support_refs': ['span_1']}\n"
          "assert apply_support(criterion, ['direct', 'direct']) == criterion\n"
          "assert apply_support(criterion, ['direct', 'implied'])['degree'] == 0.7\n"
          "assert apply_support({'status': 'conflicting', 'support_refs': []}, "
          "['about_something_else'])['status'] == 'conflicting'\n"
          "assert 'degree' not in apply_support({'status': 'unknown', 'support_refs': []}, "
          "['about_something_else'])\n"
          '\n'
          '# two members: one measured at 0.5 with direct quotes, one with no degree and an implied quote\n'
          "measured, thin = {**criterion, 'degree': 0.5}, criterion\n"
          "whole = apply_support({**criterion, 'degree': 0.5}, ['direct', 'implied'])['degree']\n"
          "each = min(apply_support(measured, ['direct'])['degree'], apply_support(thin, "
          "['implied'])['degree'])\n"
          'assert abs(whole - 0.35) < 1e-9 and each == 0.5\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the grader pattern this is one part of: the grader records facts, the sheet side judges '
               'them'),
              ('literature/lessons/literature_fcs_record/point/a_stated_value_carries_how_well_its_quote_supports_it.py',
               'where the word is first put on each stated value and fact, and refused when it is not one of '
               'the three'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               'the converter step in which the factor is applied, and how the members of a sheet criterion '
               'combine'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'the other use of the same words: the support of the field that fixed the direction '
               "multiplies the result's magnitude"),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'what the lowered degree does to the weight of a row and to credit'))}
