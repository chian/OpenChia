LESSON = {'topic': 'Credit as how much the strongest evidence at the closest relationship has risen on the sheet it '
          'holds',
 'use_when': 'a parent above the place where results are graded must be credited for how much more is known, '
             'from the graded sheet its children hand back, without adding up the credit numbers they report',
 'files': ('credit.py',),
 'says': 'Its credit is how much the strongest evidence for its claim has risen on the sheet it holds over '
         'the sheet it was given (evidence_gain): each independent group of results counts only its '
         "strongest member, less the strongest the given sheet held, and groups add. A result's strength is "
         'log_ratio x weight x effect_support when it supports or opposes, else 0; the weight falls smoothly '
         'with how far the tested protein is from the target, never as a gate, so the closest evidence says '
         'the most and distant evidence adds weakly. Results of the same experiment, of a shared or unknown '
         'preparation, or of a shared surface or dataset are one group, so a repeat or a weaker result adds '
         'nothing; support and opposition both count, being knowledge of the claim. Up the chain credit is '
         "how much more is known, not a trade in credit numbers: a child's reported credit is never added, "
         'and its own goes earn nothing. The circumstance: children that search and grade for one claim, '
         'where a paper already counted or a weaker repeat must not look like progress. The literature, '
         'strategy and web search Episodes below use the same credit on their own sheets; the page is '
         "credited by the change in its sheet's resolution, the leaves by the share of asked fields newly "
         'stated.',
 'shows': 'import json\n'
          'from function_library.literature.literature_strongest_evidence import evidence_gain\n'
          '\n'
          'class Records:\n'
          '    def __init__(self, artifacts):\n'
          '        self.artifacts = artifacts\n'
          '    def get_artifact(self, ref):\n'
          '        return self.artifacts[ref]\n'
          '\n'
          'def result(ref, experiment, preparation, strength):\n'
          "    return {'result_ref': ref, 'experiment_ref': experiment, 'direction': 'supports', "
          "'log_ratio': strength,\n"
          "            'weight': 1.0, 'effect_support': 1.0, 'analyte_preparation_ref': preparation,\n"
          "            'immobilized_preparation_ref': 'chip_' + preparation, 'surface_ref': None, "
          "'dataset_ref': None}\n"
          '\n'
          "row = {'assertion_ref': 'claim', 'sheet': 'ligand_binding'}\n"
          "first = result('r1', 'e1', 'p1', 1.0)\n"
          "weaker_same_experiment = result('r2', 'e1', 'p1', 0.4)\n"
          "independent = result('r3', 'e3', 'p3', 0.5)\n"
          'records = Records({\n'
          "    'given': json.dumps({'row': row, 'member_results': [first]}),\n"
          "    'after_weaker': json.dumps({'row': row, 'member_results': [first, weaker_same_experiment]}),\n"
          "    'after_independent': json.dumps({'row': row, 'member_results': [first, "
          'weaker_same_experiment, independent]})})\n'
          "print(evidence_gain(records, ['given'], ['given'], 'claim'))              # nothing new: 0.0\n"
          "print(evidence_gain(records, ['after_weaker'], ['given'], 'claim'))       # a weaker result of "
          'the same group: 0.0\n'
          "print(evidence_gain(records, ['after_independent'], ['given'], 'claim'))  # an independent group "
          'adds its strongest: 0.5\n'
          "print(evidence_gain(records, ['after_independent'], [], 'claim'))         # given nothing: 1.0 + "
          '0.5\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_strongest_evidence/evidence_gain/above_the_grading_credit_is_the_gain_in_the_strongest_result_of_each_independent_group_over_the_sheet_given.py',
               'The function this credit calls: how it forms the independent groups, why it takes the gain '
               'of each group over the given sheet and not the difference of evidence held, and the other '
               'credits of the same family.'),)}
