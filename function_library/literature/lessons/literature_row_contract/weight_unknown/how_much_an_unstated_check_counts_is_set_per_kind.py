LESSON = {'topic': 'How much an unstated quality check still counts is set for each kind of experiment, and for one '
          "criterion where it differs, from what an unstated detail does to that method's number",
 'use_when': 'sources usually leave most quality checks unstated, and a check left unknown must neither '
             'erase a result nor count as passed, while some methods are trustworthy when unstated and '
             'others mean nothing without their controls',
 'files': ('credit.py',),
 'seen_in': (('literature/literature_row_contract.py',
              'WEIGHT_UNKNOWN_BY_TYPE and WEIGHT_UNKNOWN_BY_CRITERION, each with its reason'),
             ('literature/literature_*_converter.py',
              "the questions and answers that set each kind's values, in the docstring"),
             'literature/literature_resolution.py'),
 'says': 'weight_unknown(kind, criterion) gives the weight an unknown verdict of that kind still counts in a '
         "result's weight: the kind's override for that sheet criterion (WEIGHT_UNKNOWN_BY_CRITERION) when "
         "it has one, else the kind's default (WEIGHT_UNKNOWN_BY_TYPE); a kind without a default raises "
         'KeyError. It exists because the passages a result comes from state few of the facts the checks '
         'need (a results paragraph decides about one check in seven), so an unknown check barely lowers the '
         'weight. Unknown is never opposition and never 0. How much it counts is not one number for all '
         'methods. It is high (0.9) for a method whose constant has a reference range trusted even when the '
         'paper states little, such as a binding constant by surface plasmon resonance or calorimetry, where '
         'an unstated failed detail mostly shifts the size of the constant and the binding survives; it is '
         'lower for a readout that is only relative, or that needs its own calibration or in-paper controls '
         'to mean anything, where an unstated failed control can turn background into a false positive. Each '
         "kind's value is decided by asking: what does the method measure, and is the readout absolute or "
         'relative; is there a reference range one would trust if the paper said less; does an unstated '
         'control or calibration leave the number benign or uninterpretable; if it is assumed fine and is '
         'wrong, how badly does the score mislead; is the answer consistent with how the binding constant '
         "was treated. The written chain of answers sits in the kind's converter, and the value follows from "
         'it; an override is set where the answers differ within one kind (the blanks of a colour reaction '
         'weigh less unstated than its replicate count). The values are settings inside scoring code: they '
         'trade how much an unvetted measurement counts against a vetted one, are anchored so the most '
         'trusted binding constant gives 0.9, and no choice of an Episode turns on them.',
 'shows': 'from function_library.literature.literature_row_contract import WEIGHT_UNKNOWN_BY_CRITERION, '
          'WEIGHT_UNKNOWN_BY_TYPE, weight_unknown\n'
          '\n'
          "# an override wins for its criterion; any other criterion of the kind takes the kind's default\n"
          "assert weight_unknown('endpoint_colorimetric', 'background_alternatives') == "
          "WEIGHT_UNKNOWN_BY_CRITERION['endpoint_colorimetric']['background_alternatives']\n"
          "assert weight_unknown('endpoint_colorimetric', 'conversion_denominator') == "
          "WEIGHT_UNKNOWN_BY_TYPE['endpoint_colorimetric']\n"
          '# every kind has a default between nothing and full\n'
          'assert all(0.0 < value < 1.0 for value in WEIGHT_UNKNOWN_BY_TYPE.values())',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               "where the unknown weight is read: as part of a result's weight in the score, also for a "
               'result with no applicable criterion, while the same unknown resolves nothing for credit'),
              ('literature/lessons/literature_row_contract/stated_strength/how_much_one_kind_of_experiment_can_count_at_most_is_set_per_kind.py',
               'the sibling setting per kind: the most a result of the method can count, of which this '
               'weight keeps a share, and how to tell a doubt that belongs to the method from one that '
               'belongs to one experiment'),
              ('literature/lessons/literature_spectro_direct_converter/convert_spectro_direct/one_steady_state_regime_for_every_live_readout_and_each_readout_adjusts_only_its_conversion.py',
               'nine readouts set side by side, each with its default for an unstated check and its '
               'overrides for the blank, the attribution or the calibration, each with its reason'))}
