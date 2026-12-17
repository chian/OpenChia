LESSON = {'topic': 'How choices are offered: a form built each go only of steps that can run, every answer run as '
          'given, a misshapen answer repaired and never judged, no step that ends the Episode, and the same '
          'offer priced for the stop rule',
 'use_when': "designing how an Episode's model chooses its next step, so that its choices are steered only "
             'by what it is offered and by the forecasts of those steps, never by a check that refuses a '
             'choice or by a choice that ends the work; deciding what stays on the list of steps, what '
             'leaves it, and what to do with an answer that does not fit',
 'files': ('task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py',
           'messages/msg_to_child.py',
           'messages/read_from_child.py'),
 'says': 'The offer is the only lever on a choice. Each go, code builds the form of the answer from what the '
         'Episode holds now, and it holds only steps that can run, each field drawn, wherever code can list '
         'them, from a set code knows. So any answer that fits runs exactly as given, and nothing looks at '
         'the choice after it is made. An answer that does not fit is sent back to the same model for the '
         'same command in a valid form: a repair of the form, never a judgement of the choice. No step says '
         'the work is done; the stop rule ends the Episode, and it reads the same offer, priced the same '
         'way, that the model is shown. The deciding code is the only decider: a second check anywhere else '
         'that refuses a choice is a gate, and behaviour is changed through credit and through what is '
         'offered and forecast, never by a gate. A choice to end would only say again what the stop rule '
         'decides from the numbers, so there is none.\n'
         '\n'
         'What goes on the list, step by step. (1) Only what can run: a field is a constant or an enum of '
         'what exists (a held sequence, a program that takes its letters, a database that holds what that '
         'program searches, a bound resource, a configured index); a tool is left off while its resource or '
         'its settings are absent; a step that needs a product comes on once the product is held; a child '
         "comes on once its commission can be stated from what is held; a job's state offers only the "
         'actions that state can take; a search left running is offered only as its own continuation. A '
         'limit of an outside service is turned into the offer and shown with the reason: a sequence longer '
         'than the service takes gets no search option and is shown as not searchable, with the limit. (2) '
         "Only what bears on this Episode's own result: a search of whole genome sequences states no "
         'feature, since a genome sequence has no feature type, so the feature caller is not offered it: '
         'genome against genome with no feature is organismal in nature. (3) A step done once and for all '
         'leaves the list: a checklist of things to be done once is shortened as they are done. The organism '
         'Episode offers only runs not yet held; the parent offers its annotation child only on feature '
         'records it has not been sent to and is not working on; and it offers a head before its first '
         'return and then only while that head reports something left to make (remaining_max_potential, the '
         'largest most-possible-gain of the steps the head still has, which the head works out from its own '
         'forecast rows, hands up when the parent selects it, and the parent keeps from its latest return). '
         '(4) A step that cannot add now but may later stays on, priced at zero: feature calling is offered '
         'from the first decision and the annotation head on every feature record still to be sent to it, '
         'and while no organism is called their most possible gain is 0, so they are forecast at 0 and the '
         'model sees why; a service shown unavailable after failures stays offered at a forecast of 0 until '
         'its time is up; a launch refused as not retryable is priced at infinite seconds, since it cannot '
         'be done. (5) The model may take steps off the list itself: where the forecasts come from what a '
         'tool earned before and cannot know what this input turned out to be, a set_aside choice names runs '
         'still on offer that what is held shows cannot change the answer; they are offered and forecast no '
         'more, setting aside earns nothing, and when every run left is set aside nothing is left to '
         "forecast and the stop rule ends the Episode. The model's judgement enters through the offer, and "
         'there is still one stop.\n'
         '\n'
         'The same offer, priced. The Episode names the kinds of step it offers (offered_actions, built from '
         'the same functions decide builds the form with), credit gives each its most possible gain '
         '(max_potential: 0 for a run already held, and with no arguments the largest over the runs still to '
         'make, 0 when none is left), the forecast stop makes one row per offered kind of step (forecast '
         "against expected seconds, worth or not), those rows are added to the model's request each go "
         "(action_forecasts, beside the summary's yield table, action_yields) as numbers it does not set, "
         'and the Episode stops when no row is worth its cost and no started work is owed. Since the '
         'decision and the stop read one list, nothing has to be refused: a step not worth its cost is '
         'simply forecast so, and a step whose forecast is still unknown keeps the Episode going.\n'
         '\n'
         'The answer. In action, the answer is checked against the form it was asked in (does it parse, does '
         'it fit, does it name what exists) and, while it does not, valid_answer asks the same model for the '
         'same command, shown every answer it gave and what is wrong with the latest; there is no limit on '
         'the repairs and no repair reopens the choice. A message form a child is commissioned with is '
         'repaired the same way where it is filled, and its rows say only that a name does not exist or '
         "cannot be. A step that does nothing (all_vs_all's hold, with a reason from two fixed values) keeps "
         'a valid answer always within reach and ends nothing.\n'
         '\n'
         'When each answer to a misshapen answer fits. Where every option is drawn from finite sets known to '
         'code, as in the gene annotation Episodes, the form can be exactly the steps that can run, and the '
         'repair is made inside the go, so a misshapen answer costs model calls and no go. Where the options '
         'are open text (a search query, the address of a page), as in the Episodes that answer a research '
         "question, or a list of ids drawn from those shown (the root's goals, for which the form maker has "
         'no kind of a list of listed words), the form names the kinds of step and their pieces (read_on '
         'only while more of a view is to come, keep only when there is text a quote could come from), and '
         "the Episode's own check refuses what cannot run and names what can (a goal not shown, an address "
         'neither read nor found by a search, a quote not in the text). There nothing asks again inside the '
         'go: a refused answer is a go the run spent, shown on the next go with what was given and why, '
         "because that Episode's stop rule counts goes and a run whose every answer is refused must still "
         'end by it. Both shapes judge only the form, both offer no step that ends the work (where an answer '
         'is handed in, code hands it in and the model does not choose to), and in both the choice is the '
         "model's.\n"
         '\n'
         'Two ways an exact repeat is handled, and the stop is the same in both. The organism Episode leaves '
         'a run it holds out of the list, and the parent a feature record its annotation child was sent to '
         '(its claim checks stay offered after they ran). The feature caller, the sequence homology head and '
         'all_vs_all keep an exact repeat of a run whose result is held on offer, with a most possible gain '
         'of 0, so its forecast is 0, and the instructions say a repeat earns nothing (in the feature caller '
         'a failed run holds no result and still earns); a deterministic repeat is priced at zero and never '
         'refused by a rule. In both a done step adds nothing to the forecasts the stop reads; the '
         'difference is only whether the model can spend a go on it.\n'
         '\n'
         "Fixed numbers on this path decide nothing for an Episode: the service's longest query (64,000 "
         "letters) is the service's own limit and only says which searches exist; set_aside asks for at "
         "least one run, since an empty list sets nothing aside; the parent's choices are listed in a fixed "
         'order only so that a number names the same step in decide and in action.',
 'seen_in': (('episodes/gene_annotation/feature_calling/task.py',
              'search_options, tool_options, options and selection_schema: the form rebuilt each go, every '
              'field a const or an enum from fixed sets; searchable and search_query_letters_limit turn the '
              "service's limit into the offer and show it; a search left running offered only as its "
              'continuation (resume_commission); DATABASES leaves the genome databases off; a repeat stays '
              'offered; INSTRUCTIONS: the forecasts only inform, nothing refuses a choice, the model does '
              'not end the Episode; action: decode, form_problems, valid_answer, then the ToolCall or '
              'ChildCall as given'),
             ('model_exchange/sequence_homology_evidence_action_transport.py',
              'generation_schema and decode_response: the same offer sent in the strict form a provider '
              'takes, and the answer turned back into the original shape before it is checked'),
             ('model_exchange/validity_fix.py',
              'valid_answer, form_problems and missing: the same command asked for again in a valid form, '
              'shown every answer given and what is invalid; FIX_INSTRUCTIONS forbids choosing a different '
              "action; no limit; never a judgement of the choice; filled_form: a commission's form filled by "
              "the model and repaired the same way, with the message's own rows of what does not exist"),
             ('jobs/bvbrc_job_route.py',
              'QUERY_LETTERS_LIMIT: the longest query the service accepts, measured since the service '
              'publishes none; a longer sequence cannot be searched whole, so the feature caller offers no '
              'search of it and shows the limit'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'max_potential, open_searches, open_gene_findings, open_rna_scans: the most each offered run '
              'can add, 0 for one already held; with no arguments the largest over the runs still to make, 0 '
              'when none is left, which lets the Episode stop'),
             ('episodes/gene_annotation/feature_calling/episode.py',
              'the binding of offered_actions, max_potential, best_arguments, resume_action and '
              'yield_controller: what prices the offer and what keeps the Episode going while started work '
              'is owed'),
             ('yield_estimators/yield_control.py',
              'ForecastYieldController._rows and observe: one row per offered kind of step (forecast, '
              'expected seconds, threshold, worth); stop when no row is worth its cost and nothing is owed; '
              'an unknown forecast never stops; a service unavailable stays offered at forecast 0 '
              '(ForecastCost); expected_seconds_from_history prices a launch refused as not retryable at '
              'infinite seconds'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              "remaining_max_potential, the largest max_potential of the controller's rows, which goes up to "
              'the parent; action_yields, the yield table the model is shown'),
             ('records/progress_views.py',
              'yield_table: the yield table the model is shown as action_yields; for a forecast controller '
              'the forecast of each offered step is added to the decision by the system as action_forecasts'),
             ('episodes/gene_annotation/feature_calling/messages/final_to_parent.py',
              "RETURN_FORM's remaining_max_potential: the largest most-possible-gain of the steps still to "
              'make, handed up when the parent selects it'),
             ('episodes/gene_annotation/organism_identification/messages/final_to_parent.py',
              'remaining_max_potential: the organism Episode hands up the same number, the largest '
              'max_potential of the runs still to be made, 0 when none is left (a run set aside is no longer '
              'one to be made: credit.max_potentials)'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              'the commissions of feature calling and of organism identification select '
              "remaining_max_potential, the one number the parent's offer of them needs"),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'feature_report and organism_report: remaining_max_potential carried into the parent as a '
              'controlled number'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'the latest remaining_max_potential of each head kept, None before its first return'),
             ('episodes/gene_annotation/task.py',
              'choices: a head offered while its remaining_max_potential is not 0, the annotation child only '
              'on feature records not done and not at work, each claim to the heads that can check it; the '
              'answer an integer from the numbers shown; valid_answer with no rows of its own; INSTRUCTIONS: '
              'options, not stages, and the model cannot end the Episode'),
             ('episodes/gene_annotation/credit.py',
              'max_potential: feature calling 0 until the organism has credit, an axis head 0 until both '
              'have: steps kept on offer, priced at zero, until they can add'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'options: only runs not yet held and not set aside; the set_aside option, its names drawn from '
              'the runs on offer; set_aside runs no program; INSTRUCTIONS: when a run is to be made and when '
              'it may be set aside'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'made, run_name, max_potentials and max_potential: runs held or set aside leave the forecast; '
              'SET_ASIDE_TOOL has a most of 0'),
             ('episodes/gene_annotation/organism_identification/messages/internal_summary.py',
              'set_aside: the names read back from the units, which the offer and the forecast read'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'offered_children, pairwise_options and profile_scan_options: a child or a tool comes on once '
              'what it needs is held; offered_actions built from the same functions as the form; action: '
              'valid_answer'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'found_max_potential: a step whose result is held (the same comparison, scan, search or '
              'alignment) has max potential 0, so it stays offered and is forecast at 0'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              'commission_fields: None while the commission cannot be stated, so the child is not offered; '
              '_cannot_be: rows only for what cannot be commissioned at all, never for whether a commission '
              'is worth making'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/task.py',
              'output_schema: each step offered once its input is held, a commit whenever a clustering is '
              'held, hold always a valid answer that ends nothing'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/credit.py',
              'max_potential: each step earns once, for a product newly held; a repeat, a try and hold have '
              'max potential 0 and stay offered'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              'output_schema(state): the state of the job offers only the actions it can take'),
             ('episodes/answer_question/task.py',
              'go: think and find offered each go, read_on only while more of the view is to come, handing '
              'in done by code and never a choice, no step that ends the work; _admit_for refuses a goal not '
              'shown and names those shown; a Rejection returns as a go spent'),
             ('model_asking/model_asking.py',
              'form_and_check and ask_model: the form and its check made from one description; the model '
              'asked once; an answer that cannot be used raises Rejection and nothing asks again'),
             ('episodes/answer_question/find/task.py',
              'go: search and read always, read_on only while more is to come, keep only when there is text '
              'to quote and failed only when a part of a page is shown; the check names what was read'),
             ('episodes/answer_question/messages/internal_summary.py',
              'rejected: the last refused answer kept, so the next go shows what was given and why'),
             ('yield_estimators/stop_rules.py',
              'observations: only a go marked nothing_done is left out, so a refused answer counts as a go '
              'and a run of refusals still ends by the rule')),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               "How the forecast controller turns each offered step's max potential into a forecast against "
               'its seconds, and stops only when no row is worth its cost and nothing is owed.'),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               'When the forecast rows are worth showing to the deciding model, and how to word them so they '
               'inform the choice without making it.'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'valid_answer itself: where action calls it, what the model is shown on each repair, and why '
               'a repair of form is not a gate.'),
              ('model_asking/lessons/model_asking/form_and_check/a_form_made_each_go.py',
               'How the form and its check are built each go where the options are open text, and how a '
               'refusal names what was shown.'),
              ('episodes/lessons/gene_annotation/organism_identification/one_run_a_go_or_runs_set_aside.py',
               'How set_aside is offered and worded in the Episode that has it, and when its model is told a '
               'run must still be made.'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/the_state_of_the_job_offers_the_actions.py',
               "How a job's state, walked from the Episode's own units, offers only the actions it allows, "
               'with a launch only once an estimate is held.'))}
