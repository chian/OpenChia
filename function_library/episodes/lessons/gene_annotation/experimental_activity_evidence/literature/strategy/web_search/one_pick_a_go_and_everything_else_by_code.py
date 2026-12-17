LESSON = {'topic': 'A triage Episode whose model makes one choice a go, which result of a list to examine next, while '
          'code runs every step that needs no judgement',
 'use_when': 'a list of candidates (search results, files, records) must be triaged one at a time because '
             'examining each one is a long child run; the model should choose only the order, and an item '
             'taken should never come back',
 'files': ('task.py', 'messages/internal_summary.py', 'episode.py', 'goal.py'),
 'says': 'Its model makes one choice and no other: which hit of the search results is examined next. Every '
         'other step is code attached to a unit, with no model asked. On its first go it runs the one query '
         "its parent handed it. When the claim's subject is a protein with a sequence, the next go adds the "
         "papers a database lists for the target's own records. The next has a measuring model, Jev, score "
         "every hit once. And on the go straight after a picked hit's paper was fetched, code commissions "
         'the page on that paper. Only when none of these is owed is the model asked, and the schema it '
         'answers in holds one tool, fetch_search_hit, whose one argument is an enum of the hits not yet '
         'picked, so nothing else can be named. A hit is done once picked, whether its fetch completed or '
         'failed, and a hit whose article a page has examined, in this run or in an earlier run its parent '
         'names, is not on the list. The input list keeps a paper from being opened twice: once an item is '
         'taken it is no longer an option, and no rule or refusal is needed for that. The task never ends '
         'the Episode and no choice says done: when no hit is left it offers nothing, and the stop rule, '
         'told the list is empty, ends it. At each choice the model is shown the claim (its predicate, '
         'subjects and partner), its assignment and the objective its parent wrote, the planning question, '
         "the hits not yet picked with Jev's probability, provider rank, title and description, what each "
         'earlier page brought back (its hit and rank, how it ended, its units, its credit, and how many '
         "findings, scores and leads it returned), each page's returned credit, scores and row features, "
         "which hits came from the database's partial list, every fetch with the provider status of one that "
         'failed, the first eight of its own tool outcomes with their total, the credit definition, the '
         'yield table and the time used. It is shown no forecast for each action, and every action on offer '
         'is the same kind of step, one hit for one page. An answer that does not fit the schema goes back '
         'to the same model, which is shown what is invalid and asked for the same command in a valid form. '
         'That fix judges the form only, never the choice. This shape fits an Episode handed a list to '
         'triage, where each item costs a long child run and the only decision worth a model is the order. '
         "Making or revising the list from outcomes, which here means writing queries, is its parent's work "
         'and needs a different Episode.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/one_query_written_or_one_handed_out_each_go.py',
               'The parent that does the work this shape leaves out: writing and revising queries from what '
               'earlier searches returned, each handed down once by reference.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/one_reading_child_a_go_from_parts_not_yet_read.py',
               'The same shape one level down, where the list is the parts of one paper, three kinds of '
               'reading child are offered, and the grading go also comes before the model is asked.'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'How an answer that does not fit the one-tool schema is put back to the same model, and where '
               'repairing its form ends and judging the choice would begin.'),
              ('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               "The other design, where examining a result is not a child run but a step of the Episode's "
               'own go: search, read a page from a given character, or read on.'),
              ('episodes/lessons/gene_annotation/nest_a_narrower_loop_or_set_kinds_of_work_side_by_side.py',
               'The whole chain this triage is one level of: each level holds one decision at its own grain '
               'and keeps its own list of items, and when a child is nested under the decision it serves '
               'rather than set beside sisters.'))}
