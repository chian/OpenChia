LESSON = {'topic': 'A second look that is three different outlines in one reply, made without the evidence',
 'use_when': 'an answer has to be planned before evidence is sought, and asking the same model the same '
             'question again would be no second look',
 'files': ('task.py',),
 'says': 'Its first ask shows the model only the task, without the evidence found for it, and asks for three '
         'different outlines of what an expert answer covers, in one reply; an answer that is not three '
         'outlines is refused. Its next ask is given the question, the three outlines, the points so far and '
         'every finding, and settles the points (every distinct point across the outlines, the same point '
         'said differently given once), writes a section for each point the findings support, citing them as '
         '[F#], and names goals: the evidence still needed for a point. A point given before that it does '
         'not keep, it drops saying why; a dropped point that was never given is refused.',
 'leads_to': (('episodes/lessons/answer_question/think/never_the_same_question_asked_again_as_a_check.py',
               'why the plan is made blind and as three outlines in one reply: asking the same model the '
               'same question again is no second look, and the other ways the library builds a second look'),
              ('episodes/lessons/answer_question/think/credit_by_points_accounted_for.py',
               'how the points the second ask settles are paid for and when the run stops: each point '
               'neither written citing a finding nor given a goal halves the credit, toward a target of 1'),
              ('model_asking/lessons/model_asking/form_and_check/a_form_made_each_go.py',
               "how the second ask's form and check are made from that go's summary, so it refuses a "
               'citation of a finding not given or a drop of a point never given, and offers read_on only '
               'while the view is shown in parts'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               'what the parent sends this Episode, the task statement whole and what the stand-in judge '
               'found missing in the best report, which the blind first ask is shown beside the question; '
               "and how the parent's model chooses each go between thinking and finding"),
              ('episodes/lessons/gene_annotation/a_commission_leaves_the_answer_out.py',
               'the same rule between Episodes: a child sent to find is given the subject and what bears on '
               'it, never a candidate answer, so its work makes the answer rather than confirms one; and '
               'which child is rightly handed an answer, the one whose work is to check it'),
              ('episodes/lessons/answer_question/find/never_code_that_looks_for_words_to_decide_what_counts.py',
               'why the same point said differently is left to the model to give once, and code refuses only '
               'a point given twice in the very same words: what counts is read by a model or measured, '
               'never decided by matching words'))}
