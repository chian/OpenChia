LESSON = {'topic': "A child's own record of its goes, or statistics about its run, is never sent up as its report: "
          'the parent gets what was found, in the fields its next decision reads',
 'use_when': "writing what a child sends its parent when it ends, or what a parent takes from a child's "
             "return: whether to pass up the steps, calls, seconds, credit or go count of the child's run, "
             'or a copy of what it holds, and what goes up instead',
 'files': ('messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/msg_to_child.py',
           'messages/internal_summary.py'),
 'says': "Never built: a child's report copied from its own record (each go with what was called, what came "
         'back, the seconds and the credit after it), or made of statistics drawn from that record for their '
         'own sake (how many searches, reads, goes or calls it made, how long it ran, how its credit rose) '
         'in place of what was found. It breaks what a message is: what passes between Episodes exists for '
         "the receiver's next decision and holds what that decision turns on, made smaller by meaning. A "
         'record copied up holds what the child did, not what it found, and leaves the parent with nothing '
         'it can act on.\n'
         "Why. The parent's next choice turns on what was found and on what is still open (in "
         'answer_question: think again, or send find on which goals), and how many steps the child took to '
         "get there changes neither. A child's credit, fits and stop measure the child's own question; they "
         "are not findings for the parent's. And a report copied from the record grows with every go the "
         "child makes, so the parent's model is shown the child's working where it should see the finding, "
         'while a report built for the decision is said once for the whole run and stays the size of what '
         'was found.\n'
         'This bars no number as such: a number about the run is part of what the parent needs where its '
         "next decision turns on it, and then it goes up, chosen for that decision and named in the child's "
         'return form, never copied whole from the record. A job child whose outside job is still running '
         'sends the seconds since the launch and the seconds still expected, because its parent decides '
         'whether to do other work while the job runs or to come back for it. In the gene annotation tree a '
         'child sends its credit, because the parent decides whether sending that child again pays. And '
         'every step that failed, or whose text was left unread, goes up with what it said, because a goal '
         'that came out nothing_there or could_not_look may be asked again in other words.\n'
         'What is built instead. The child keeps its record in its own summary, for its own next go: find '
         'holds every step with its outcome word, the pages and the stretches of each read, the findings and '
         'the refused answers. The parent names at the commission what it will read of the return and what '
         "it does with it, and passes what it already holds, so only what is new comes back. The child's "
         'report sends the found thing in the form the parent uses it (find: the findings themselves, since '
         "each becomes a cited sentence; a reading child whose parent's code grades its records: three "
         "counts and the records' references), or one outcome word for the whole run when nothing new was "
         "found, with the failures under needs. The parent's reader is written against that child's return "
         "form and takes those fields; in answer_question it is handed the child's goes as well and reads "
         "none of them, and the parent's own summary keeps one line per run of find: the word, the number of "
         'findings, and what could not be done.',
 'seen_in': (('episodes/answer_question/find/messages/internal_summary.py',
              "internal_summary: the child's record stays here, for its own goes: every step with its word "
              "and what a failure said, each search's pages, each page's stretches read, the findings each "
              'once, and new, the findings the parent does not hold already'),
             ('episodes/answer_question/find/messages/final_to_parent.py',
              'final_to_parent: only the new findings themselves, or nothing_there, could_not_look or '
              'not_looked for the whole run; under needs only the steps that failed and the text left '
              'unread, each with what it said; no count of searches, reads, goes or seconds'),
             ('episodes/answer_question/messages/msg_to_child.py',
              'msg_to_child: the parent names what it reads (asked) and what it does with it (for), and '
              'passes find the findings already kept for that need, so only new ones come back'),
             ('episodes/answer_question/messages/read_from_child.py',
              "read_from_child: takes one word with the findings, or think's points, sections and goals, and "
              "the needs; the child's goes, its last argument, are never read"),
             ('episodes/answer_question/messages/internal_summary.py',
              "internal_summary: each run of find becomes one history line and one entry of its goal's runs: "
              'the word, the number of findings, and what could not be done'),
             ('episodes/answer_question/task.py',
              '_body: the choice of think or find is shown, per point, the number of findings, the most one '
              'shows and whether it is written, and per goal the word of how finding it came out'),
             ('episodes/answer_question/think/messages/final_to_parent.py',
              'final_to_parent: the points, sections and goals themselves; under needs the refusals and the '
              'points left unaccounted or dropped'),
             ('outcome_words/outcome_words.py',
              'the four words: one word for a whole run that brought nothing, kept apart by what each calls '
              'for next'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/final_to_parent.py',
              "final_to_parent: where the parent's code grades the child's records, the child sends its "
              'credit, three counts over the records it holds and their references, never an account of how '
              'it read'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/messages/final_to_parent.py',
              'FINDING_FORM: the exception: seconds since launch, seconds still expected, estimated and '
              "observed seconds of the outside job, named in the form because the parent's choice to wait or "
              'do other work turns on them'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "reported, bvbrc_searches_view and resume_action: the parent's model is shown a parked child's "
              'wait notice as facts beside its other choices, and the resume becomes due once the seconds '
              'still expected have passed'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_child.py',
              "read_from_child: keeps the child's credit (whether to commission it again), its controlled "
              'finding and its records by kind, nothing else of the result'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              "read_from_child: of a head's finding only its numbers and flags, and its rows read field by "
              "field against that head's return form")),
 'leads_to': (('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "the whole path of what goes up, worked from the parent's next decision for each kind of "
               'parent in the library, with the test that tells whether a field belongs in a report'),
              ('episodes/lessons/answer_question/find/what_is_kept_and_what_goes_up.py',
               "the exact list of what find's summary keeps from go to go, and when its report says "
               'nothing_there, could_not_look or not_looked'),
              ('outcome_words/lessons/outcome_words/outcome_words/a_parent_steers_by_the_word.py',
               "how the parent reads each run's word back, keeps it per goal, and which next choice each "
               'word calls for, such as asking a goal again in other words'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/told_a_window_by_reference_hands_back_counts_and_references.py',
               "the other form a report takes, where the parent's code and not its model reads what was "
               'found: the credit, three counts and the references of the records, never text'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               "the case where a number about the run does go up: a parked job's seconds since launch and "
               "still expected, because the parent's choice to wait or do other work turns on them"))}
