LESSON = {'topic': 'Build each part of an Episode for the decision it serves: you choose what is gathered, the form '
          'it is held in, what it is judged against, how pieces are combined, how much care a mistake '
          'warrants and how the choice is offered, and you fit each of those to your own need',
 'use_when': 'starting an Episode from scratch or from an example: deciding what to gather, how to hold and '
             'judge it, how to combine several results, what to pass up and what to show the model that '
             'chooses; wondering how closely to follow an example whose task is not quite yours',
 'files': ('goal.py',
           'task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/msg_to_child.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/internal_summary.py'),
 'says': 'How information is used in an Episode is yours to shape. An example shows one way that fitted one '
         'need; your need is the measure, and every step below is a place where you fit the build to it. '
         'Work in this order.\n'
         '1. Write down the decision and what it turns on. Which child to send, which candidate leads, '
         'whether one more go is worth making: say it, and say what would change the choice. Everything else '
         'is built to bring that to the decision.\n'
         '2. Take each piece of information in the form its source gives it. Do not force one form on every '
         'source. Where a paper states the share converted for the test and for its control as two readings '
         "of one calibrated quantity, hold the difference: it is the enzyme's share. Where the control is "
         'another lane of a gel, hold the ratio: the two share only relative signal, so a difference would '
         'mean nothing.\n'
         '3. Choose what each piece is judged against, from what you actually have. If you have a scale, '
         "judge the number on it: a labelled partner against the paper's own binding constant, a thermal "
         "shift against the paper's own scatter where replicate wells give one. If no scale exists (how much "
         "a bead can hold differs from lot to lot), take the source's own statement that the check was made. "
         'If the sources of your kind seldom report a thing (a scatter, for a reading made on a blot), do '
         'not require it; use it as a second check when it is there.\n'
         '4. Combine pieces by what they mean. Measures of how much evidence there is add over independent '
         'pieces. Measures of whether the evidence applies take the best piece. Pieces that rest on one base '
         'count once: results of one kind of experiment that do not name their preparation are taken to '
         'share it, and a different method is a different measurement that adds.\n'
         '5. Set the care by what a mistake costs. An estimate that only decides how long to wait before '
         'looking again can learn from finished jobs alone. A forecast that commits an allocation must also '
         'count each job still running as taking at least this long, because there the open jobs are the '
         'long ones and too short a forecast costs the job.\n'
         '6. Offer each action by what making it again could bring. If the same inputs can only give the '
         'same result (a part already read, a setting from a list already tried), it is an item of a list: '
         'leave it out of the options once it is done. If it can be made differently (a tool whose inputs or '
         'settings you can change), keep it on offer and let a forecast guide it: one that expects each '
         'differently made try to add, where gains keep coming, or one that expects most from the first run '
         'and little from each variation, where they come mostly at once. Never refuse a choice.\n'
         '7. Let a child sum up what it gathered, whole and in controlled form, and let each reader take '
         'what its own decision turns on. You do not have to decide in the child what every later reader '
         'will want, and a reader does not have to use everything it is handed.\n'
         '8. Make everything between two decisions flow by code: grading, keeping, arithmetic, the update of '
         'what rests on a result, credit, and the summary the next decision reads.\n'
         'When your task differs from the example you started from, change the step where it differs and say '
         'which need the change answers. That is not drift from the example; it is the build.',
 'seen_in': (('episodes/gene_annotation/task.py',
              "steps 1 and 6: the root's one decision each go, picked from a list code rebuilds at every "
              'decision'),
             ('literature/literature_endpoint_nmr_converter.py',
              'step 2: the control-corrected conversion held as an exact subtraction of two stated numbers'),
             ('literature/literature_endpoint_gel_band_converter.py',
              'step 2: the control lane held as the control share over the test share; nothing subtracted'),
             ('literature/literature_fp_converter.py',
              'step 3: a number judged on a scale the paper itself gives, its own binding constant'),
             ('literature/literature_alpha_converter.py',
              "step 3: no general scale exists, so the paper's stated fact stays the judgement"),
             ('literature/literature_dsf_converter.py',
              "step 3: the shift judged against the paper's own scatter, a question of its own"),
             ('literature/literature_cetsa_converter.py',
              'step 3: a scatter seldom reported is not required; it is a second degree when given'),
             ('literature/experimental_activity_evidence_literature_aggregation.py',
              'step 4: REDUCERS adds the measures of how much and takes the largest of the measures of '
              'whether it applies'),
             ('literature/literature_row.py',
              'step 4: results that share a base, or do not name theirs, are one group and count once'),
             ('jobs/duration_curve.py', 'step 5: only finished jobs with a measured time enter the curve'),
             ('jobs/sequence_homology_evidence_hpc_prediction.py',
              'step 5: a job still waiting or running is a lower bound on its time'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'step 6: every run stays on offer under a forecast of the most it could still add; one already '
              'made prices to nothing'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              "step 7: the root takes from a head's summary what its sheet and its choice use"),
             ('literature/experimental_activity_evidence_literature_sheet_updates.py',
              'step 8: saving a result refreshes what rests on it, by code')),
 'leads_to': (('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'steps 1 and 7 in full: what a decision turns on, and what goes up to it'),
              ('episodes/lessons/gene_annotation/only_decisions_are_chosen_everything_between_them_flows.py',
               'step 8 in full, and the thoughts that mean you have lost the flow'),
              ('episodes/lessons/gene_annotation/two_built_things_that_differ_differ_in_what_they_are_for.py',
               'the same steps used the other way round: reading why two existing builds differ'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'step 6 in full: how a choice is offered'),
              ('episodes/lessons/gene_annotation/an_action_that_could_be_made_again_left_out_forecast_or_taken_off.py',
               'step 6 in full: an action left out once done, kept under a forecast, or taken off as a last '
               'resort'))}
