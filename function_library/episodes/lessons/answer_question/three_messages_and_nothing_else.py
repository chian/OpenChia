LESSON = {'topic': 'Three messages and nothing else: one down when a child starts, one from each go of an Episode to '
          'its next, one up when the child ends; no question, reply, check-in or passing between sisters',
 'use_when': 'laying out what passes between Episodes at all: which messages a parent and its children have, '
             'what each is for, whether a child can ask its parent something while it runs, how what one '
             'child found reaches another, how a parent has a child continue earlier work, how several '
             'children at work at once return, and where each file of messages/ fits',
 'files': ('messages/msg_to_child.py',
           'messages/read_from_parent.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py'),
 'says': 'Episodes are controlled loops, not parties to a conversation. Three messages pass, and no others.\n'
         '- Down: one message from a parent to a child, made when the child is commissioned: what the child '
         'is to settle, what the parent will do with what comes back, the pieces it wants back, and only '
         "what the child needs to do the work. It serves the child's choices over its whole run. The "
         "parent's msg_to_child.py makes it; the child's read_from_parent.py takes it, and is the only place "
         'it is read.\n'
         '- Go to go: what an Episode shows itself for its next go: its task, and an account of what has '
         'been tried and what came of it. Its internal_summary.py rebuilds it each go from what the Episode '
         'was given and every outcome of its goes in order, and its task.py makes from it the view its model '
         "chooses from. It serves the next go's choice.\n"
         "- Up: one report from a child to its parent, made once, when the child's own stop rule has ended "
         "it, in the pieces the parent asked for. The child's final_to_parent.py makes it; the parent's "
         "read_from_child.py takes from it what the parent's own summary keeps. It serves the parent's next "
         'choice.\n'
         'Each exists for one decision of its receiver and holds what that decision turns on. The lessons '
         'this one leads to say what each holds and how it is made small by meaning.\n'
         'What is never there. A child never asks its parent anything and gets no reply while it runs. '
         'Sisters never pass anything to each other. Nobody discusses, negotiates or checks in: no account '
         "of progress goes up while a child runs, and a child's own record of its goes is never sent as its "
         'report. No file of messages/ holds any way to send or receive anything but the three. Why: what an '
         'Episode does is steered by what it is shown, so every message is made for the one decision it '
         'feeds; there is no channel for a question, a report may say what could not be settled and what was '
         'missing, and the parent answers only by what it commissions next.\n'
         'How what would look like a fourth message is carried by the three.\n'
         '- A need goes up in the one report, and the parent decides what to do about it. Every report of '
         'the answer_question tree carries needs, each a what and a why: a step that failed with what it '
         "said, a thing left undone with the word not_looked. think's goals reach find only as goals of the "
         "parent, when the parent's model chooses find on them. A gene annotation head that left a job "
         'running says so in its report, and the root owes it a return before it can stop.\n'
         '- A second commission is a new message down that carries what came back before, so the work '
         'continues from it. Nothing reaches the child while its first run goes on; the parent sends it '
         'again from what the report said.\n'
         '- Several children at work at once are still each one message down and one report up: the goals '
         'chosen for find in one go are each a run of their own, and each sequence-homology head the gene '
         'annotation root has launched returns its own report.\n'
         '- What one sister found reaches another only through the parent, in a message down that the parent '
         "makes: think writes from find's findings because the parent puts them into its next message to "
         "think; the organism head's candidate taxa reach the sequence-homology head only as the root scored "
         "them and its model chose to pass them; feature calling is handed the organism head's records by "
         'the root, in its commission.\n'
         "- What a parent has learned that the child's form does not name still travels in the one message "
         "down: answer_question's read_from_parent files keep such pieces under passed, and the child shows "
         'them to itself.',
 'seen_in': (('episodes/answer_question/task.py',
              'DOWN: go ends a go of choosing with a commission, the child named and its request (think, or '
              'find on one goal each); the message itself is made by msg_to_child'),
             ('episodes/answer_question/messages/msg_to_child.py',
              'DOWN: the one message to each child, {settle, for, asked, given}: for says what the parent '
              'does with what comes back; find is given the findings already kept for its need and how '
              'earlier runs for it came out; think is given every finding, the goals with their outcome '
              'words and what the stand-in judge found missing'),
             ('episodes/answer_question/think/messages/read_from_parent.py',
              'DOWN: ACCEPTS and REQUIRED, what think takes of the message; any other piece kept under '
              'passed'),
             ('episodes/answer_question/find/messages/read_from_parent.py',
              'DOWN: what find takes: the question, the need and the findings the parent holds for it; any '
              'other piece under passed'),
             ('episodes/answer_question/messages/read_from_parent.py',
              "DOWN: the parent's own one message from whoever commissions it: the task statement, read "
              'once'),
             ('episodes/answer_question/messages/internal_summary.py',
              'GO TO GO: rebuilt each go from what was given and every outcome in order; UP: where each '
              "child's report, as read_from_child took it, lands: goals keep the word of every run, findings "
              'are numbered and tied to their point and goal, needs and one history line per run'),
             ('episodes/answer_question/task.py',
              "GO TO GO: _body and view, what the parent's model is shown each go: points with counts and "
              'measures, goals with outcome words, what was done'),
             ('episodes/answer_question/think/messages/internal_summary.py',
              "GO TO GO: think's own account: the three outlines, the best answer so far by credit, every "
              'refusal'),
             ('episodes/answer_question/think/task.py',
              'GO TO GO: _body and view, what think shows itself: what its parent passed, the findings, the '
              'report as last written, its best answer and the points it leaves unaccounted for'),
             ('episodes/answer_question/find/messages/internal_summary.py',
              "GO TO GO: find's own account: every step with its outcome word, the pages and stretches read, "
              'the findings kept, and which of them are new to the parent'),
             ('episodes/answer_question/find/task.py',
              'GO TO GO: _context and view, what find shows itself: what was passed, the findings the parent '
              'holds already, every step made, the part of a page brought last'),
             ('episodes/answer_question/think/messages/final_to_parent.py',
              'UP: OFFERS and final_to_parent: points, sections and goals, or one word for each piece; under '
              'needs every refusal and every point left unaccounted for or dropped'),
             ('episodes/answer_question/find/messages/final_to_parent.py',
              'UP: only the findings new to the parent, or one word for the run; under needs every failed '
              'step and every part left unread'),
             ('episodes/answer_question/messages/read_from_child.py',
              "UP: what the parent takes of each report: think's pieces with their keys, find's word with "
              "its findings, and the needs of both; it is handed the child's goes and reads none"),
             ('episodes/answer_question/messages/final_to_parent.py',
              "UP: the parent's own one report to whoever commissioned it: the best report handed in, or "
              'what is held and why it was not handed in, with its needs'),
             ('episodes/gene_annotation/task.py',
              'DOWN: action, the step the model chose made into the commission of one head; IN_FLIGHT_SLOTS '
              'and the INSTRUCTIONS on the sequence-homology head: launched, the next step at once, its '
              'return collected later without the model asking; resume_action, the return owed to a head '
              'that left a job running'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              'DOWN: one function per head makes its one message: the objective, the assignment of records '
              'and settings, and SELECTION, the return fields the root asks for; the records each head '
              'returned earlier and the sheet states of the last return on a claim go back in it; the '
              "organism candidates the root's model names are copied into the sequence-homology head's "
              'commission'),
             ('episodes/gene_annotation/organism_identification/messages/read_from_parent.py',
              'DOWN: ASSIGNMENT_FORM and read_from_parent, the only place the assignment is read'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              "DOWN: organism_candidates, a sister's finding that reaches this head only as the root chose "
              'to pass it'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              'DOWN: sheet_state_refs, the sheet of its last return on this claim handed back, so a second '
              'commission continues it'),
             ('episodes/gene_annotation/messages/read_from_parent.py',
              "DOWN: the root's own one message: the scope and the records given, with no proposed answer"),
             ('episodes/gene_annotation/messages/internal_summary.py',
              "GO TO GO: rebuilt from every outcome, each head's report as read_from_child made it and the "
              'records held by reference; UP: in_flight holds a launched head until its report is collected; '
              'the organism sheet scored by the root itself, and passed_down, what may go to another head'),
             ('episodes/gene_annotation/task.py',
              "GO TO GO: decide, what the root's model is shown each go: per head its credit after each "
              'return, how often it was sent, the numbers and flags of its latest finding, how many are in '
              'flight, and history'),
             ('episodes/gene_annotation/organism_identification/messages/internal_summary.py',
              "GO TO GO: the head's own account: one row per run with a few facts of its result, the runs "
              'set aside, the candidate table, what is left to earn'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'GO TO GO: decide, what the head shows itself: the candidate table, the runs held, its own '
              'outcomes with a record count, the forecasts'),
             ('episodes/gene_annotation/organism_identification/messages/final_to_parent.py',
              'UP: RETURN_FORM and final_to_parent: credit and finding always, the selected fields (records, '
              'what its remaining runs could add) only when asked'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/final_to_parent.py',
              'UP: the scores and row features of its sheet, and when asked the sheet states, which the root '
              'keeps by claim and hands back down'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'UP: one reader per head written against its return form: organism_report and feature_report, '
              'and for an evidence head the numbers and flags of its finding, its rows, claims, records and '
              'outstanding jobs'),
             ('episodes/gene_annotation/messages/final_to_parent.py',
              "UP: the root's own one report: credit, the two levels of its scoring sheet, the organism and "
              'where each head stands; records only when asked')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/who_writes_a_commission_and_what_travels_by_reference.py',
               'the message down in full: which part the deciding model chooses, which part code builds, and '
               'how records, queries, sheets and running jobs travel in it by reference so a second '
               'commission continues the work'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               'what this tree sends down: what think and find are each given, and the choice in the go that '
               'sends them'),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'the message from go to go in full: what a deciding model is shown, every line a choice names '
               'in full and the many as counts and measures, for each Episode of both trees'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "the report up in full: what crosses is set by the parent's next decision, and which form the "
               'thing found takes for each kind of parent'),
              ('episodes/lessons/answer_question/find/its_own_record_or_statistics_never_go_up_as_the_report.py',
               "why a child's record of its goes is never its report, and which numbers about a run still go "
               "up because the parent's decision turns on them"),
              ('episodes/lessons/gene_annotation/never_a_message_cut_at_a_length_or_to_the_first_few.py',
               'how each of the three is made smaller: by meaning, never by a cut at a length or to the '
               'first few, and the page size that is no cut'),
              ('episodes/lessons/gene_annotation/children_in_flight_and_owed_returns.py',
               'several children at work at once: launched and not waited on, their reports collected by the '
               'runner, and the return owed to a child that left a job running'))}
