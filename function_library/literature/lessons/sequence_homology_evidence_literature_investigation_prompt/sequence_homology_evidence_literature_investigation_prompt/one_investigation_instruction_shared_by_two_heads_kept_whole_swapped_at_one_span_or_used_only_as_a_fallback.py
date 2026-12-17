LESSON = {
    "topic": "One long investigation instruction is shared by two heads and edited for neither: each builds its own instruction from it by code at assembly, swapping the one span that describes a mechanism it lacks and adding what is its own; one head always starts from the text, the other uses it only as a fallback when an evidence axis it may select has no published instruction of its own",
    "use_when": "several Episodes of one family share one long instruction and one of them lacks a mechanism the text describes (a history tool, a delivery, a wait), or must say what earns credit in its own place, or may select an approach that carries its own published instruction; deciding between editing the shared text, swapping a marked span of it, and replacing it whole",
    "files": ("task.py", "goal.py"),
    "says": (
        "The point: the shared text is kept whole and identical in both copies; an Episode's task builds the "
        "instruction from it by code, so a change of the shared text reaches every head and what is particular to a "
        "head lives in that head's own files. The two copies hold the same INSTRUCTIONS and REASONING_COMMIT_REQUIREMENT; "
        "they differ only in their first docstring line and in one more constant in the sequence-homology copy, "
        "DECISION_EXCHANGE_PROTOCOL, which nothing in the library reads.\n"
        "How the swap is made (the same in both heads). replace_span (instructions/instruction_spans.py) replaces the "
        "span from 'On a fresh provider conversation,' up to, not including, 'Do not execute native provider tools.' "
        "with the head's HISTORY_GUIDANCE. The replaced span speaks of a restored index of earlier decisions and an "
        "episode.history tool, which neither head has; each shows its earlier outcomes as own_outcomes, and the "
        "guidance keeps what is true in both (reading earlier outcomes creates no new action and does not execute or "
        "credit the work again) and drops the tool. replace_span requires the start marker exactly once and the end "
        "marker after it and raises otherwise, so the swap fails loudly if the shared text changes under it instead of "
        "leaving the old paragraph in.\n"
        "Adjusted in the experimental-activity head: the shared text is always the base. instructions() swaps the "
        "span with a short guidance (own_outcomes is a page of its own goes), then appends the goal text of the "
        "selected axis entry (which says the configured controller owns continuation, that process_revise prepares a "
        "selection and starts no child, that the head keeps its assigned axis, thought pattern and tools), then the "
        "tool-knowledge text when it is offered, then CHILD_GUIDANCE: what earns credit here, which is only the credit "
        "a child returns (the rise of the strongest graded evidence on the sheet); the head's own goes earn none and "
        "can only prepare a commission or record an interpretation; it runs no search and reads no paper itself. "
        "Steering is by what earns credit, said plainly, and no choice is refused.\n"
        "Adjusted in the sequence-homology head: the shared text is a fallback. instructions(library, selection) puts "
        "the head's GOAL first (what its credit counts and that only the yield controller ends it), then a body chosen "
        "by the selected axis entry's version (INSTRUCTION_ENTRY_BODY for a published instruction entry, "
        "EVIDENCE_AXIS_BODY otherwise). When replaces_default_instructions(library) is true, that is when every evidence "
        "axis of its library is a published instruction entry, that is the whole instruction and the shared text is "
        "not used; otherwise the shared text, swapped with a longer HISTORY_GUIDANCE (own_outcomes one row per completed "
        "go with the number of records it produced and failures with their feedback, child_reports for the children's "
        "reports), is put in front. What its credit counts is never left to the shared text: CREDIT_TEXT says it "
        "(a candidate found with positive evidence earns its score, a test earns the difference of the moves of the "
        "scores of the top two candidates, a repeat earns nothing) and is joined to the description of every action "
        "that earns it.\n"
        "When a designer wants which. Keep the shared text as the base and swap a marked span when the head's "
        "mechanisms match the text but for that span; let a published instruction replace the shared text whole when "
        "the selected approach carries its own words, so that one axis is not given two instructions that say "
        "different things. Either way, what earns credit in this head goes in the head's own text. The shared text "
        "also speaks of fields 'when supplied' (annotation_score, proposed_annotations, resource_tool_estimates) and of "
        "current_evidence_vector, working_state.record_view and a typed return form the model fills; a head reusing it "
        "either supplies them or knows which paragraphs speak of what it does not show: the sequence-homology head's "
        "context (goal, scope, candidates, own_outcomes, child_reports, the held sequences and comparisons, the jobs, "
        "action_yields, time_accounting) holds none of those fields.\n"
        "The two constants. REASONING_COMMIT_REQUIREMENT is read only by the experimental-activity head's credit.py, "
        "where a reasoning commit is graded. DECISION_EXCHANGE_PROTOCOL is read by nothing: instruction_spans.py's "
        "docstring says a span of the text was replaced when the decision exchange protocol was in use, and the "
        "experimental-activity head's instructions() says the decision-exchange paragraph is not carried because no "
        "such action exists. A designer copying this file binds neither unless the Episode grades a reasoning "
        "commit.\n"
        "Fixed numbers: none in these files; they hold text only. The own_outcomes the experimental-activity guidance "
        "points to are shown OUTCOME_PAGE_SIZE = 8 rows at a time: a page size of what is shown, not a limit on what "
        "the Episode may do or read."
    ),
    "shows": (
        "from function_library.instructions.instruction_spans import replace_span\n"
        "from function_library.literature.experimental_activity_evidence_literature_investigation_prompt import INSTRUCTIONS as shared\n"
        "from function_library.literature.sequence_homology_evidence_literature_investigation_prompt import INSTRUCTIONS as same_text\n"
        "assert shared == same_text\n"
        "guidance = 'Your own earlier outcomes are shown to you as own_outcomes; that page creates no new action and does not execute or credit the historical work again.\\n'\n"
        "text = replace_span(shared, 'On a fresh provider conversation,', 'Do not execute native provider tools.', guidance)\n"
        "assert 'episode.history' not in text and guidance in text\n"
        "assert text.endswith('Do not execute native provider tools. The host executes your selected action.\\n')"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/sequence_homology_evidence_literature_investigation_prompt.py", "the shared text, and DECISION_EXCHANGE_PROTOCOL, which nothing reads"),
        ("literature/experimental_activity_evidence_literature_investigation_prompt.py", "the same INSTRUCTIONS and REASONING_COMMIT_REQUIREMENT, without the extra constant"),
        ("episodes/gene_annotation/sequence_homology_evidence/task.py", "instructions(), replaces_default_instructions(), HISTORY_GUIDANCE, CREDIT_TEXT, INSTRUCTION_ENTRY_BODY and EVIDENCE_AXIS_BODY: the fallback and what the head says itself"),
        ("episodes/gene_annotation/sequence_homology_evidence/goal.py", "GOAL, put first in every instruction of this head"),
        ("episodes/gene_annotation/experimental_activity_evidence/task.py", "HISTORY_START, HISTORY_END, HISTORY_GUIDANCE, the axis goal texts, CHILD_GUIDANCE and instructions(): the swap and what is appended"),
        ("episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py", "OUTCOME_PAGE_SIZE and outcome_page: the own_outcomes the guidance points to"),
        ("episodes/gene_annotation/experimental_activity_evidence/credit.py", "the one place REASONING_COMMIT_REQUIREMENT is read"),
        ("instructions/instruction_spans.py", "replace_span: the exact swap that raises when a marker is missing"),
    ),
    "leads_to": (
        ("instructions/lessons/instruction_spans/replace_span/replace_a_marked_paragraph_of_a_shared_instruction_text.py", "the swap itself, as a function"),
        ("records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py", "what the swapped-in guidance points to: the earlier outcomes the Episode is shown"),
        ("episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py", "why what earns credit is said and no choice is refused"),
        ("episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py", "what a deciding model is shown at each go"),
        ("literature/lessons/experimental_activity_evidence_literature_investigation_prompt/experimental_activity_evidence_literature_investigation_prompt/the_instruction_of_an_investigating_episode_says_who_owns_what_what_each_measure_shown_means_and_what_a_commission_must_name.py", "what the shared text says about ownership, measures and commissions"),
        ("literature/lessons/experimental_activity_evidence_literature_investigation_prompt/experimental_activity_evidence_literature_investigation_prompt/a_finding_is_a_source_bound_proposition_asked_of_one_question_and_a_commit_writes_it_as_ordered_rows.py", "what the shared text says a finding is"),
    ),
}
