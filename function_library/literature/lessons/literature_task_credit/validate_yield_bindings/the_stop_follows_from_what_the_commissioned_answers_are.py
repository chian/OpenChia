LESSON = {
    "topic": "The stop of a commissioned Episode follows from what its answers are: an accumulation stop where the number of answers has no known limit, a completion stop toward the credit unit times the answers the commission can hold where it has one; the kind is read off the task and its settings are checked before work",
    "use_when": "an Episode can be commissioned for several kinds of result, some gathered without a known limit (sources worth reading, things found by a search) and some with a fixed number of answers (one assessment, one reported number, one finding that a text holds nothing applicable, a grading of each listed experiment, one total), and each kind needs the stop rule its answers call for, with its settings declared for that task and refused before any work when they do not fit",
    "files": ("yield_estimator.py", "messages/read_from_parent.py", "credit.py"),
    "with": ("commissioned_task", "task_schema", "continuation_task"),
    "says": (
        "The point. Which stop an Episode gets is not chosen per run: it follows from what the commissioned task's "
        "answers are. Where nothing says how many answers there can be (the sources worth reading for a question), "
        "the stop is the accumulation kind, fitted to how fast new answers come. Where the commission fixes how many "
        "answers it can hold, the stop is the completion kind toward a maximum that code works out from the commission: "
        "the credit unit times that number. No count of goes ends either.\n"
        "How the module does it. A task key is the evidence axis and the task ('A105:verified_source_leads', "
        "'A106:source_answer:assessment', 'A105:experiments'; continuation_task makes it from a commission). "
        "_yield_kind reads the kind off the task: a leads task is 'accumulation', every other task "
        "'remaining_commissioned_credit'. The admitted keys (YIELD_TASKS) are leads, assessment and screening on each "
        "of three axes, and measurement, a list of experiments and an assembly on one of them alone; the scores of "
        "the other two axes are worked out by code, which task_schema says is automatic work and not a task an "
        "Episode earns credit for, so they get no stop at all. When the stop is opened (_private_yield_controller), "
        "the maximum is the credit unit times the number of listed experiments for a list of experiments and the "
        "credit unit times one for every other finite task (a screening, an assessment, a measurement, an assembly), "
        "which is the number of answers literature_task_answers.answers can count for that task; a starting credit "
        "already above that maximum is refused (literature_commissioned_credit_capacity_invalid) rather than opened.\n"
        "Settings are the Episode's and checked before work. validate_yield_bindings(bindings) takes the Episode's "
        "declaration for each key it can be commissioned for, exactly credit_unit, kind, cutoff and uncertainty_alpha, "
        "and refuses with a ContractError named for the key: a key not admitted or a declaration of other fields "
        "(literature_yield_task_binding_invalid), a kind that is not the one the key calls for (_kind_mismatch), a "
        "credit_unit that is not a finite number above zero (_credit_unit_invalid), or settings the controller of that "
        "kind will not open with (_settings_invalid). It repairs and defaults nothing. The completion check opens the "
        "controller with the credit unit as its target, and the library's completion controller refuses a cost at or "
        "above its target, so a declared cutoff must lie below the credit of one answer, also for a list of "
        "experiments whose stop is later opened toward several. The commission may carry the same settings "
        "(yield_settings, optional in task_schema), but the stop is opened only from a commission that carries them, "
        "and only when its credit unit and settings equal the Episode's declaration for that key and its kind is the "
        "one the task calls for (literature_original_task_yield_settings_required, "
        "literature_original_task_yield_binding_mismatch): a declaration written for one task is never used for "
        "another, and tuning a stop is a change of settings, not of code. The cutoff is measured in the task's own "
        "credit unit and compared with the upper estimate of the next credit: at or below it, the Episode stops.\n"
        "The accumulation side as it stands. The library's accumulation controller has no cost: it is opened with an "
        "AccumulationControl (threshold, window, streak, subsample) and stops after a streak of flat forecasts. This "
        "module calls it with a cutoff and a YieldParameters in the places of the completion controller's operands, "
        "which raises TypeError, so validate_yield_bindings refuses every declaration of kind 'accumulation' as "
        "literature_yield_settings_invalid and _private_yield_controller cannot open a leads stop. The completion "
        "branch fits the completion controller (cost = cutoff, target, settings).\n"
        "In the example Episodes the same choice is made in each folder's own yield_estimator.py, by the one kind of "
        "task the folder takes; none of them calls validate_yield_bindings or _private_yield_controller. The literature round, its strategy, its web search and the page take only a leads task "
        "(their read_from_parent task_schema holds the kind as a constant) and stop by the accumulation controller "
        "with no cost, with the control their yield_estimator.py names (the round and the strategy each declare their "
        "own, the search and the page take the library's ADAPTIVE_CONTROL); their commission form admits yield_settings, and "
        "their yield_estimator.py does not read it. The reading leaves (chunk, table, report) are commissioned for one "
        "finite result, the share of the asked fields their records state, so they stop by the completion controller "
        "toward 1.0, with the cost and estimator settings handed in from the run's settings. Their lists go with the "
        "same split: a list found as the Episode goes (the search's hits, the page's parts) is told to the accumulation "
        "controller after each go through items_remaining, which gives None while the list is unsettled; a list known "
        "at the start (the leaves' windows) is given to the completion stop when it is opened, by "
        "ListBoundCompletionYieldController.\n"
        "Why it is built so. The completion controller continues until credit reaches the commission's finite target, "
        "and its forecast is limited by the distance left, so it stops on the go that reaches the target; open work has "
        "no target to stop at, so its stop is fitted to the rate of new answers instead. Each kind is stopped by its own "
        "estimator, never by a count of goes or by a model saying it is done.\n"
        "Fixed numbers. credit_unit, cutoff and uncertainty_alpha are settings of the stop, tuned for the case: what one "
        "answer is worth, how little still to come is not worth a go, how sure the forecast's band must be "
        "(uncertainty_alpha between zero and one). The maximum is worked out from the commission, and the leaves' "
        "target of 1.0 is the whole of a share; none of them takes a decision from an Episode."
    ),
    "shows": (
        "from function_library.literature.literature_task_credit import validate_yield_bindings\n"
        "from function_library.records.evolutionary_history_evidence_domain import ContractError\n"
        "\n"
        "finite = {'credit_unit': 1.0, 'kind': 'remaining_commissioned_credit', 'cutoff': 0.1, 'uncertainty_alpha': 0.1}\n"
        "held = validate_yield_bindings({'A105:experiments': finite, 'A106:source_answer:assessment': finite})\n"
        "assert held['A105:experiments'] == finite\n"
        "for bindings, code in [\n"
        "        ({'A105:verified_source_leads': finite}, 'literature_yield_task_kind_mismatch:A105:verified_source_leads'),\n"
        "        ({'A106:experiments': finite}, 'literature_yield_task_binding_invalid:A106:experiments'),\n"
        "        ({'A105:assembly': {**finite, 'credit_unit': 0}}, 'literature_yield_credit_unit_invalid:A105:assembly'),\n"
        "        ({'A105:assembly': {**finite, 'cutoff': 1.0}}, 'literature_yield_settings_invalid:A105:assembly')]:\n"
        "    try:\n"
        "        validate_yield_bindings(bindings)\n"
        "    except ContractError as error:\n"
        "        assert code in str(error), str(error)\n"
        "    else:\n"
        "        raise AssertionError(code)\n"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/literature_task_credit.py",
         "_yield_kind (the kind read off the task), YIELD_TASKS (the keys that have a stop), validate_yield_bindings (the check before work), task_schema's yield_settings, _private_yield_controller (the maximum from the commission and the opening), continuation_task (the key)"),
        ("literature/literature_leaf_list_stop.py",
         "the completion side as the reading leaves bind it, with one more condition, an input list known at the start; the completion rule itself, its cost and its target are the completion controller's own"),
        ("yield_estimators/yield_control.py",
         "CompletionYieldController(epoch, initial_credit, cost, target, settings), which refuses a cost at or above its target, and AccumulationYieldController(epoch, initial_credit, control, items=None), which takes an AccumulationControl and no cost"),
        ("literature/literature_task_answers.py",
         "answers and task_credit: the credit both stops are fitted to, the unit times the answers held, with the same number of answers per task that the maximum counts"),
        ("literature/literature_credit_policy.py",
         "task_schema_variants: the shapes of the measurement, experiments and assembly tasks whose maximum is worked out here"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/yield_estimator.py",
         "a leads task: the accumulation controller with no cost and the folder's own control"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/yield_estimator.py",
         "the same, with the strategy's own control"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/yield_estimator.py",
         "a leads task whose list of hits is found as it goes: the accumulation controller told after each go how many remain"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/yield_estimator.py",
         "the same for the page's parts"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/read_from_parent.py",
         "a commission that admits only the leads task; its yield_settings are checked by schema and not read by the folder's yield_estimator.py"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/*/yield_estimator.py",
         "the reading leaves: one finite result, the completion stop toward 1.0 with the list of windows given at the start"),
    ),
    "leads_to": (
        ("episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py",
         "the same choice made across every kind of Episode, from what its credit counts and what one go is"),
        ("literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py",
         "the variation of the completion stop that the reading leaves use: one more condition, an empty input list"),
        ("yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py",
         "the stop for answers with no known limit"),
        ("yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py",
         "what an accumulation stop is tuned by, since it takes no cutoff"),
        ("yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py",
         "the stop toward a finite maximum"),
        ("yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py",
         "how the cutoff of a completion stop is set from the commission's unit"),
        ("literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py",
         "the credit each of these stops is fitted to, and how each kind of answer is counted"),
        ("literature/lessons/literature_finding_forms/sheet_return_fields/one_return_form_serves_every_level_of_a_chain_and_a_parent_gets_the_fields_it_selected_as_counts_and_references.py",
         "the commission itself: its closed shapes and the check that it asks only for what the parent can receive"),
        ("configuration/lessons/yield_declarations/open_yield_controller/opening_a_stop_rule_from_a_declaration_bound_to_its_credit.py",
         "the same check of a declaration against its task, in its general form, opening each kind with only its own operands"),
    ),
}
