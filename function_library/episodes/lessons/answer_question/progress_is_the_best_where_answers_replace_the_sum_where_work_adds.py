LESSON = {'topic': 'Credit counts progress and the task score picks the answer; whether a new result replaces what is '
          'held or adds to it decides what progress is: the rise of the best, or the sum of what was added',
 'use_when': "designing an Episode's credit beside the score of its answer: deciding whether credit should "
             'follow the best answer found so far or add up every piece of work, when later versions of an '
             'answer can be worse, when new evidence can lower a score, and what the stop rule and the '
             'parent should read',
 'files': ('credit.py',
           'messages/internal_summary.py',
           'task.py',
           'messages/final_to_parent.py',
           'yield_estimator.py'),
 'says': 'Compute two numbers from the same graded work: never read the score from the credit, nor the '
         'credit from the latest score. The task score says how good an answer is and picks the best when '
         'there are several; it may rise and fall. The credit counts progress; the stop rule reads it, the '
         'decisions are steered by it, and it goes up to the parent as how productive the run was. What '
         'counts as progress is settled result by result by one question: does the new result replace '
         'something held, or add to it? Where it replaces (a new version of the whole answer, another run of '
         'the same test on the same data, another reading of something that can only be one way), progress '
         'is only a rise of the best: credit stands at the best task score among the alternatives, so a '
         'worse one earns nothing and takes nothing away, and trying an alternative gains only by being '
         'better. Exploring is the exception: where an Episode needs finer feedback than better or not, '
         'working through more candidates may earn, since that is how a better one becomes possible. Where '
         'it adds (a new candidate, more evidence on one, a test that tells the leaders apart, evidence that '
         'lowers a candidate), each addition is progress and the credit is their sum, which a result that '
         'lowers a score does not lower: finding that something does not hold is knowledge too.\n'
         '\n'
         'Why. Credit is there to put the decisions and the stop into numbers, so it must move only with '
         "progress. If credit followed the latest version's score where versions replace each other, a worse "
         'version would drop it and the next one would earn the same ground again; a stop rule that measures '
         'the distance left to a most reads a fall as reopening that distance, and the climb back as new '
         'gain. If credit followed the score where evidence adds, a result against the leader, or one whose '
         'direction is unknown, would lower credit although it made what is known sharper, and a stop rule '
         'that adds up gains refuses a credit that falls. The answer is picked by the task score alone: what '
         'goes up as the answer is the best-scored version or the scored sheet, never the credit, and a '
         'repeat earns no credit.\n'
         '\n'
         'The answer-question example is the replacing case. Its answer is one report in a file, and every '
         'report is handed in and judged by code on the go after it is written. Each gets its task score '
         "(half the points it writes citing a finding, half the stand-in judge's score); the summary keeps "
         'the best by that score, the go that judges a worse one writes the best back to the file, and '
         "credit is the best's score, so it rises by exactly what a new best adds. think, below it, works "
         'the same way on its whole answers: one that accounts for fewer points leaves the best in place. '
         'find, below both, is the adding case: its findings only add, it is sent the findings its parent '
         'already holds for the need so that they are not new, and its credit is 1 - 0.5^n over distinct '
         'papers, each at its best finding.\n'
         '\n'
         'The gene annotation heads are the adding case. The sheets of organism_identification, '
         'feature_calling and sequence_homology_evidence give every candidate (a taxon, a feature call, an '
         'annotation) its score and the head its credit in one pass over the graded tests: an entry for each '
         'candidate admitted on positive evidence and one differential per test for how far it moved the two '
         "leaders apart. experimental_activity_evidence's score of a claim is a mean that a weak, undirected "
         'or contrary result lowers, while its credit is the rise of the strongest evidence in each '
         'independent group; on the sheets of the literature chain below it, a check found failing weighs '
         'nothing in the score yet counts as resolved for credit. Inside these sums the best comes back '
         'exactly where results are alternatives: the tests of one dataset earn their best test credit once '
         '(a replicate earns nothing, a better clustering earns what it beats the best by); the readings '
         'under the groupings held earn their highest, so joining and splitting names back and forth without '
         'new evidence is net neutral; tests under two genetic codes are alternatives and only the '
         'best-supported code counts. At the root the two are computed side by side with the same merging '
         "arithmetic and never cross: the credit is the organism head's credit times one plus the feature "
         "credit times the hypervolume over the axis credits, each annotation's score the same hypervolume "
         "over the axes' scores times the organism's factor and the feature call's score; the sheet sorted "
         'by score gives the best annotation, the genome annotation picks per feature call and among rivals '
         'by score, the model is told that steps earn the credit and not the score, and the stop reads the '
         'credit only.\n'
         '\n'
         'So, for another task: a summed credit is wrong where versions replace each other (it would pay '
         'every rewrite), and a credit that is the best score is wrong where evidence adds (it would lose '
         'the progress of a result that lowers the score). A best-kept credit needs every version graded by '
         'code as soon as it is made (here on the next go), or progress waits on a choice to hand it in. '
         'This lesson adds no number of its own; the numbers on its path are taught in the lessons of their '
         'own files.',
 'seen_in': (('episodes/answer_question/credit.py',
              'credit(): the task score of one report, half 1 - 0.5^n over the points it writes citing a '
              "finding, half the stand-in judge's score; the same function ranks each report and, given the "
              'best one held, is the credit'),
             ('episodes/answer_question/task.py',
              'go(): a report text never handed in is handed in and judged by code before the model chooses; '
              '_hand_in(): when the one just judged scores less than the best, the best is written back, so '
              'the file holds the best-scored report'),
             ('episodes/answer_question/messages/internal_summary.py',
              "the handed_in branch: each report's score (earns) against the best's (best); one at least as "
              'good replaces the best, a lower one is kept only in tried and judged_texts and changes '
              'nothing'),
             ('episodes/answer_question/yield_estimator.py',
              'bounded_quality over the credit, so the stop sees only rises of the best; unhanded() adds the '
              'most a report written and not yet handed in could add'),
             ('yield_estimators/stop_rules.py',
              'module text on a fall of credit: finite_target and bounded_quality read it as a signed change '
              'that reopens the distance left, so a credit that fell and climbed back is read as new gain '
              'there; open_search holds the most credit held so far, so what is earned back is no gain and '
              'its goes count as time spent'),
             ('episodes/answer_question/messages/final_to_parent.py',
              'found.report is the best report handed in, picked by score; what the run holds that this '
              'report does not write goes up under needs'),
             ('episodes/answer_question/think/messages/internal_summary.py',
              'the replacing case one level down: each whole answer is scored and one that accounts for '
              'fewer points leaves the best in place (last_worse)'),
             ('episodes/answer_question/think/credit.py',
              'credit(): 0.5 to the number of points the answer the summary holds as the best leaves '
              "unaccounted; the same function ranks think's answers and is its credit"),
             ('episodes/answer_question/messages/msg_to_child.py',
              'find is sent findings_already_kept_for_this_need, so evidence found again is not new'),
             ('episodes/answer_question/find/messages/internal_summary.py',
              "new and distinct: findings the parent holds, or whose quoted words another's hold, are left "
              'out before credit'),
             ('episodes/answer_question/find/credit.py',
              'the adding case: 1 - 0.5^n over papers, each paper once at its best finding; findings only '
              'add, so credit never falls'),
             ('grading/differential_credit.py',
              "differential_credit(): one pass returns the scores (each candidate's sheet values summed) and "
              'the credit (entries plus one differential per test); the tests of one dataset earn their best '
              'test credit once; grouped_credit(): the highest over the groupings held'),
             ('grading/candidate_measurements.py',
              "candidate_table(): the candidates with their scores are the answer rows, the target's credit "
              'is grouped_credit over the held groupings; the two are returned side by side'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              "credit() is the table's credit, counted as soon as a graded sheet is held; a child's credit "
              'is information and never added'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'credit goes up as credit, which no field restates; the candidates and their scores go up in '
              'the finding'),
             ('grading/taxon_candidates.py',
              "target_table(): the candidates' scores and the credit built in the same loop over the tests; "
              'the leading candidate is the answer, the credit what was found and separated'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              "credit() is the taxon table's credit over the held graded sheets (target_table), the same "
              'pass that scores the candidate taxa'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "credit() is the feature table's credit over the held graded sheets, the same pass that scores "
              'the feature calls'),
             ('grading/feature_candidates.py',
              'module text, ONE READING OF THE WHOLE SEQUENCE: tests under different genetic codes are '
              'alternatives, only the best-supported value counts, so another value gains only by being the '
              'better one; THE CREDIT: the sum of entries, rises, claim credits and differentials beside '
              "each slot's score; when a later call joins two slots into one, the entry the second earned is "
              'taken back once, because it was not a new possibility'),
             ('literature/literature_row.py',
              "_scores(): a claim's support and opposition are means over all members of a group, so a weak "
              'or undirected result lowers the score; the score group and the credit group of a row stay '
              'apart'),
             ('literature/literature_resolution.py',
              'criterion_resolution() against criterion_resolved(): a check found failing weighs 0 in the '
              'score and counts as resolved for credit'),
             ('literature/literature_strongest_evidence.py',
              'evidence_gain(): per independent group the strongest member less what the sheet given held; '
              'it does not fall when the score does'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              "credit() is evidence_gain over the sheet held against the sheet given; the children's credits "
              'are shown and never added'),
             ('yield_estimators/yield_control.py',
              'AccumulationYieldController.observe() refuses a credit that falls '
              '(accumulation_credit_cannot_fall): a credit an adding stop reads cannot be a score that may '
              'fall'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              "yield_controller(): the AccumulationYieldController over this head's credit, so the stop "
              'reads the rise of the strongest evidence, which does not fall, and never the score'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/final_to_parent.py',
              'the scores and row features go up in the finding, the credit as credit; the score and credit '
              'channels kept apart'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'the root reads two channels from each axis head: its credit, and its annotation_rows or '
              'claim_rows, the score channel; the score never reads a credit and the credit never a score. '
              'CREDIT_RETURNED: a head whose credit is standing replaces what the root holds for that '
              'feature record, one whose credit is a rise (experimental_activity_evidence) is added to it'),
             ('episodes/gene_annotation/credit.py',
              "root_credit() over the heads' credits; hypervolume() is the arithmetic the annotation score "
              'uses too, and the two never read each other'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'annotation_score(), scoring_sheet() sorted by score, genome_annotation() picking per feature '
              'call and among rivals by term: where the answers are scored and the best is chosen'),
             ('episodes/gene_annotation/task.py',
              'INSTRUCTIONS: the steps earn the credit, not the genome score; the scores say which feature '
              'and annotation the evidence favours, the credit how productive the work was; decide() shows '
              'both'),
             ('episodes/gene_annotation/yield_estimator.py',
              "the forecast controller over the root's credit only"),
             ('episodes/gene_annotation/messages/final_to_parent.py',
              'best_annotation is the first line by score and the genome annotation is returned with its '
              'score; credit is the credit the controller stopped on')),
 'shows': 'from function_library.grading.differential_credit import differential_credit\n'
          'from function_library.episodes.answer_question.find.credit import credit as find_credit\n'
          'from function_library.episodes.answer_question.credit import credit\n'
          'from function_library.episodes.answer_question.messages.read_from_parent import read_from_parent\n'
          'from function_library.episodes.answer_question.messages.internal_summary import internal_summary\n'
          '\n'
          '# Two tests of one dataset are alternatives: the dataset earns its best test credit once, not the '
          'sum.\n'
          'one = {"test": "pairwise:p@s1", "candidate": "A", "value": 0.4, "dataset": "d"}\n'
          'two = {"test": "pairwise:p@s2", "candidate": "B", "value": 0.9, "dataset": "d"}\n'
          'held = differential_credit([one, two])\n'
          'assert abs(held["credit"] - 0.9) < 1e-12 and abs(held["scores"]["A"] - 0.4) < 1e-12\n'
          '# A test of its own adds: its entry is summed in.\n'
          'three = {"test": "pairwise:p@s3", "candidate": "C", "value": 0.5}\n'
          'assert abs(differential_credit([one, two, three])["credit"] - 1.4) < 1e-12\n'
          '\n'
          '# find: findings only add, and one paper counts once, at its best finding.\n'
          'f = lambda url, bears: {"url": url, "title": "", "bears": bears}\n'
          'assert find_credit({"distinct": [f("u1", 1.0), f("u1", 0.5)]}) == 0.5\n'
          'assert abs(find_credit({"distinct": [f("u1", 1.0), f("u1", 0.5), f("u2", 0.5)]}) - (1 - 0.5 ** '
          '1.5)) < 1e-12\n'
          '\n'
          "# answer_question: whole reports replace each other; credit stands at the best report's score and "
          'the best is kept.\n'
          'given = read_from_parent({"settle": "s", "for": "f", "given": {"task": "Question: Does X lower '
          'Y?"}})\n'
          'def hand(text, value):\n'
          '    return {"handed_in": {"path": "report.json", "sections": [], "report": {"sections": []}, '
          '"text": text, "error": None, "set_back": "", "judged": {"value": value}}}\n'
          'reports = [hand("first", 0.4), hand("worse", 0.1), hand("better", 0.7)]\n'
          'credits = [credit(internal_summary(given, reports[:k])) for k in range(1, 4)]\n'
          'assert all(abs(got - want) < 1e-12 for got, want in zip(credits, [0.2, 0.2, 0.35]))\n'
          'assert internal_summary(given, reports[:2])["handed_text"] == "first"\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               "the replacing case in this Episode, with lines that run it: the report's score, the best "
               'kept, and a worse report that changes nothing'),
              ('episodes/lessons/answer_question/think/credit_by_points_accounted_for.py',
               'the replacing case one level down, where the most is known: credit halved for each point the '
               'best answer leaves unaccounted, stopped by a finite target'),
              ('episodes/lessons/answer_question/find/credit_by_papers_with_a_bounded_stop.py',
               'the adding case in this tree: each paper counted once at its best finding, and the stop for '
               'a credit that never reaches its most'),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'the adding case of the gene annotation heads in full: an entry for each candidate admitted '
               'on positive evidence and one differential a test for how far it moved the two leaders apart, '
               "while the candidates' scores move"),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/progress_credit_apart_from_the_claims_score.py',
               "the adding case where the score of the answer may fall: the claim's score as a mean a weak "
               'result lowers, and credit as the rise of the strongest evidence in each independent group'),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'why a credit kept at the best needs every version graded by code as soon as it is made, and '
               'how the go after a report is written hands it in and has it judged'),
              ('episodes/lessons/choose_columns/small_shares_for_the_groundwork_beside_the_best_answer.py',
               'Both kinds of progress in the credit of one Episode: shares that add up for groundwork, '
               'beside the best answer.'))}
