LESSON = {'topic': 'Each option a deciding model is offered is said in plain words: what it can and cannot speak of, '
          'about how long it takes, what comes back, what code does without being chosen, and the limit that '
          'keeps it off the table',
 'use_when': 'writing the instructions and the descriptions of tools and children that the model picking an '
             "Episode's next step reads, when the options differ in reach, cost and what they bring back, "
             'when some cannot run on some items, and when code does part of the work without a choice',
 'files': ('task.py',),
 'says': 'Describe each option to the deciding model in plain words by what its choice turns on: what it '
         'measures, what it can speak of and what it cannot (where its reach stops, what its database does '
         'not hold, what a result of nothing means), about how long it takes, what comes back and what it '
         "earns, what code does in it that is not the model's to choose, and, beside the item an option "
         'cannot run on, the fact and the limit that keep it off the table. The model knows what this input '
         'has turned out to be; the words are what let it judge which option can still change the answer. A '
         'forecast is made from what steps of a kind earned before and does not know this input, so judging '
         "that is the model's part, and the words are what it judges with. A limit that keeps an option off "
         'the table is made apparent beside the item, so the decider sees why it is not offered rather than '
         'seeing it missing.\n'
         'Where each example stands:\n'
         '- Organism identification: the DNA may be from a virus or a cell, near a known genome or far from '
         'all. Its instructions say no tool works at every distance: exact k-mers name the species of a '
         'sequence with a close relative in the index and say nothing of a distant one; the tools that read '
         "the sequence's genes reach distant viruses but stop at family and take minutes; a tool says what "
         'its database holds and nothing of what it does not, so a virus-only index cannot say the DNA is '
         "bacterial and a virus classifier gives a piece of a cell a low virus lineage. Each tool's "
         'description gives its time (seconds, several minutes, a few minutes), and the view shows what each '
         'index and database contains. With these words the model can set aside runs that what is held '
         'already rules out (the virus tools once a bacterial strain is named), which the forecasts alone '
         'would still price as worth their cost.\n'
         "- Feature calling: the gene finder 'compares the sequence with nothing', calls genes in any DNA "
         'and cannot say what a gene does, so a call alone is weak; the RNA family scan says nothing of '
         'protein genes, and finding nothing only means no family of the database matches; a search finds a '
         'part of a feature and says where it ends only when the alignment reaches the end of the known '
         'sequence. Each sequence is shown with whether the search service can take it and the longest query '
         'the service accepts: a longer one gets no search option, and the words say so and that the tools '
         'still take it. Programs are shown with the letters they take and search, databases with what they '
         'hold; an exact repeat is offered and said to earn nothing, a failed run said to be able to earn.\n'
         "- The sequence-homology head: each tool's and child's description says what it does, which fields "
         'of its commission are filled where the message is made and not in the answer, what code chooses '
         '(the sequences of an alignment; the groups of a site test, whose significance level is fixed and '
         "not the model's), what comes back and in what states, how the credit counts it, which database "
         "holds which organisms and that neither holds the other's, what a parked job means and that code "
         'resumes it, and that a result already held would come back the same, so its forecast is zero.\n'
         '- The root: each head is said by what its Episode finds and gives back; that a commission on a '
         'feature call works while other steps are taken and its result arrives later without asking; that a '
         "check of a claim takes hours; that claims are not the root's to make; that a job still running is "
         'not evidence; and that the model cannot end the Episode.\n'
         '- The answer_question parent: two kinds of child, said by what each brings back (think: points, '
         'the report, goals; find: findings with the words that show them and how much of the need they '
         'show, nothing_there, or could_not_look with what its failed searches said), and that handing in '
         'and judging the report is done by code on the next go, with no choice.\n'
         "- find: search brings back pages with a title, an address and a short description and no page's "
         'text; read brings a stated number of characters of one page from a stated character and says how '
         'long the whole page is, so a long page is read in parts; each with its default, which the model '
         'may set otherwise, and search with the most the service gives.\n'
         'Where the other form is right: words say what an option can do; a forecast prices it. Where a '
         'choice commits much time or resources, the forecast is shown beside the words; where it does not, '
         'as with think and find, the words alone are shown. An option that cannot run is not offered at '
         'all, and its limit is said; an option that can run is never refused for what it is forecast to '
         'earn.\n'
         "The fixed numbers shown to the model are the services' and the tools' own, or defaults it may "
         'change, and none takes a decision from it: the 64,000 letters of the longest query the search '
         'service was measured to accept (a longer query is refused at submission, so no such search can be '
         'sent); the 5 results of a search and the 15,000 characters of a read when the model names no '
         "number, which it may change, with the search service's most of 100 results.",
 'seen_in': (('episodes/gene_annotation/organism_identification/task.py',
              'INSTRUCTIONS (what you are shown: no tool works at every distance, a tool says nothing of '
              "what its database does not hold; set_aside), DESCRIPTIONS (each tool's reach and time), "
              'decide (indexes and databases with what they contain and cover)'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'DESCRIPTIONS (what the gene finder and the RNA family scan cannot say, their time), '
              'INSTRUCTIONS (what a search gives; held_sequences with searchable and the limit; repeats earn '
              'nothing), searchable and search_options (no search of a sequence the service cannot take), '
              'decide (programs with the letters they take, databases with what they hold)'),
             ('jobs/bvbrc_job_route.py',
              'QUERY_LETTERS_LIMIT: the longest query the search service accepts, measured; shown to the '
              'model beside each sequence'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'DESCRIPTIONS, CHILD_DESCRIPTIONS, CREDIT_TEXT and PARKED_TEXT: what each tool and child does, '
              'what code chooses, what comes back, how it earns, which database holds what, and why a '
              'forecast is zero'),
             ('episodes/gene_annotation/task.py',
              'INSTRUCTIONS: each head said by what it finds and gives back, how long it takes, what arrives '
              "later without asking, what is not the root's to do"),
             ('episodes/answer_question/task.py',
              'INSTRUCTIONS: think and find said by what each brings back, and the hand-in and judging done '
              'by code'),
             ('episodes/answer_question/find/task.py',
              'INSTRUCTIONS and STEPS: what search and read bring and do not bring, with their defaults and '
              'bounds, from one description that also makes the form and its check'),
             ('web_reading/web_reading.py',
              'RESULTS_AT_ONCE and PAGE_AT_ONCE: the defaults the instructions name, which the model may '
              'change')),
 'leads_to': (('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'the other half of what a decider is shown: the state, made dense by what the choice turns '
               'on'),
              ('episodes/lessons/gene_annotation/organism_identification/one_run_a_go_or_runs_set_aside.py',
               'the choice these words make usable: setting aside the runs that what is held rules out, '
               'which the forecasts would still price as worth their cost'),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               'what the forecast rows shown beside the words hold (max potential, forecast gain, expected '
               'seconds and worth, per situation) and how they are worded to inform the choice without '
               'making it'),
              ('episodes/lessons/gene_annotation/feature_calling/choosing_among_options_that_can_run_now.py',
               "how the answer's form is built only of the options that can run now, so a sequence past the "
               'search limit gets no search option while the words say why'))}
