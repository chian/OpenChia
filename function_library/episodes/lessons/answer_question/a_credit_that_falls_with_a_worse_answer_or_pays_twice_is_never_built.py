LESSON = {'topic': "Never built: the latest answer's task score used as the Episode's credit, so that credit falls "
          'when a later answer is worse; and, as a rule, not built: a credit that pays the same thing twice; '
          'credit counts progress and the task score only picks the answer',
 'use_when': "writing an Episode's credit beside the score of its answer: tempted to make credit the score "
             'of the latest answer or version, to let credit drop when a new attempt does worse, to add a '
             "child's credit on top of a credit that already counts what the child found, or to pay again "
             'for evidence found again, a repeated test or a reading that flips back',
 'files': ('credit.py', 'messages/internal_summary.py', 'messages/read_from_child.py', 'yield_estimator.py'),
 'says': "One credit is never built: the task score of the latest answer taken as the Episode's credit, so "
         'that credit falls when a later answer scores less than an earlier one. Another, as a rule, is not '
         'built: a credit that pays the same thing twice:the same evidence found again, a replicate of a '
         'test already held, a version that only climbs back to ground already reached, a reading of held '
         "evidence that flips back and forth, or a child's credit added on top of a credit that already "
         'counts what the child found. The first mixes two numbers that are kept apart: the task score '
         'belongs to one answer, may go up or down, and is used only to pick the best answer; credit is what '
         'the Episode has earned for progress, and it never falls. The second pays for something that is, as '
         'a rule, not progress; the exception is below.\n'
         '\n'
         'Why. Credit is what steers the choices and what the stop rule reads, so it must move only with '
         "progress. If credit followed the latest answer's score, a worse answer would drop it and the next "
         'one would earn the same ground again: the Episode is paid for climbing back to where it was, a '
         'stop rule that reads each change of credit as it is reads the fall as distance reopened and the '
         'climb back as new gain, and a stop rule that adds up gains refuses a credit that falls. A credit '
         'that pays twice pays for holding the same thing again rather than for learning, so the choices it '
         'steers drift to repeats and the stop sees gain where nothing was added.\n'
         '\n'
         'The exception, which bears on what counts as progress and never lets credit fall. What progress '
         'is, is a framework, not a fixed rule. Where the work improves one answer, progress is an answer '
         'better than the best so far; where the work gathers things that each add to what is held, progress '
         'is each new thing, and the task score judges the whole at the end. A go that brings nothing earns '
         'zero, however it came to nothing. But working through more examples or more candidate answers is '
         'not nothing, because exploring the space is how progress becomes possible: where an Episode needs '
         'finer feedback than better or not, exploring may earn. The candidate sheets of the gene annotation '
         'heads are one such case: a new candidate admitted on positive evidence earns its entry, and a test '
         "that moves the two leading candidates apart earns, though neither need raise the best answer's "
         'score. In that design each is still paid once: an entry is paid once, a test that moves the '
         'leaders alike earns nothing, and a candidate tested only to be found at zero earns nothing, since '
         'it was never a possibility.\n'
         '\n'
         'What is built instead. Two numbers are computed from the same graded work, and credit is never the '
         "latest answer's score: the task score ranks the answers and picks the one handed up; credit counts "
         "progress. Where whole answers replace each other, as this Episode's reports and think's answers "
         'do, credit stands at the task score of the best answer so far: a worse one is scored, earns '
         'nothing and takes nothing away, the best is written back so the answer file holds it, and the same '
         'report text is never handed in or judged twice. Where work adds, credit is the sum of what was '
         'added, each thing once: find counts a paper once at its best finding and leaves out findings its '
         "parent already holds and those whose quoted words another's hold; the tests made from one dataset "
         'earn their best test credit once, so a replicate earns nothing and a better test earns only what '
         'it beats the best by; of the joinings of names held, only the best counts, so flipping back '
         "without new evidence earns nothing; a claim's credit is the strongest result in each independent "
         "group less what the sheet it was given already held, while the claim's score, a mean that a weak "
         "result lowers, is kept beside it. A parent never adds a child's credit to a credit that already "
         "counts what the child found: the evidence heads show their children's credits and never add them, "
         "and the root replaces what it holds for a head's standing credit and adds only a head's rise. This "
         'lesson has no fixed number of its own.',
 'seen_in': (('episodes/answer_question/credit.py',
              'credit(): one function is both the task score of a report and, given the best report held, '
              'the credit; MEANING: a later report that earns less adds nothing and takes nothing away, and '
              'the same report is not handed in or judged twice; established() counts a finding whose quoted '
              'words are those of one already counted once'),
             ('episodes/answer_question/messages/internal_summary.py',
              "the handed_in branch: each report's score (earns) set against the best's (best); one at least "
              'as good replaces the best, a lower one only goes into tried and judged_texts; tried keeps '
              'every text handed in, so none is handed in again'),
             ('episodes/answer_question/task.py',
              'go() hands in only a report text not in tried; _hand_in() writes the best back when the one '
              'just judged earns less, so the answer and the credit both stay at the best'),
             ('episodes/answer_question/yield_estimator.py',
              'bounded_quality over this credit, which only rises; unhanded() is 0 for a report already '
              'handed in, so it is not counted as a gain to wait for again'),
             ('episodes/answer_question/think/messages/internal_summary.py',
              'last_worse: an answer with a lower credit, one that leaves more points unaccounted for, '
              'leaves the best answer in place'),
             ('episodes/answer_question/think/credit.py',
              'MEANING: a later answer that accounts for less adds nothing and takes nothing away; a goal '
              'asked again word for word, or a point given twice, accounts for nothing more'),
             ('episodes/answer_question/find/credit.py',
              'papers() and credit(): each paper once, at the best of its distinct new findings; findings '
              'only add, so credit never falls'),
             ('episodes/answer_question/find/messages/internal_summary.py',
              "new and distinct: findings the parent holds are not new, and one whose quoted words another's "
              'hold is not distinct, before credit reads them; hold() keeps a finding kept again once'),
             ('episodes/answer_question/messages/msg_to_child.py',
              'find is sent the findings already kept for its need, so what the parent holds is not paid '
              'again below'),
             ('grading/differential_credit.py',
              "differential_credit(): a candidate's entry paid once, from its first value above zero; one "
              'differential per test, for the two leaders only; the tests of one dataset earn their best '
              'test credit once, a replicate 0; grouped_credit(): the highest over the joinings held, so '
              'flipping earns nothing'),
             ('literature/literature_strongest_evidence.py',
              'evidence_gain(): per independent group the strongest member less what the given sheet held; '
              "dependent results do not add twice, and the gain does not fall when the claim's score does"),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              "credit() is evidence_gain over the sheet held against the sheet given; a child's credit is "
              'shown in the summary and never added'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              "credit(): the candidate table's credit over the held graded sheets; a child's credit is "
              'information and never added'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              "CREDIT_RETURNED: each head's credit is either standing, over every record it holds, or a rise "
              'since the sheet it was given'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              "on['credit']: a standing return replaces what is held for that feature record, a rise is "
              "added to it, so no head's work is counted twice"),
             ('yield_estimators/stop_rules.py',
              'module text on a fall of credit: finite_target and bounded_quality read it as a signed change '
              'that reopens the distance left; open_search holds the most held so far'),
             ('yield_estimators/yield_control.py',
              'AccumulationYieldController.observe() refuses a credit that falls '
              '(accumulation_credit_cannot_fall)')),
 'leads_to': (('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'what is built instead, as one path through both examples: which results replace what is held '
               'and earn only a rise of the best, and which add and earn their sum'),
              ('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               'the arithmetic of a credit kept at the best report handed in, with lines that run it, where '
               'a worse report is judged and changes nothing'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/progress_credit_apart_from_the_claims_score.py',
               'the adding case where the honest score of the answer may fall: the strongest evidence in '
               "each independent group kept as credit while the claim's score, a mean a weak result lowers, "
               'is kept beside it'),
              ('episodes/lessons/gene_annotation/reading_childrens_credits_that_measure_different_things.py',
               "how a parent takes its children's credits without paying a child's work twice: a standing "
               'credit replaces what is held, a rise is added'),
              ('yield_estimators/lessons/completion/estimate_score_yield/a_fall_read_as_a_correction_or_held_at_the_best.py',
               'what each ready stop rule does with a credit that falls, and why a climb back to ground '
               'already reached is read there as new gain unless the best is held'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'what is built against paying twice, way by way: what counts as the same for a repeated step, '
               'another test on the same data, the same child sent again and names that may be one answer, '
               'and how a repeat stays on offer priced at nothing'))}
