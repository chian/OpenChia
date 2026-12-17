LESSON = {'topic': 'When two built things do the same job differently, or a part looks unused, the difference is in '
          'what each is for: ask which decision it serves, what its source can give, what there is to judge '
          'it against and what a mistake costs, before calling either one wrong',
 'use_when': 'reading two examples that differ and choosing which to follow; meeting a field nothing reads, '
             'an option nothing takes, or two near-copies that disagree; being about to correct, unify or '
             'remove something in a design because it looks inconsistent',
 'files': ('goal.py',
           'task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/internal_summary.py'),
 'says': 'No part of a design is right or wrong by itself. A field, a rule, a control, a setting of a stop '
         'is right for the decision it serves in the circumstance it was built for. So when two built things '
         'do the same job differently, the first thought is not that one of them is a mistake, and the '
         'question is never which of the two is right. The question is what differs between their '
         'circumstances. Usually something does, and it tells you which one your own task is like.\n'
         'Four questions find it. Ask them of each of the two, and of your own task.\n'
         '1. Which decision does this serve, and what does that decision turn on? A head sums up counts of '
         'database hits whose names say only that nothing is known; its parent leaves them out, because '
         'which annotation is right does not turn on them. Nothing is missing. Grades of several experiments '
         'are added where they say how much evidence there is (each independent experiment adds), and the '
         'best one is taken where they say whether the evidence applies to this protein and this function '
         '(ten experiments on a distant relative do not make the evidence about the target).\n'
         '2. What can the source give, and in what form? Where a paper states the share converted for the '
         'test and for its no-enzyme control as two readings of one calibrated quantity, their difference is '
         "the enzyme's share and code subtracts. Where the control is another lane of a gel, what the two "
         'share is relative signal, so the control is judged as a ratio that lowers the weight, and nothing '
         'is subtracted. A plate of purified protein gives replicate wells, so a thermal shift is judged '
         "against the paper's own scatter; in cells the reading is a blot and papers seldom give a scatter, "
         'so the size of the shift decides and a scatter is a second check when one is given.\n'
         '3. Is there something to judge it against? In a titration the labelled partner is compared with '
         "the paper's own binding constant, so the number decides. For beads brought together by the "
         'binding, how much a bead can hold differs from lot to lot and no general value exists, so the '
         "paper's own statement that the check was made stays the judgement.\n"
         '4. What does a mistake cost, and which cases are missing from what was measured? A duration '
         'learned from jobs that finish in minutes leaves the open ones out: few are open and a wrong wait '
         'costs one more look. A forecast for a queued machine counts each job still running as taking at '
         'least this long: there the open jobs are the long ones, and a forecast that is too short costs a '
         'killed job.\n'
         'A fifth, for how an action is offered: what could making it again bring? One Episode leaves a run '
         'it has already made out of its options, because the same classifier on the same sequence can only '
         'give the same result: it is an item of a list. Another keeps every run on offer and prices it by '
         'the most it could still add, because its tool can be run with other inputs and settings, and an '
         'exact repeat then prices to nothing. Neither refuses a choice.\n'
         'Two things are faults whatever the circumstance: a decision that lacks something it turns on, and '
         'a decision shown what does not bear on it or misleads it. Everything else that looks odd (a field '
         'nothing reads, an option nothing takes, two forms of one check) is a circumstance not yet found. '
         'Look for it in the code before changing anything, and look in the code itself: a comment or a '
         'docstring records what someone believed when it was written and may no longer be true.\n'
         'When you build: follow the example whose circumstance yours shares on these questions, not the one '
         'whose words are nearest. When your own Episode comes out different from an example, say which '
         'question it answers differently; if you cannot, the difference is not yet earned.',
 'seen_in': (('episodes/gene_annotation/messages/read_from_child.py',
              'question 1: the root takes each candidate with its score and leaves out the counts of hits '
              'whose names say nothing is known'),
             ('literature/experimental_activity_evidence_literature_aggregation.py',
              'question 1: REDUCERS adds reliability, validity and the overall score across experiments and '
              'takes the largest relevance and attribution'),
             ('literature/literature_endpoint_nmr_converter.py',
              'question 2: the control-corrected conversion as an exact subtraction of two stated numbers '
              'read at the same time'),
             ('literature/literature_endpoint_gel_band_converter.py',
              'question 2: nothing is subtracted; the control lane is judged as the control share over the '
              'test share'),
             ('literature/literature_dsf_converter.py',
              "question 2: the shift over the paper's own scatter of the melting temperature is a question "
              'of its own'),
             ('literature/literature_cetsa_converter.py',
              'question 2: the size of the shift decides; a stated scatter is a second degree when given'),
             ('literature/literature_fp_converter.py',
              "question 3: the labelled partner judged against the paper's own binding constant"),
             ('literature/literature_alpha_converter.py',
              'question 3: the stated fact that the hook effect was handled stays the judgement, since no '
              'general bead capacity exists to judge a number against'),
             ('jobs/duration_curve.py',
              'question 4: only jobs that finished with a measured time enter the curve'),
             ('jobs/sequence_homology_evidence_hpc_prediction.py',
              'question 4: a job still waiting or running kept as a lower bound on its time'),
             ('episodes/gene_annotation/task.py',
              'the fifth: a head is listed on an item only while it has still to be sent on it or has '
              'something left to earn'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'the fifth: every run stays on offer, priced by the most it could still add; one already made '
              'prices to nothing')),
 'leads_to': (('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'the lesson to read first: how to build each part right from the start, of which this is the '
               'reverse use'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'question 1 in full: why a piece of information has its worth only in the decision that reads '
               "it, and how a parent's reading takes from a child's summary only the part its decision turns "
               'on'),
              ('literature/lessons/literature_endpoint_colorimetric_converter/convert_endpoint_colorimetric/a_fixed_time_end_point_is_one_stated_quantity_and_each_method_varies_how_it_holds_its_control_the_whole_and_its_calibration.py',
               "question 2 worked through for nine ways of reading an end point: when the paper's own "
               'control is subtracted and when it is judged as a ratio, by what each readout gives'),
              ('literature/lessons/literature_dsf_converter/convert_dsf/a_thermal_shift_judged_against_its_own_scatter_for_a_purified_protein_and_in_cells.py',
               'question 2 for one measurement built twice, for a purified protein and in cells, with what '
               'was adjusted for each setting and when a designer wants it'),
              ('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               "question 3 across seven titration methods: each judged against the paper's own constant, and "
               "the bead method's hook effect left to the paper's stated fact because no general value "
               'exists'),
              ('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               'question 4 for jobs that finish inside the run: only a job that finished with its own '
               'measured duration is evidence, and an open or failed one is counted apart'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'how a choice is offered, in full'),
              ('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'the same test put to a number written in code: whose decision it would take, and the kinds '
               'of number that may stay fixed'),
              ('episodes/lessons/gene_annotation/an_action_that_could_be_made_again_left_out_forecast_or_taken_off.py',
               'the fifth in full: an action left out once done, kept under a forecast, or taken off as a '
               'last resort'))}
