LESSON = {'topic': 'What a commission leaves out: a child sent to find is given the subject and what bears on it, '
          'never a candidate answer or a guess the parent has no ground for; only a child whose work is to '
          'check an answer is handed it',
 'use_when': "deciding what a parent withholds from a child it sends out, so that the child's own work "
             'produces the answer rather than confirming one it was handed, and when handing the child a '
             'candidate answer is right',
 'files': ('messages/msg_to_child.py', 'messages/read_from_parent.py', 'task.py'),
 'says': 'Leave the answer out. A child sent to find something is commissioned on the subject and given what '
         'bears on it: the records already held, context that informs its choices without restricting them, '
         'and what was already tried or found so it is not brought again; it is never given a candidate '
         'answer, and never a guess the parent has no ground for. The work of such a tree is to produce the '
         'evidence that comes to the answer; a child handed a proposed answer is no longer finding it. A '
         'child is handed an answer only when checking that answer is its work, and then by reference to the '
         'record that states it.\n'
         '\n'
         'Finding. The annotation root takes a bare sequence; its form admits no proposed annotation, and '
         'the heads below it start the same way: feature calling and organism identification on the scope '
         'and the records already held for it (what each returned before; feature calling also the organism '
         "head's classifications), with nothing required of the sequence's kind; the annotation finder on "
         'one feature record, finding its candidate annotations itself. The literature chain hands its '
         'strategy no search, paper or source: it writes its own searches.\n'
         '\n'
         'Checking, the other choice. Claims are made by the head that found the annotation and returned; '
         'the root commissions the experimental-activity head on one claim, whose form has the field for it, '
         'and the chain below carries that claim by reference to every leaf, each extraction being for it. '
         "Only that claim's sheet states travel with it.\n"
         '\n'
         "No guess without ground. The page's vocabulary lets a commissioner say the evidence is in a table "
         'or in passages; the search sends evidence_location_unknown, since it has not read the paper. The '
         'page sends each leaf the relation the claim states and no experiment type, since it has not read '
         'the text: the leaf names the method it finds.\n'
         '\n'
         'What is passed of what is known tells the child what not to repeat, not what to conclude: the '
         'articles already examined; for the question-answering find, one need with how earlier runs for it '
         'came out and the findings already kept for it, and not the points or the report. Context that '
         'informs is passed with its strength: the candidate organisms come with their scores and roles, '
         'read by degree. Inside one Episode the same holds for its own first look: think, though it is '
         'given the findings, makes its three outlines from the question and what the parent passed beside '
         'the evidence, never from the evidence.',
 'seen_in': (('episodes/gene_annotation/messages/read_from_parent.py',
              "the root admits a scope and records only: no proposed annotation, and the commissioner's "
              'message is not read'),
             ('episodes/gene_annotation/task.py',
              'choices: the annotation finder is offered on feature records and claim checks on claims the '
              'heads returned; the root makes no claim and proposes no annotation'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              'feature_calling and organism_identification on the scope and what they returned before '
              "(feature_calling also the organism head's records), no proposed answer; "
              'sequence_homology_evidence on one feature record with no proposed annotation and the '
              'candidate organisms as context; experimental_activity_evidence on one claim, by reference, '
              "with that claim's sheet only"),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'passed_down: the leading taxon, the vaguer candidates on its lineage and the leading rival, '
              'each with its score and role, so the receiver reads them by degree'),
             ('episodes/gene_annotation/feature_calling/messages/read_from_parent.py',
              'nothing about the sequence is required: not its kind, a feature or a name'),
             ('episodes/gene_annotation/organism_identification/messages/read_from_parent.py',
              'a scope and, optionally, records that bear on it, passed by reference: the commission names '
              'no candidate taxon'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              'a subject, never a proposed annotation; the candidate organisms admitted as context'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              'of the candidate organisms each child is passed only the leader, for its claim step'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              "the checking head's form takes the proposed annotation: the answer to check is the "
              'commission'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/read_from_parent.py',
              'no search, paper or source is given: the chain finds them'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/msg_to_child.py',
              'the articles already examined are passed so they are not offered again'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/msg_to_child.py',
              'the objective is evidence_location_unknown: the search has not read the paper'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/read_from_parent.py',
              'OBJECTIVES: the vocabulary has values for where the evidence lies, for a commissioner that '
              'has ground to say it'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/msg_to_child.py',
              "the claim's relation and the claim by reference, no experiment type; the objective "
              'find_applicable_evidence'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/read_from_parent.py',
              "the leaf names the method from the types the claim's relation allows"),
             ('episodes/answer_question/messages/msg_to_child.py',
              'find is sent the question, one need, how earlier runs for it came out and the findings '
              'already kept for it; think is sent the evidence it writes from'),
             ('episodes/answer_question/find/task.py',
              'the findings the parent already holds for the need are shown with the words that finding them '
              'again adds nothing'),
             ('episodes/answer_question/think/task.py',
              'go: the first ask shows the question and what the parent passed beside the evidence, and asks '
              'for three outlines made without it')),
 'leads_to': (('episodes/lessons/gene_annotation/starting_from_the_bare_input.py',
               'how the root itself takes its input as a bare string with nothing assumed of its kind, and '
               'why its yield estimator takes no target or maximum from the assignment'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/commissioned_on_a_subject_with_no_proposed_answer.py',
               'the finding side inside one child: a candidate enters only on evidence the child obtains, '
               'and the candidate organisms it is passed set the situation its searches are forecast in '
               'without restricting a choice'),
              ('episodes/lessons/gene_annotation/what_each_child_is_told.py',
               'how the root writes each commission: facts by code, and the one choice of which candidate '
               'organisms to tell left to its model'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_claim_tester_that_sends_rounds.py',
               'the checking side: an Episode handed one claim, which makes no candidates of its own and '
               'chooses each go whether to send another literature round'),
              ('episodes/lessons/answer_question/think/three_outlines_made_without_the_evidence.py',
               "the same rule inside one Episode's first look: three outlines asked for from the task alone, "
               'before any evidence is shown'))}
