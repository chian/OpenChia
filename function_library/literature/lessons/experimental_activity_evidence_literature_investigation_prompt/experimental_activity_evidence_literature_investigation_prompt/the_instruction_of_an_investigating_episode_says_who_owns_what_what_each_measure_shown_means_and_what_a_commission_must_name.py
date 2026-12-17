LESSON = {'topic': 'The main instruction of an Episode that investigates says who owns what (the model the '
          'interpretation and the next go, chosen from three kinds; the numerical controller the stop), what '
          'each measure shown to the model means (progress apart from the support of an answer, expected '
          'time and resources where a choice commits much), and that every child commission names the credit '
          'its own stop is fitted to',
 'use_when': 'writing the main instruction of an Episode that works on an open question over many goes (by '
             'tools, by reasoning on what it holds, or by commissioning a narrower child); deciding what the '
             'instruction says about stopping, about what the model may add of its own, about the measures '
             'and forecasts it is shown, and about what a commission to a child must carry',
 'files': ('task.py',
           'goal.py',
           'yield_estimator.py',
           'messages/internal_summary.py',
           'messages/msg_to_child.py'),
 'says': "The point: an Episode's model is told plainly which decisions are its own and which are not, and "
         'what every number it is shown measures, so that it neither waits to be told to stop, nor invents a '
         "way to stop, nor reads the fall of an answer's score as lost work. The long instruction text these "
         'two files hold (the same text in both) does it in five parts.\n'
         "1. Who owns what. The Episode is 'an iterative scientific annotation improvement, not a tool "
         "itinerary'. Each go is one of three things: one ordinary tool, one typed reasoning commitment on "
         'evidence already held, or one substantive child improvement; a tool lookup alone is not a child '
         'Episode, and there are no departments or compulsory stages. The model is told how to choose: weigh '
         'the working hypotheses, assumptions, prior results and context; ask what would usually support an '
         'explanation, when that cue could mislead, which competing explanations remain and which outcomes '
         'would change the interpretation; revise the next work from actual outcomes. Reasoning owns the '
         'interpretation and the work it selects; only the numerical controller owns continuation, and the '
         'model is told not to emit a stop action and not to invent a turn budget, an approval review, a '
         'quality gate, an experiment, a term or an observation. This is no rule refusing a choice: no '
         'choice to stop is offered, because an Episode is ended only by its own yield estimator, and the '
         'sentence keeps the model from looking for one. Both heads say it again in their own goal text '
         "('The configured controller owns continuation'; 'Only the yield controller ends the episode'), so "
         "it holds even where the shared text is not used. The text also fixes the bounds: the caller's "
         "fixed material within the parent's subject sets the credit denominator, and naming a new candidate "
         'cannot widen it.\n'
         "2. Two measures, shown apart. current_credit and current_evidence_vector are 'the progress proxy, "
         "not biological truth', read with the recorded credit_binding (the definition of what counts); the "
         "recorded task credit is what the controller fits. annotation_score, when supplied, is 'a separate "
         "annotation-support measure' with its own binding and vector, and 'useful new information can lower "
         "annotation support while advancing investigation progress'. Each proposed annotation keeps its own "
         'score, annotation_comparisons keeps the best-scored alternatives, ties and unscored candidates '
         'side by side, and the model keeps the annotation decision. The reason is the difference between '
         'credit and task score: ruling a candidate out is progress even when it lowers the score of the '
         'answer held, and the score is what picks the best answer. A useful negative or nontransferable '
         'finding stays retained information.\n'
         '3. Forecasts where a choice commits much. resource_tool_estimates, when supplied, give the '
         "expected time and configured resources of each class of work, to be used with the model's own "
         "yield estimate and prior outcomes; missing history means the duration is unknown, and a job's "
         "elapsed time is kept apart from the time of the Episode's own action that looked at it. A forecast "
         'helps a deciding model whose choice commits a large amount of time or resources that it must '
         'decide to deploy or save; it is not a rule that a forecast is always shown.\n'
         "4. Every commission names the credit the child stops by. 'Each child task must declare the credit "
         "calculation used for its own stopping decision': for a whole-axis investigation the commission "
         'carries context.evidence_task (version evidence_axis_task, kind whole_axis_findings, its axis, and '
         "the credit_unit of that task's configured credit definition); another axis's unit or cutoff is "
         "never copied, and no Episode is commissioned only to calculate another axis's scores.\n"
         "5. What goes up. A commissioned child returns only the parent's typed form, its fact fields "
         'describing work actually done and its interpretive fields keeping their latest basis; a parent '
         'asks for source-bound outcome and basis fields when it must tell new observations from earlier '
         'interpretations.\n'
         'How the two heads that use the text supply what it names (the variation). The '
         'experimental-activity head shows current_credit, investigation_progress (the retained finding '
         'count) and credit_binding, made by code from the records it holds, and its working_state (the '
         "store's reasoning view; where it holds versions it received, record_view says so and "
         'received_revision_status says which are still current); it shows no current_evidence_vector, '
         'annotation_score, proposed_annotations or resource_tool_estimates (its decide lists the resource '
         'and execution contexts as not carried), and what it is shown of what its goes yield is the '
         "controller's yield table (action_yields) and time_accounting. Its current_credit is the finding "
         'progress, not the credit its controller fits: that credit (credit.py, credit()) is the rise of the '
         'strongest graded evidence on the sheet, and the two can differ. Its commission to a narrower copy '
         "of itself gets the head's own evidence_task put in by code (head_message), and the child's "
         'read_from_parent raises when the unit is not above zero; in that child the unit scales only the '
         'finding progress it is shown, and its stop is fitted to the rise of the strongest graded evidence, '
         'which does not use the unit. The commission of its literature child has a literature_task whose '
         'credit_unit the model writes. The sequence-homology head shows its candidates each with its score '
         '(the support of each answer, apart from its credit), and, because it launches long jobs, each '
         'outstanding job with the seconds since launch and the seconds still expected (facts, never a '
         'deadline); every commission gets three credit units (handoff, information, graded result) filled '
         "by code from the head's own child_credit_units, which its read_from_parent requires to be "
         "positive, and there the units are the terms of the child's own credit (each child's credit.py adds "
         "the unit of each step it has made), so the commission does carry what the child's stop is fitted "
         'to. Neither head lets its model write the up form: final_to_parent builds the return from what '
         'code reads of the saved records. So a designer reusing the text supplies the fields it names, or '
         'knows which paragraphs speak of fields the Episode does not show.\n'
         'A designer takes from it: in the main instruction, say what the model chooses and, in as many '
         'words, what it does not own; define every measure it is shown and keep progress apart from the '
         'score of an answer; show expected time and resources where a go commits much; and let code put '
         "into every commission the unit the child's credit is counted in, from the configured definition of "
         "that child's task.\n"
         'Fixed numbers: none in the text. credit_unit (and the three child units) are settings of the '
         'configured credit definition passed down as numbers; they scale the progress counted and take no '
         'decision from the Episode.',
 'seen_in': (('literature/experimental_activity_evidence_literature_investigation_prompt.py',
              'INSTRUCTIONS: the paragraphs on ownership, the three kinds of go, current_credit and '
              "annotation_score, resource_tool_estimates, the child's credit calculation and the typed "
              'return form'),
             ('literature/sequence_homology_evidence_literature_investigation_prompt.py',
              'the same INSTRUCTIONS text'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'decide: the context shows current_credit, investigation_progress, credit_binding, '
              'working_state, action_yields and time_accounting, and no annotation_score or resource '
              'estimates; the docstring: the task always offers a go and never ends the Episode'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              "progress and credit_binding projected by code with the commission's finding unit"),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/msg_to_child.py',
              "head_message puts the parent's evidence_task into the child's context; "
              'literature_task_schema: the credit_unit the model writes for the literature child'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              'EVIDENCE_TASK_FORM, and the refusal of a unit not above zero'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'the accumulation controller that alone ends the Episode'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'credit(): the rise of the strongest graded evidence on the sheet, what the controller fits; '
              "it does not use the commission's finding unit, which credit_binding and finding_progress use "
              'for the progress shown'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/final_to_parent.py',
              'the return built by code from the saved sheets, not a form the model fills'),
             ('episodes/gene_annotation/sequence_homology_evidence/goal.py',
              "GOAL: what the credit counts, and 'Only the yield controller ends the episode'"),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'decide: candidates with their scores, the outstanding jobs with seconds still expected, '
              'action_yields; bvbrc_searches_view: facts, never a deadline'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              'every commission carries the three credit units from child_credit_units'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              'child_credit_units required positive; context may carry an evidence_task of its own axis'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/credit.py',
              'credit(): the sum of the units the commission carries, one for each step made; what that '
              "child's stop is fitted to (bvbrc_msa, bvbrc_metacats and all_vs_all count their units the "
              'same way)')),
 'leads_to': [('episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py',
               'why the instruction forbids nothing by a rule and offers no choice to stop'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'why a lookup alone is a tool and only work that needs iterating is a child Episode'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/progress_credit_apart_from_the_claims_score.py',
               'the credit of this head kept apart from the score of the claim, which may fall'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/credit_as_the_strongest_evidence_gained.py',
               "how this head's own credit is worked out, which is not the finding progress it is shown"),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               'the design of showing a forecast as facts that decide nothing'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/commissions_that_carry_the_sheet_by_reference.py',
               "the rest of what a commission to this head's child carries, and by reference"),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "what goes up is built for the parent's decision"),
              ('literature/lessons/experimental_activity_evidence_literature_investigation_prompt/experimental_activity_evidence_literature_investigation_prompt/a_finding_is_a_source_bound_proposition_asked_of_one_question_and_a_commit_writes_it_as_ordered_rows.py',
               'the other half of the same text: what a finding is and how it is committed'),
              ('literature/lessons/sequence_homology_evidence_literature_investigation_prompt/sequence_homology_evidence_literature_investigation_prompt/one_investigation_instruction_shared_by_two_heads_kept_whole_swapped_at_one_span_or_used_only_as_a_fallback.py',
               'how each head builds its instruction from this text')]}
