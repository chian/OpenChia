LESSON = {'topic': 'Which result a check weighs on: a check whose failure can only lose a signal weighs on a negative '
          "result and never on a positive one, a paper's stated negative is not counted again as a failed "
          'check, a check that only leaves a cause open is unknown and never conflicting, and one route that '
          'worked is enough while a stated failure of another still counts; with the kinds where each of '
          'these was or was not adjusted',
 'use_when': 'deciding what a quality check of a seen or not seen result says for a result that was seen and '
             'for one that was not (a short capture, a positive control that failed, an inhibitor that '
             'changed nothing, a native host, one orientation of two), so that a check that cannot have made '
             'a signal does not lower one, an experiment that honestly reports nothing is not marked down as '
             'a poor experiment, and only what the paper shows against the claim counts as evidence against '
             'it',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_pulldown_converter.py',
              "the plainest case: _judge_incubation and _judge_positive_control read native['interaction'] "
              'before they judge, with the reason in their docstrings (a too-short capture or a failed blot '
              'can only lose a prey, never invent a band); _judge_wash never conflicting and with no upper '
              "limit; the docstring's open question that a very stringent wash can strip a weak complex from "
              'a negative'),
             ('literature/literature_pulldown_grader.py',
              '_positive_control and _incubation hand the stated yes or no and the time to the sheet, '
              'because what they weigh on depends on the result; _direct_interaction supported or unknown, '
              'never conflicting; _prey_in_eluate by the shared rule, so a stated no is conflicting'),
             ('literature/literature_pulldown_criteria.py',
              'the rules of positive_control, incubation and direct_interaction (the claim accepts '
              'association in a complex)'),
             ('literature/literature_y2h_converter.py',
              '_judge_positive_control, the same asymmetric reading; _judge_fold and _judge_growth_titre not '
              'applicable for a stated negative; _judge_one_of_two (ONE_OF_TWO_SHARE 0.5, never '
              'conflicting); _judge_bait_alone_three_at never conflicting'),
             ('literature/literature_y2h_grader.py',
              '_interaction_observed not applicable for a stated no '
              '(negative_statement_carried_by_the_direction); _fact_no_recorded hands a stated no of the '
              'positive control, the reciprocal orientation and the second reporter to the sheet instead of '
              'conflicting: where one fact fully decides (the bait or prey alone, the unrelated partner, '
              'non-selective growth, expression) a stated no conflicts, and where it only weakens the result '
              'it is recorded for the sheet'),
             ('literature/literature_y2h_criteria.py',
              'the rule of interaction_observed, which says a stated no counted as a failed check would '
              'count the statement twice'),
             ('literature/literature_proximity_grader.py',
              '_proximity_observed supported for a stated yes and a stated no; _enrichment_magnitude and '
              '_enrichment_significance not applicable with candidate_stated_not_enriched; a statistical '
              'test, an expression check or independence stated no conflicting before any number is read'),
             ('literature/literature_proximity_criteria.py',
              'the rule of proximity_observed: it asks whether the result is stated, not whether it is '
              'positive'),
             ('literature/literature_proximity_converter.py',
              'drops the not applicable fold and rate, so a stated negative is judged by its other questions '
              'and never by its fold or rate'),
             ('literature/literature_zymogram_grader.py',
              'the result fact activity_band_detected is no criterion; _inhibitor_sensitivity: a band the '
              'inhibitor did not change is unknown, never conflicting; _band_assignment: either route stated '
              'yes is enough, a stated no fails even beside a yes; _stain_positive_control by the one-fact '
              'rule'),
             ('literature/literature_zymogram_criteria.py',
              "the docstring's statement that the result is not a criterion; the rule of "
              "inhibitor_sensitivity (the inhibitor may not be of that enzyme's class)"),
             ('literature/literature_zymogram_converter.py',
              "the docstring's account of the unknown weight: an unstated positive control matters only for "
              'an absent band and is benign for a band that is seen; and what is not judged: the amount of '
              "protein loaded and the development time, which bound only the stain's sensitivity, which only "
              'a negative needs'),
             ('literature/literature_colocalization_grader.py',
              '_directness: a stated no on the binding-region mutant or on following the moved partner '
              'conflicts, one stated yes is enough, and otherwise a heterologous host or purified proteins '
              'is supported and a native host or nothing stated is unknown, never conflicting; '
              '_specificity_control: one stated control is enough, any stated no conflicts; '
              '_colocalization_observed by the shared rule'),
             ('literature/literature_colocalization_criteria.py',
              'the rules of directness and specificity_control'),
             ('literature/literature_colocalization_converter.py',
              '_judge_readout reads no result, so a stated negative whose numbers sit at their zero ends is '
              'conflicting there too'),
             ('literature/literature_pla_grader.py',
              '_specificity_control: a stated no conflicts before any number, and once both counts are '
              'stated a stated yes is not read; _positive_control and _proximity_observed by the one-fact '
              'rule'),
             ('literature/literature_pla_criteria.py',
              'the rules of specificity_control and positive_control'),
             ('literature/literature_pla_converter.py', '_judge_enrichment reads no result'),
             ('literature/literature_bret_grader.py',
              '_bystander_test: either of two direct tests stated yes is enough, a stated no conflicts; '
              '_interaction_observed by the one-fact rule'),
             ('literature/literature_bret_criteria.py',
              'the rule of bystander_test; saturation and competition not applicable when their fact is '
              'unstated and the stated format is another kind of run'),
             ('literature/literature_bret_converter.py',
              'short titration series and a high tracer give a lower degree, never conflicting'),
             ('literature/literature_split_reporter_grader.py',
              '_negative_control_ratio: expression stated not comparable conflicts before the ratio is read; '
              '_fusion_orientations never conflicting for a short count; _positive_control and '
              '_interaction_observed by the one-fact rule'),
             ('literature/literature_split_reporter_criteria.py',
              'the rules of negative_control_ratio, fusion_orientations and positive_control'),
             ('literature/literature_split_reporter_converter.py',
              '_judge_orientations min(1, n / 2) and the concentration count, both never conflicting'),
             ('literature/literature_resolution.py',
              "row_weight: the weight of a result is the mean of its criteria's resolutions, and a "
              'conflicting criterion counts 0')),
 'says': 'A quality check weighs only on the results its failure could have produced. A check whose failure '
         'can only lose a signal (a capture too short for a slow complex, a positive control that did not '
         'work, an inhibitor that changed nothing) says something about a signal that was not seen and '
         'nothing against one that was, so it weighs on a negative result and never on a positive one. The '
         'checks against a false positive (the negative control, the wash, the fold over the control, the '
         "controls for a part acting alone) weigh on both. And the paper's own stated negative is its "
         'result, not a failed check: it is counted once, as the direction.\n'
         'The plain case, the pull-down. The grader cannot know what a positive control or an incubation '
         'weighs on without the result, so it records the stated yes or no of the positive control and the '
         "time of the incubation for the sheet (reasons ending in _recorded_for_the_sheet). The converter's "
         "two judges read native['interaction'] first. Prey detected: the incubation is full agreement at "
         'any time and the positive control is supported whatever it said, because a short capture or a '
         'failed blot cannot invent a band. Prey not detected or not stated: the incubation is linear in the '
         'log of the time, full at 30 minutes and 0 at 5 (association times of unknown complexes span '
         'decades), never conflicting, since a short capture weakens a negative and shows nothing against an '
         'interaction; the positive control yes is supported and a stated no is conflicting, because the '
         'paper itself then shows its negative is uninterpretable. The two-hybrid reads its failed positive '
         "control the same way: the pair's own growth stands when it is stated to interact, and otherwise "
         'the system did not work. The other obvious design, one verdict for the setting whatever the '
         'result, would lower a seen signal for a check that cannot have made it. Adjusted the other way: '
         'the proximity ligation, split reporter and zymogram graders read their positive control by the '
         'one-fact rule, so a stated failure conflicts even beside a seen signal, though the zymogram '
         "converter's own account of its weights says an unstated positive control matters only for an "
         'absent band. BRET, co-localization and proximity labelling ask no positive control at all. A third '
         'way to handle a setting that bounds only a negative is not to ask it: the zymogram judges neither '
         'the amount of protein loaded nor the development time, and its record has no field for them, '
         "because they bound only the stain's sensitivity and are stated too variously for one researched "
         'value.\n'
         'A stated negative counted once. Three designs keep an honest negative from also scoring as a poor '
         "experiment. The two-hybrid's question on the result is not applicable for a stated no "
         '(negative_statement_carried_by_the_direction), and its fold and titre judges are not applicable '
         'for it too; its criteria file gives the reason: a conflicting answer would count the statement '
         "twice, once as the direction and once as a failed quality criterion. Proximity labelling's "
         'question asks whether the result is stated, so yes and no are both supported, and its fold and '
         'rate are not applicable for a candidate stated not enriched (candidate_stated_not_enriched): a '
         "well-run experiment that finds no proximity is not penalised for its result. The zymogram's result "
         'fact is no criterion at all. In the pull-down, proximity ligation, co-localization, BRET and split '
         'reporter graders the question on the result follows the shared rule, so a stated no is '
         "conflicting; since a result's weight is the mean of its criteria's resolutions with a conflicting "
         'one at 0, a stated negative of those kinds opposes the claim and also lowers its own weight, and '
         'their fold or readout judges read no result either.\n'
         'What only leaves a cause open is unknown, or a lower degree, and never conflicting; only what the '
         'paper shows against is conflicting. Co-localization: a native host, where a third protein could '
         'bridge the two, is unknown, not a failure; a heterologous host or purified proteins is supported, '
         'since no native bridge exists there. Zymogram: an inhibitor that left the band unchanged is '
         "unknown, because it may not be of that enzyme's class. Pull-down: direct interaction is supported "
         'when shown and otherwise unknown, because the claim accepts association in a complex; a gentle '
         'wash is degree 0 and not conflicting, since a deliberate low-salt or detergent-free wash shows '
         'nothing against the interaction and the negative control washed the same way is what shows a '
         'sticky prey (no judge penalises a wash that is too harsh: no upper limit was researched). '
         'Two-hybrid: an interaction seen in one orientation of two, or on one reporter of two, is supported '
         'at 0.5, the observed fraction of the tests that confirm, since many true pairs work in one '
         'orientation; a bait-alone test at more 3-AT than the scoring gets the scoring concentration over '
         "the test's, never conflicting. Split reporter: the orientations that gave a signal count min(1, n "
         "/ 2), a stated 'only one' is one, the number tested is used only when neither is stated, never "
         'conflicting; a concentration series of two points or fewer is degree 0 but supported, and three or '
         'four get a part. BRET: a short titration or a tracer far above its KD lowers the degree and never '
         'conflicts. A low count of replicates is never conflicting anywhere in the family; a stated no on '
         'their independence is.\n'
         "One route is enough, but a stated failure of another still counts. Co-localization's specificity "
         "(an unrelated protein not recruited, or the site lost without the partner), the zymogram's band "
         'assignment (the band missing where the gene is missing, or the band identified by another '
         "measurement) and BRET's direct test of random collision (a fit that prefers the hyperbola, or a "
         'ratio constant as expression changes) are each supported by one stated yes, with the other '
         'unknown, and conflicting on any stated no: a failure the paper states is not outweighed by a route '
         "that worked. Co-localization's directness is built the same way (a binding-region mutant that no "
         'longer co-localizes, or a protein that follows its moved partner), with the system as a further '
         "route when neither is stated. Order between a stated fact and a number: the proximity ligation's "
         'specificity control conflicts on a stated no before any count is read, and once the test and '
         'knockdown counts are both stated a stated yes is not read and the sheet judges the counts; the '
         "split reporter's ratio over a negative pair conflicts first when the paper states the fusions' "
         'expression was not comparable, since the ratio could then come from expression alone.\n'
         'A designer writing the checks of any seen or not seen result asks of each: could its failure have '
         'made the signal, or only hidden it; does it answer the claim or only leave a cause open; and is '
         "the paper's own negative counted anywhere but in the direction. The numbers here (30 and 5 "
         'minutes, 0.5, 2 orientations) are settings inside scoring code that trade how strictly one check '
         'is read; no choice of an Episode turns on them.',
 'shows': 'import importlib\n'
          '\n'
          'def graded(kind, **facts):\n'
          '    # a record with nothing stated, made the way the reading side makes one, then the facts '
          'named\n'
          "    X = importlib.import_module('function_library.literature.literature_' + kind + "
          "'_extraction')\n"
          "    R = importlib.import_module('function_library.literature.literature_' + kind + '_record')\n"
          "    grade = getattr(importlib.import_module('function_library.literature.literature_' + kind + "
          "'_grader'), 'grade_' + kind)\n"
          "    answer = {n: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, "
          "'reason': 'not_stated_in_passage', **({'unit': None} if n in X.UNITS else {})} for n in "
          'X.field_names()}\n'
          "    record = X.record_from_answer(answer, 'no text', 0, 'e', 's', 'a')\n"
          '    for name, said in facts.items():\n'
          "        record['facts'][name] = R.fact(said, ['span_' + name])\n"
          '    return grade(record)\n'
          '\n'
          'def answer(result, criterion):\n'
          "    return result['criteria'][criterion]['status'], result['reasons'][criterion]\n"
          '\n'
          '# a failed positive control beside a seen signal: handed to the sheet, which reads the result '
          'first ...\n'
          "assert answer(graded('pulldown', prey_detected_in_eluate='yes', positive_control_detected='no'), "
          "'positive_control') == ('unknown', 'positive_control_recorded_for_the_sheet')\n"
          "assert answer(graded('y2h', interaction_detected='yes', positive_control_done='no'), "
          "'positive_control') == ('unknown', 'positive_control_failed_recorded_for_the_sheet')\n"
          '# ... or, in other kinds, a conflict whatever the result\n'
          "assert answer(graded('pla', proximity_signal_detected='yes', positive_control_pair_done='no'), "
          "'positive_control')[0] == 'conflicting'\n"
          '\n'
          '# a stated negative: kept out of the quality questions, or counted again as a failed check\n'
          "assert answer(graded('y2h', interaction_detected='no'), 'interaction_observed') == "
          "('not_applicable', 'negative_statement_carried_by_the_direction')\n"
          "negative = graded('proximity', candidate_enriched='no')\n"
          "assert answer(negative, 'proximity_observed')[0] == 'supported' and answer(negative, "
          "'enrichment_magnitude')[0] == 'not_applicable'\n"
          "assert answer(graded('pulldown', prey_detected_in_eluate='no'), 'prey_in_eluate')[0] == "
          "'conflicting'\n"
          '\n'
          '# what only leaves a cause open is unknown, never conflicting\n'
          "assert answer(graded('zymogram', activity_band_detected='yes', inhibitor_abolishes_band='no'), "
          "'inhibitor_sensitivity') == ('unknown', 'inhibitor_did_not_change_the_band')\n"
          "assert answer(graded('colocalization', colocalization_observed='yes', heterologous_host='no'), "
          "'directness')[0] == 'unknown'\n"
          '# one route is enough, a stated failure of another still counts\n'
          "assert answer(graded('zymogram', deletion_sample_lacks_band='yes'), 'band_assignment')[0] == "
          "'supported'\n"
          "assert answer(graded('zymogram', deletion_sample_lacks_band='yes', band_assigned_to_target='no'), "
          "'band_assignment')[0] == 'conflicting'",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               'the other half of this family: where the seen or not seen result goes and what the checks '
               'weigh'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the shared rule for yes or no facts that each departure here is a departure from'),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'what a conflicting or unknown verdict does to the weight of the result and to credit'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'where a stated negative is counted once, as the direction'),
              ('literature/lessons/literature_radioligand_converter/convert_radioligand/a_binding_read_by_separating_bound_from_free_is_judged_on_what_its_separation_does_to_the_bound_fraction.py',
               'how four binding kinds set the order between a stated fact and a number question by '
               'question, the stated equilibrium fact deciding before any incubation time and the fact first '
               "for the plate's linear range and wash"))}
