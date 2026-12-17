LESSON = {'topic': "What a deciding model reads each go: rebuilt by the Episode's own code from its records, every "
          'line a choice can name or weighs and every line of what was tried in full, the many that no '
          'option is about as counts and measures, and never a cut at a length',
 'use_when': "writing what the model that picks an Episode's next step is shown each go, when what the "
             'Episode holds grows (thousands of items, many runs, long pages, a long record of goes) and the '
             'view must stay readable without cutting text at a number of characters or keeping only the '
             'last few goes; deciding which parts of the state to show as counts and which line by line',
 'files': ('messages/internal_summary.py', 'task.py', 'messages/read_from_child.py'),
 'says': "Build the deciding model's view each go by code, from the records and reports the Episode holds, "
         'and make it dense by what the next choice turns on. Show in full every line the choice can name '
         '(the items an option acts on, with what tells one from another), every line the choice weighs '
         'between (the candidates and annotations held, the claims still waiting) and every line of what was '
         'already tried, with how often and what came of it; show as counts, measures and outcome words the '
         'items that run to thousands with no option about one of them, and every list of record references; '
         'and never cut the view at a length. If the view is still more than the model service takes, read '
         'it in windows, in turn, and carry what the model noted from window to window. Everything useful '
         'for steering the choice is shown and nothing that is not: too much shown makes it hard for the '
         'decider to act wisely, and too little means pass the elements needed, not a blind cutoff. A cut at '
         'a length drops whatever falls past it, which may be the very line the choice needed, and a history '
         'kept as the last few goes hides the big picture: a thing tried and failed drops out of view and is '
         'tried again. So what was tried is kept as a list of what was tried, how many times and how it came '
         "out. What the model sees is each Episode's own decision, made in its internal_summary.py and its "
         'task.py, so each decider is shown what its own choice needs. At the gene annotation root nothing a '
         'model wrote below reaches it, only what its read_from_child.py took as numbers, flags, rows and '
         'references; the answer_question parent takes the points, goals and findings its children wrote, '
         'and its view shows a finding only by its id and in counts.\n'
         'Where each example stands:\n'
         '- The root chooses which head to send on which feature call or claim. A chromosome has thousands '
         "of feature calls, so the sheet's level above is shown per sequence as counts of calls by type, and "
         'the genome annotation as counts per type of calls chosen, annotated and lost to a rival; feature '
         'calling and each evidence head as numbers and flags only, with its credit after each return (the '
         'trend says whether it is still productive) and what one more unit of its credit would add, worked '
         "out by code; the organism head's candidate taxa and placement whole, its waiting taxon claims as a "
         'count. In full: the choices, one line per feature call a step can be taken on, with its type '
         '(which head can take it), positions (where a gap may hold something not yet found), score (how '
         'sure the type is) and strongest database hit (how likely an easy annotation is, fastest points '
         'first), and one line per claim with the annotation it was made from and what it says; the '
         'annotations, line by line, since a claim is chosen to tell the leading annotations apart; and '
         'history, every feature call and claim already sent, with how often and, for a feature call, the '
         'credit earned there. A feature call already sent stops being a choice but stays in history, '
         'because the past is a basis for the next action.\n'
         '- Feature calling chooses one search or tool run on a sequence. Its calls are counted by type and '
         'only those with a rival are listed, each with its rank, since a search that could tell two '
         'competing calls apart is something to choose and no option is about one call without a rival; '
         'every claim still waiting for a call is listed, since a tool run could give it one; each unit is '
         'shown with the count of records it made, not their references; a search still running with its '
         'seconds since launch and still expected, as facts.\n'
         '- Organism identification chooses one run to settle where the DNA is placed, so the candidate '
         'table is shown whole (each candidate, the leader, its rival and the taxon they share, each waiting '
         "taxon claim with a word for why it waits); each run's row carries a few named facts of its result "
         '(the taxon it assigned among them) and its record count, and the taxa themselves are in the '
         'candidate table.\n'
         '- The sequence-homology head chooses a tool or a child whose commission names candidates, so the '
         'candidates are shown line by line with their scores, and each held search with the candidates '
         "admitted from it; its own outcomes and its children's reports are shown with every list of record "
         "references replaced by its count, and a search's list of functions by their number, since the "
         'candidates already hold them.\n'
         '- The answer_question parent chooses think, or find on named goals. Each goal is a line, with the '
         'word of how finding it came out, because find names goals; each point is one line with how many '
         'findings it has, the most any of them shows of it and whether it is written, measured by the '
         "credit's own functions; the findings the report does not cite yet by their ids; the stand-in "
         "judge's reading of the best report handed in, as its score with its range, each question it "
         'answered no with how many versions asked it, and what its score lacks and assumes, not every '
         'answer it gave; and what was done, every run of a child and every hand-in, one line each with its '
         'counts. The same findings are given whole to think, which writes the report from them: the same '
         'data is counted for the decider whose choice does not name one, and given whole to the one that '
         'uses each.\n'
         '- find chooses a search or a read of one address. Every step made is a line with its outcome word '
         'and what it said when it failed, every page a search found is a line (title, address, '
         'description), since a read names one of those addresses, every finding kept is shown with its '
         'words, and the part of a page last brought is shown whole.\n'
         'Where the other form is right: counts in place of lines where the items are many and no option is '
         'about one of them, and lines wherever an option names one or the choice weighs between them; one '
         'view counts what another shows whole, by what its choice does with it. The gene annotation '
         'Episodes send their view as structured data made small by this choosing alone. The answer_question '
         'Episodes render theirs as text that grows as the run goes on and with long pages; when the model '
         "service refuses a request as too long, the view, or the larger of the page's part and what is "
         'known so far, is cut in two and read in turn, one more halving for each refusal, so no size is set '
         'ahead and nothing is left out; the go that was refused counts as nothing done. A request refused '
         'for what its text holds is not cut, since the same text is refused however it is cut. No fixed '
         'number shapes any of these views: no length, no number of lines, no number of recent goes. The one '
         "fixed number shown is in find's refusal of a quote that is not the page's words: the longest run "
         'of it that stands on the page is named, when over twelve words, by its first and last six with its '
         'count of words; the answer refused is shown whole beside it, so the number only names a stretch '
         'the model can see and takes no decision from it.',
 'seen_in': (('episodes/gene_annotation/messages/read_from_child.py',
              "read_from_child and its readers per head: of a head's finding only numbers and flags are "
              "kept, rows are read field by field, and nothing a model wrote reaches the root's summary or "
              'its model'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'internal_summary: rebuilt from every outcome each go; per axis the credit after each return '
              'and, per feature record, how often the head was sent and what it earned (on_feature); the '
              'organism table, scoring sheet and genome annotation worked out by code over the records held. '
              'The summary holds every line; the view chooses what is shown'),
             ('episodes/gene_annotation/task.py',
              'feature_calls_view and genome_annotation_view (counts by type; waiting claims without their '
              'record references), axis_view and feature_view (numbers and flags, credit after each return, '
              'gain_of_one_credit), choices (one line per feature call or claim a step can be taken on, with '
              'what tells it apart), history (every feature call and claim already sent, with commissions, '
              'and for a feature call its credit), decide (annotations line by line; organism candidates '
              'whole, its waiting claims as a count); INSTRUCTIONS: history is the basis for choosing'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              '_finding and internal_summary: every feature call of a sequence kept with its rivals and the '
              'waiting claims, the runs held read from their kept sheets'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'feature_calls_view: counts by type and only the calls with a rival, each with its rank; '
              'decide: own outcomes with a record_count in place of references, every waiting claim, '
              'searches_view with seconds as facts'),
             ('episodes/gene_annotation/organism_identification/messages/internal_summary.py',
              "RESULT_FACTS: a run's row shows a few named facts, the taxa only in the candidate table; "
              '_finding and _waiting: the candidate table with leader, rival and agreed taxon, each waiting '
              'claim with its reason word'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'decide: the candidate table whole, the runs held, own outcomes with a record_count in place '
              'of references'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              'internal_summary: the candidates line by line with their scores, the held searches with the '
              'candidates admitted from each (msa_options), the jobs and products held'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "counted and reported: every list of record references shown as its count, a search's "
              'functions as their number; decide: candidates whole, bvbrc_searches_view with seconds as '
              'facts'),
             ('records/progress_views.py',
              'time_accounting: the measured time shown as recorded, nothing estimated; yield_table: the '
              "estimator's state shown with its credits unchanged"),
             ('episodes/answer_question/messages/internal_summary.py',
              'internal_summary: rebuilt from every outcome; each goal keeps the word of every run made for '
              'it, findings numbered and tied to their point and goal, one history line per run of a child '
              'and per hand-in with its counts, every refusal kept; depth, at and notes of the windows'),
             ('episodes/answer_question/credit.py',
              'bearing and covered: the measures the view shows per point (the most a finding shows of it, '
              "whether it is written citing one) are the credit's own"),
             ('episodes/answer_question/task.py',
              '_body: per point a count, a measure and a flag; goals line by line with their outcome words; '
              "unused findings by id; the judge's score with its range, its questions answered no, what it "
              'lacks and assumes; every go done. view and go: the view read in windows when the service '
              'refuses it whole, read_on with notes, the refused go counted as nothing done'),
             ('episodes/answer_question/messages/read_from_child.py',
              'read_from_child: the parent takes the points, goals and findings its children wrote, and of '
              'find one outcome word; the view then shows a finding only by its id and in counts per point'),
             ('episodes/answer_question/messages/msg_to_child.py',
              'msg_to_child: think is given every finding whole, which the deciding view shows only as '
              'counts per point'),
             ('episodes/answer_question/find/messages/internal_summary.py',
              'internal_summary: every step once with its outcome word and what it said, the pages each '
              'search found, the stretches of each page read, the findings held once, the part brought last '
              'and the read of the part after it'),
             ('episodes/answer_question/find/task.py',
              '_context: every step made, every page found as title, address and description, every finding '
              "with its words; view and go: what is known so far read in windows, the page's part shown "
              'whole or split in two when refused, the larger of the two cut'),
             ('model_asking/windows.py',
              'halves, windows, window_at: a view cut in two once per refusal and shown in turn from where '
              'the last window ended; nothing is cut away and no size is set ahead')),
 'leads_to': (('episodes/lessons/gene_annotation/organism_identification/each_option_said_plainly_by_what_it_can_and_cannot_do.py',
               'the other half of what a decider is shown: the words that say what each option can and '
               'cannot do'),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               "what the view adds when a choice commits much time: each offered step's forecast, shown as "
               'facts that decide nothing'),
              ('outcome_words/lessons/outcome_words/outcome_words/every_step_kept_with_its_word.py',
               'how what was tried is kept from go to go as a list with an outcome word for each step, never '
               'a history cut to the last few'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "what reaches the summary from the children before the view is made dense: the parent's "
               'reading of each return'),
              ('model_asking/lessons/windows/windows/read_in_windows_never_cut.py',
               'how a view the model service refuses whole is read in windows, nothing left out'),
              ('model_asking/lessons/windows/window_at/read_on_and_notes.py',
               'how what the model noted in one window reaches its choice in a later one'))}
