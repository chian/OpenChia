LESSON = {'topic': 'Never built: a check that sends the same model the same question with the same inputs again; a '
          'second look differs in what it is given or what it is asked',
 'use_when': "a model's answer needs checking, confirming or a second opinion, and a designer is tempted to "
             'ask the same model the same thing again, or several times, and count agreement as confidence',
 'files': ('task.py', 'episode.py'),
 'says': 'What is never built: an ask sent again to the same model, with the same question and the same '
         'inputs, hoping for a different answer or for one that confirms the first. It is no second look: it '
         'adds a model call, and an agreement that looks like a check, and it checks nothing. Why: the same '
         'model given the same thing will most likely answer the same way, so its agreeing says nothing '
         'about whether the answer is right; and if it answers differently, that was luck, and choosing '
         'between the two answers is choosing by luck. A second look is worth an ask only when what it is '
         'given, or what it is asked, differs from the first, so that its answer can carry something the '
         'first could not. This holds without exception. An ask made again because a reply could not be used '
         'is not this: the next go is shown why the reply was refused and what it was, so it is given '
         'something the first ask was not, and it asks for a usable answer, not for a check of the first. '
         'What is built instead, in this Episode and beside it. Answers fixed before the evidence is seen, '
         "and several different answers asked for at once: this Episode's first ask is shown only the "
         'question, what the answer is for and what its parent passed, never the findings, and asks in one '
         'reply for three different outlines, as three different experts would each write them; a reply that '
         'is not three outlines is refused; the outlines are kept for the run and the next ask is given them '
         'beside the findings, so the plan made blind is set against the evidence. Several answers in one '
         'reply, made to differ, with their spread read as the certainty: the stand-in judge writes in one '
         'ask as many versions of what a judge would check as judges of that kind differ, and its sheet says '
         'what that still does not give (versions from one model asked once agree with each other more than '
         "with the real judge, so the value runs high).A different view of the records: each of the judge's "
         'questions is answered by an ask shown only the handed-in file and the questions, nothing of the '
         "reasoning that wrote the file. A check by code: a finding's quote is kept only when code finds its "
         "words in the page text brought or in what a search said of that page, and a judge's settled answer "
         'over part of a long file stands only when code finds the words it quotes in that part. A check by '
         'another kind of evidence: an annotation found from sequence similarity is turned into claims, and '
         'a claim is checked by another Episode on experiments in the literature, whose score lands on the '
         "same annotation's line, never by asking the Episode that found it again. So, when an answer needs "
         'a check, ask first what the check is given or asked that the answer was not: answers made before '
         'the evidence and set against it, several different answers in one reply to weigh, a view of the '
         'records the first ask did not see, or a test code or a measurement can make. If there is no such '
         'difference, there is no second look to build.',
 'seen_in': (('episodes/answer_question/think/task.py',
              'OUTLINE_INSTRUCTIONS and the first ask in go: three different outlines in one reply, shown '
              'only the question, what the answer is for and what the parent passed, without the evidence; '
              '_admit_outlines refuses anything but three; the next ask (INSTRUCTIONS, _body) is given the '
              'outlines beside the findings and settles every distinct point across them'),
             ('episodes/answer_question/think/messages/internal_summary.py',
              'the outlines are kept from the go that made them and shown on every later go; they are never '
              'asked for again'),
             ('judging/judging.py',
              'versions_of and QUESTIONS_INSTRUCTIONS: the versions come in one reply, each as a different '
              'judge would write it; answers_to: each question answered by an ask shown only the file and '
              'the questions; _across_admitter: a settled answer whose quoted words code does not find in '
              'the window is taken as an answer so far; ASSUMPTIONS: the sheet says versions from one model '
              'asked once agree with each other more than with the real judge, so the value runs high'),
             ('episodes/answer_question/task.py',
              '_hand_in: the report is judged by judge_file, whose asks see the statement and the file and '
              'never the reasoning that wrote the report; the versions are kept for the run and passed back '
              'each time'),
             ('episodes/answer_question/episode.py',
              'judge_file is bound as a tool, so the check is made by asks of its own and not by the '
              'deciding ask again'),
             ('episodes/answer_question/find/task.py',
              "_quoted, _where_it_parts and _admit_for: whether a finding's quote is the page's words is "
              'checked by code against the text brought, and a quote that is not is refused with where it '
              'parts from the page'),
             ('episodes/gene_annotation/task.py',
              'CLAIM_CHECKERS, choices and action: a claim made from a sequence-similarity annotation is '
              "offered to the Episode that checks it on experiments in the literature, and that Episode's "
              "score lands on the same annotation's line")),
 'leads_to': (('episodes/lessons/answer_question/think/three_outlines_made_without_the_evidence.py',
               'the right way in full in this Episode: what each of its two asks is given, and how the '
               'outlines made blind are settled against the findings'),
              ('judging/lessons/judging/versions_of/versions_in_one_reply_as_many_as_judges_differ.py',
               "several different answers in one reply: why one reply, why how many is the model's to say, "
               'and how their spread becomes the certainty'),
              ('judging/lessons/judging/sheet_of/what_the_stand_in_judges_value_assumes.py',
               "every assumption the stand-in judge's value carries besides one model asked once, and how "
               'its range is computed, so how far to trust a number such versions give'),
              ('episodes/lessons/answer_question/find/quotes_checked_against_the_text.py',
               "a check by code in place of the model's word: how a quote is compared with the page by its "
               'letters and digits in order, and how a refusal says where it parts from the page'),
              ('episodes/lessons/gene_annotation/claims_made_by_children_and_placed_by_code.py',
               'a check by another kind of evidence: one child turns its annotations into claims, and the '
               "parent's code offers each to the Episode that checks that kind and lands its score on the "
               "same annotation's line"),
              ('model_asking/lessons/model_asking/Rejection/a_refused_answer_is_a_go_spent.py',
               'how a refused reply is returned from the go and shown, with why it was refused, to the next '
               'go, which is what makes asking again differ from the first ask, and why that go still counts '
               'for the stop'))}
