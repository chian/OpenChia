LESSON = {'topic': 'Criteria an Episode may change while it works: each change carries a penalty that only evidence '
          'from more than one source pays, and results are never evidence for it',
 'use_when': 'an Episode can revise its own checks, weights, purpose or definition of success during the '
             'run, and could end up changing them to suit the answers it already has',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'says': 'Let the criteria change, and make every change pay for leaving the starting point. An Episode that '
         'writes its own criteria learns more as it works and should be able to improve them; but one that '
         'may change them freely can raise its score by fitting them to the answers it has. Here every check '
         'added, reworded or dropped carries a penalty of 0.5. Its evidence is 1 - 0.5^n, n the sources '
         'whose own words it rests on, and it is applied only when the evidence is above the penalty. One '
         'source gives exactly 0.5 and does not carry a change; two do: the criteria score what is said of '
         'all the sources side by side, so what one of them says alone is no ground for changing them. Code '
         'counts a quote only when it already holds those words as found in that source. The choice to '
         'revise is made in sight of everything, but the change itself is written in a second ask, which '
         'shows the task, the criteria and the words held of each source, and not how any answer scored. A '
         'change is always made to the starting criteria and pays the whole penalty itself, however small it '
         'is and whatever was changed before, so a check reworded in many small steps pays at every step. '
         'Going back to the starting words of a check costs nothing; a check that was added and paid stays. '
         'The penalty weighs each change alone: the same held words may carry several changes, and their '
         'number has no limit. No change is refused: one that is not paid is kept, shown with what it lacks, '
         'and applied later if the words it quoted are found by then; one that quoted too few sources has to '
         'be said again with more. A changed scoring is another scale. Each answer keeps the score it was '
         'given and the number of the scoring it was made under, and when an answer is put together again '
         'after a change it is scored again under the scoring in use. The best answer is the one of the '
         'highest score, whichever scoring that was made under, so a change that made the checks easier '
         'could raise it: that is what the penalty stands against. Credit for changing the criteria is '
         'small, at most 0.05 here, and counts only evidence beyond the penalty, each difference from the '
         'start once, so revising again and again is no way to earn. The penalty is a setting: it says how '
         'many sources must agree. At 0.75 it takes three; below 0.5 one is enough, which is right where one '
         'source can settle the matter. Where the request itself states what makes the answer good, score by '
         'that, and there is nothing to revise. The same pull appears wherever a reading already held should '
         'be hard, and not impossible, to overturn.',
 'shows': 'from function_library.episodes.choose_columns.credit import CHANGE_PENALTY, evidence, '
          'papers_to_pay\n'
          '\n'
          'assert not evidence(1) > CHANGE_PENALTY\n'
          'assert evidence(2) > CHANGE_PENALTY\n'
          'assert papers_to_pay(CHANGE_PENALTY) == 2\n'
          'assert papers_to_pay(0.75) == 3 and papers_to_pay(0.4) == 1\n',
 'runs': 'python',
 'seen_in': (('episodes/choose_columns/credit.py',
              'CHANGE_PENALTY, evidence, and revised: what paid changes earn, each difference from the start '
              'once'),
             ('episodes/choose_columns/messages/internal_summary.py',
              '_held_in gathers the words code holds as found; _counted weighs each change against them; '
              '_applied builds the scoring from the start and the paid changes; scoring_course numbers every '
              'scoring used'),
             ('episodes/choose_columns/task.py',
              '_revise shows the task, the criteria and the held words, and no scores; _assembled has the '
              'checks answered again under the scoring in use'),
             ('grading/feature_candidates.py',
              'held_readings and reading_share, the same pull in another form: a genetic code other than the '
              'one the organism supports stays possible and its tests count for less')),
 'leads_to': (('episodes/lessons/choose_columns/work_out_what_the_answer_is_for_and_score_from_that.py',
               'Where the starting criteria come from.'),
              ('grading/lessons/feature_candidates/held_readings/one_reading_of_the_whole_sequence_weighed_by_the_organism.py',
               'The same pull toward what is held, on a reading of the data instead of on the criteria.'),
              ('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'The genetic code seen from the scoring: another code stays possible and pays for going '
               'against what is held.'))}
