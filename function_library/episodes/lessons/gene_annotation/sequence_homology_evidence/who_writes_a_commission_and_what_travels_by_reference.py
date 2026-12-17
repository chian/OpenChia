LESSON = {'topic': 'Who writes what a child is told: the deciding model names the child, a small form of fixed '
          'choices is filled where the message is made, and code builds the assignment, naming every record '
          'the child reads by reference',
 'use_when': 'writing what a parent sends a child it commissions: which part a model chooses and which part '
             'code builds, how records, long texts, written queries, shared sheets and running jobs reach '
             'the child without being copied into the message, and when a free-text objective is the right '
             'thing to send',
 'files': ('task.py', 'messages/msg_to_child.py', 'messages/read_from_parent.py'),
 'says': "A commission has three authors. The task's decision names the child, and at most the values that "
         'tell one commission from another, each from a list of what can run now. What else the child is '
         'told is chosen in messages/msg_to_child.py, because choosing what message to pass is the design of '
         'the message, not a decision of the task: a field with one possible value is filled by code, and '
         "the rest is a small form of fixed choices the parent's model fills (filled_form), checked for its "
         "form on the sender's side and asked again until it fits; whether the choice is worth making is "
         "never checked. Code then builds the assignment in the child's own form: the objective is the "
         "parent's own fixed text for that child, the credit units are the parent's, and every record the "
         "child's code reads is named in a record-reference field, with every record it names in turn, so "
         "the child reads it from the store in custody and nothing is copied into the message. The child's "
         'read_from_parent is the only place the assignment is read, and a commission it does not admit '
         'raises there; nothing between the two repairs it. In the annotation tree only controlled data '
         'crosses between Episodes (values of fixed sets, numbers, record references), so no paragraph one '
         'model wrote reaches another but the one kind of objective said below.\n'
         '\n'
         "What travels by reference, by kind: a query the parent's model wrote travels as the reference of "
         'the record that holds it; a stretch of a paper as its source, representation, offset and length, '
         'the text read from the artifact in custody; a sheet that later rounds continue as its state '
         'references; a job a child left running as its handoff, status and closure records, so the next '
         "commission continues it and submits nothing again. What is passed is what the child's code reads: "
         'an axis head gets back the records it returned earlier, so its credit continues from where it '
         'stood, and not the records another axis returned.\n'
         '\n'
         'Where the split falls is circumstance. The sequence-homology head shows it most plainly: its model '
         "answers with a slot only, and the message file fills that child's form (a query, program, "
         'database, service and until; or a held search and two or more of its candidates), shown the '
         "commission the step's max potential is for and what is held of that kind of work, and asks until "
         "only for a new job (a running job's is extracted). Feature calling puts every value into the "
         'decision itself: each offered option is a search on one held sequence with one program that can '
         'run now, the model fills its database, service and until in its answer, and its message file adds '
         "no model text at all. A free-text objective written by the parent's model is right where the child "
         "needs a mission as its objective: the experimental-activity head's model fills the literature "
         "Episode's commission, objective included, the literature Episode writes the strategy's objective, "
         'the strategy one for each search. Where the parent knows nothing the child would not, the '
         'objective is a fixed value and no model text reaches the child: the search hands each page one, '
         'the page hands each leaf one. A tree with no store of records passes the values themselves, cut to '
         "what the child's question needs: the question-answering parent's model chooses think, or find with "
         'goals from those shown, and code writes the whole message (settle, for, asked, given).\n'
         '\n'
         "The bounds in a form (two or more candidates, 2 to 20 sequences of each) are the tools' own "
         'limits; the model chooses inside them, so no decision of an Episode is taken by them.',
 'seen_in': (('episodes/gene_annotation/task.py',
              "action: the root's model answers only with the number of a step; code adds the axis selection "
              "from the root's settings and the feature record or claim the step names"),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              "one function per head: fixed objective, the root's credit unit of the axis, records in "
              "custody (the head's own earlier returns, not another axis's); in sequence_homology_evidence "
              'the one choice of what to tell, which candidate organisms, is a filled form over an enum of '
              'taxon ids, and code copies their rows'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'custody: the feature record the annotation finder is commissioned on, with the protein it '
              'names and every held record that names in turn, which the root passes by reference'),
             ('model_exchange/validity_fix.py',
              "filled_form: the sender's model fills the form, the form alone is checked, and the same model "
              'is asked again shown its answers until it fits'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              'the receiving side: the only place the assignment is read, organism candidates admitted as '
              'rows of a fixed form, a wrong commission raises'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "action: the model answers with the child's slot; code adds the bound resources and the best "
              'commission; CHILD_DESCRIPTIONS tells the model the fields are filled when the message is '
              'made, not in its answer'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              'the plainest case: commission_fields (a child is offered only while its form can be stated), '
              '_filled (one-value fields by code, the rest by the model, until by code for a running job), '
              "_custody (each record with what it names), _continued (a running job's records passed back), "
              "OBJECTIVES (the parent's own text)"),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/messages/read_from_parent.py',
              'the child reads controlled values and references only; a continuation asked to launch again '
              'raises; what is still obtainable is worked out from what was passed back'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/read_from_parent.py',
              "what the child's own model decides (the clustering's tuning) is no field of the commission"),
             ('episodes/gene_annotation/feature_calling/task.py',
              "search_options: the commission's values are chosen in the decision itself, each option one "
              'search that can run now'),
             ('episodes/gene_annotation/feature_calling/messages/msg_to_child.py',
              "code alone builds the assignment: a fixed objective, an empty message, the search's credit "
              "units, records by _custody, a running search's records passed back"),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/msg_to_child.py',
              "the model fills the child's commission, objective included; code checks every subject and "
              'named record is held, then adds the sheet states and the records by reference'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/msg_to_child.py',
              "free text where the child needs a mission as its objective: the model writes the strategy's "
              "objective; the assignment is code's"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/task.py',
              'the model writes a query as a record (write_search) and names it by its reference when it '
              'commissions the search'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/msg_to_child.py',
              'one query by reference: the query text never travels'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/msg_to_child.py',
              'no model text: a fixed objective and the paper by its source and artifact references'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/msg_to_child.py',
              'a stretch of the paper passed as its offset and length, the candidate chosen by the model '
              'from those not yet handed out'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/read_from_parent.py',
              "the chunk's text is not passed: it is read from the artifact passed in custody"),
             ('episodes/answer_question/task.py',
              'go: the model chooses think, or find with the ids of goals shown; nothing else of the '
              "commission is the model's"),
             ('episodes/answer_question/messages/msg_to_child.py',
              'code writes the whole message, settle, for, asked and given, carrying values cut to what that '
              "child's question needs"),
             ('episodes/answer_question/find/messages/read_from_parent.py',
              'ACCEPTS: the pieces the child knows by name; anything else the parent passed is kept under '
              'passed and shown')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/a_child_is_told_a_filled_form_and_code_builds_the_rest.py',
               "The plainest case as a single point: this Episode's form, the commission shown to the form "
               'filler, and which returns it selects from each kind of child.'),
              ('model_exchange/lessons/validity_fix/filled_form/a_model_fills_a_form_that_code_reads.py',
               "The function that asks the sender's model for the form, checks only the form, and asks again "
               'until it fits.'),
              ('episodes/lessons/gene_annotation/feature_calling/commissioning_the_search_child.py',
               'The other split in full: the model chooses every value in its decision and code builds the '
               'whole assignment.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/one_child_sent_round_after_round.py',
               "Where a free-text objective is right: a second model call writes each round's objective from "
               'what the earlier rounds brought.'))}
