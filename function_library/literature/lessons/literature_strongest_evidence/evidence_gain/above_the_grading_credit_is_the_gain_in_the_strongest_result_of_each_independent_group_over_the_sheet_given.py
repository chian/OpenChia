LESSON = {'topic': 'The credit of an Episode above the place where results are graded is the evidence its run added '
          'to the sheet it was given: for each independent group of results the strongest, less the '
          'strongest the given sheet already held, summed; so a repeat or a weaker result adds nothing, '
          'learning that given results are dependent is never a loss, and a sheet sent again pays only for '
          'what is new',
 'use_when': 'an Episode that searches, reads and grades evidence for one proposed answer, or a parent of '
             'such Episodes, is handed a graded sheet at its start and returns the sheet as it stands, and '
             'its credit must be how much more is known rather than a sum of the credits its children '
             'report; a progress measure that must never fall while the score of the answer, built from the '
             'same evidence, may fall when a weak or unclear result arrives',
 'files': ('credit.py',),
 'with': ('evidence_held',),
 'says': 'evidence_gain(records, held_state_refs, given_state_refs, assertion_ref) is the credit. It reads '
         'the saved row states of the sheet (artifacts, read through the reader it is handed) for one '
         "proposed answer, splits the held row's member results into independent groups, and for each group "
         'takes the strength of its strongest member less the strongest member of that group that was '
         'already on the given sheet (given results are told apart by their result reference; none gives 0), '
         'and adds the groups. evidence_held(records, refs, assertion_ref) is the measure it differences: '
         'the sum over independent groups of the strongest member.\n'
         'What a result is worth. Its strength is log_ratio x weight x effect_support when its direction is '
         'supports or opposes, and 0 otherwise. Support and opposition both count, since either is knowledge '
         'of the answer. The weight already carries how close the tested thing is to the target '
         '(identified_closeness, smooth, never a gate), so the strongest evidence at the closest '
         'relationship says the most and distant evidence adds weakly. Results of one experiment, of a '
         'shared or unknown preparation, or of a shared surface or dataset are dependent '
         '(literature_row.dependent), and a group is every result joined to another by that relation '
         '(dependence_groups), so dependent results count once, by the strongest, and independent groups '
         'add.\n'
         "Why the strongest of each group and not the row's score. The row's support and opposition are "
         "means over a group's members, so a member of unknown direction dilutes them and the score of the "
         'answer can fall when a weak result arrives. What has been learned has not fallen: adding a result '
         'to a group can only leave its strongest member as it was or raise it. A credit taken from the '
         'score would fall at such a moment, and a credit that may not fall then stops the Episode with an '
         'error. The score is the task score that ranks the answers; this measure is what progress is paid '
         'from, and the two are kept apart.\n'
         'Why the gain and not evidence_held of the held sheet less that of the given one. evidence_held can '
         'still fall in one case: a result whose preparation is unknown is dependent on every other result, '
         'so its arrival joins groups that were separate and the sum of strongest members drops (the lines '
         'below show 3.0 becoming 2.0). evidence_gain takes the groups from the held sheet and looks the '
         'given results up inside them, so two groups of the given sheet that merged cost nothing. It is '
         'never negative, because a later state carries its member results forward: the given results are '
         "among the held ones, and part of a group has a strongest member no stronger than the group's. It "
         'can still fall from one held state to the next, when a new result joins a group gained in this run '
         'to another group. A repeat, or a weaker result in a group already held, adds nothing, so a parent '
         'that sends the Episode again with the sheet it returned pays only for what is new.\n'
         'The circumstance. Up the chain, credit is how much more is known and how certain, not a trade in '
         "the credit numbers children report: a child's returned credit is shown in the summary and never "
         'added. Each level reads this difference from the sheet states it holds against those it was '
         'handed, so the credit is a function of two sheet states and nothing else; it is counted as soon as '
         'a graded sheet is held, and no write-up, assessment or other model step turns it on or off. Four '
         'levels of the example chain have the same credit(): the claim tester, the literature Episode, the '
         'strategy and the web search. The other designs of this family answer other circumstances: an '
         'Episode commissioned for a finite typed result is paid its unit for each answer it holds '
         '(task_credit, and the share of fields that stand where a sheet can be saved empty); the page that '
         'fills the sheet is paid the most resolution its sheet updates have reached; the reading Episodes '
         "below it are paid the share of their forms' fields newly stated. Where the work instead improves "
         'one answer, progress is the rise of the best task score and no difference of evidence is needed.\n'
         'Fixed numbers. None. When the references hold several states of one row, the last one stands (a '
         'row has one current state per sheet and answer). No state for the answer gives 0.0. The sum is '
         'exact (math.fsum) and is never bounded, clamped or rescaled; each credit.py that calls it raises '
         'on a value that is not finite. It grades nothing again: it reads the strengths from the saved '
         'states.',
 'shows': 'import json\n'
          'from function_library.literature.literature_strongest_evidence import evidence_gain, '
          'evidence_held\n'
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
          "            'immobilized_preparation_ref': 'chip_' + str(preparation), 'surface_ref': None, "
          "'dataset_ref': None}\n"
          '\n'
          "row = {'assertion_ref': 'claim', 'sheet': 'ligand_binding'}\n"
          "first, second = result('r1', 'e1', 'p1', 2.0), result('r2', 'e2', 'p2', 1.0)\n"
          "weaker_repeat = result('r3', 'e1', 'p1', 0.5)                                  # same experiment "
          'as r1: one group\n'
          "unknown = {**result('r4', 'e4', 'p4', 0.5), 'analyte_preparation_ref': None}   # unknown "
          'preparation: dependent on all\n'
          'records = Records({\n'
          "    'given': json.dumps({'row': row, 'member_results': [first, second]}),\n"
          "    'repeat': json.dumps({'row': row, 'member_results': [first, second, weaker_repeat]}),\n"
          "    'merged': json.dumps({'row': row, 'member_results': [first, second, unknown]})})\n"
          "print(evidence_held(records, ['given'], 'claim'), evidence_held(records, ['repeat'], 'claim'))   "
          '# 3.0 3.0: the weaker repeat adds nothing\n'
          "print(evidence_held(records, ['merged'], 'claim'))                    # 2.0: the groups joined "
          'and the measure fell\n'
          "print(evidence_gain(records, ['merged'], ['given'], 'claim'))         # 0.0: learning of a "
          'dependence is no loss\n'
          "print(evidence_gain(records, ['given'], [], 'claim'))                 # given nothing: 2.0 + 1.0\n"
          "print(evidence_held(records, ['given'], 'another claim'))             # no state for it: 0.0\n",
 'runs': 'python',
 'seen_in': (('literature/literature_strongest_evidence.py',
              'evidence_held, the measure, and evidence_gain, its difference against the given sheet; '
              '_strength and _members (the last state of a row stands)'),
             ('literature/literature_row.py',
              'dependent and dependence_groups: which results are one group, joined through any shared or '
              "unknown preparation; the row's own score, means over a group that an unknown-direction member "
              'dilutes, is what this measure is kept apart from'),
             ('literature/literature_target.py',
              "identified_closeness, carried in each result's weight: why the closest evidence counts most"),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'credit(): evidence_gain of the sheet states the claim tester holds against those it was '
              "given; its children's credits are shown and never added; max_potential is UNBOUNDED for a "
              'child that can bring a stronger or closer result and 0 for every tool'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/credit.py',
              'the same credit() at the literature Episode, on the states its strategy child returns'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/credit.py',
              'the same credit() at the strategy, on the states its web-search child returns; writing a '
              'query changes no sheet and has potential 0'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/credit.py',
              'the same credit() at the web search, on the states its page child returns'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit.py',
              "the page's counterpart, where the sheet is filled: the most resolution any sheet update has "
              'reached, not this gain')),
 'leads_to': (('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'the pattern this is a case of: whether a new result replaces what is held or adds to it '
               'decides what progress is'),
              ('episodes/lessons/answer_question/a_credit_that_falls_with_a_worse_answer_or_pays_twice_is_never_built.py',
               'why a credit is never the score of the latest answer and never pays the same evidence twice'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/credit_as_the_strongest_evidence_gained.py',
               "the claim tester's credit built on this difference, with its children and its circumstance"),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/credit_measured_on_the_sheet_the_rounds_carry_forward.py',
               'how the rounds of one Episode carry the sheet forward so that the latest return alone is '
               'read'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit_the_most_resolution_any_sheet_update_reached.py',
               'the other design one level down, where every grading recomputes the sheet and may lower a '
               'row'),
              ('literature/lessons/literature_subject_closeness/closeness_of_features/how_close_the_assayed_protein_is_to_the_target_is_measured_from_what_the_paper_gives_and_scales_its_standing_never_gating.py',
               'the closeness that the weight of each result carries'),
              ('literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py',
               'the credit of a commissioned task with a finite typed result, the other circumstance of this '
               'family'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               "the whole chain on one claim's sheet in which this credit is read at every level above the "
               'page, each against the sheet it was handed'))}
