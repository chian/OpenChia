LESSON = {'topic': 'The same evidence is paid once, whatever way it comes back: a repeat priced at nothing and still '
          'offered, tests on the same data earning once by their best, a second run read as a standing '
          'credit replaced or a rise added, and names that may be one answer read at their best joining',
 'use_when': 'designing credit for an Episode whose choices can bring back evidence it already holds '
             '(running the same step again, another analysis of the same data, sending the same child again '
             'on the same item, finding the same thing under another name or address) so that coming back '
             'earns nothing while the choice stays open',
 'files': ('credit.py',
           'task.py',
           'messages/msg_to_child.py',
           'messages/read_from_parent.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/internal_summary.py'),
 'says': 'Credit pays for progress, so a piece of evidence is paid once. For every way the same evidence can '
         'come back, say in the credit what counts as the same, by what was measured (the input, the '
         'settings, the data drawn from, the positions covered, the words quoted), and pay the second '
         'arrival nothing, or only what it improves. Where the choice that brings it back stays on offer, '
         'the credit, and the forecast made from it, tell the Episode it earns nothing. Credit is there to '
         'put the decisions into numbers, so that credit and decisions never fight; a credit that paid the '
         'same evidence twice would make the wasteful choice look like progress. A rerun on different inputs '
         'is a strategy and earns by what it finds; the same run again is a fault of the credit if it '
         'earns.\n'
         '\n'
         'Four ways back, each with its rule.\n'
         '\n'
         '1. The same step again, whose result is determined by its input and settings. It can only return '
         'the same result, so its forecast is zero. Feature calling offers every run and search that can run '
         'now, a repeat included, and prices one whose result is held at 0; the sequence homology head '
         'offers a pairwise comparison or a profile scan of any held sequence and prices one already held at '
         "0, and tells its model so in each step's description. For a run of a tool and for a database "
         'search, what makes it a repeat is a held result: a run that failed holds none, so making it again '
         "is no repeat and keeps its forecast. The head's clustering and MetaCATS commissions, and its "
         'search for the best alignment to commission, count a commission already made as a repeat as well, '
         'even one that brought nothing back, unless its job is still running and is being continued. A '
         'repeat is recognised by what it is, from what the step was given (query, reference and program; '
         'query and profile database; query, program and database; search and candidate set; alignment and '
         "its groups): a job's product is kept with the inputs it used and its settings, and found again by "
         'them. The other design, offering no repeat at all, is in the same tree: the organism '
         'identification head offers only the runs still to be made, and the root offers the annotation head '
         'on a feature record only until it has commissioned it there, and offers feature calling or '
         'organism identification only while that head reports something still to make.\n'
         '\n'
         '2. Another test on the same data. The clusterings drawn from one search are alternatives over one '
         'dataset, and so are the alignments drawn from it (an alignment and a clustering of one search are '
         'two datasets, each earning its own), so a dataset earns once, the largest of its test credits: a '
         "replicate earns 0, one that does better earns what it beats the best by, and a candidate's sheet "
         'value from that dataset is its largest, not their sum. The forecast of a further clustering is its '
         'bound less what the dataset already earned. Where the evidence is a set of positions, only the '
         'positions no earlier report covered earn (a second analysis that confirms only covered positions '
         'adds nothing). The answer question tree does the same with words: a finding whose quoted words '
         'hold, or are held in, those of a finding already counted counts nothing, and the findings of one '
         'paper count once, at the best of them. Keep this apart from support that is independent but '
         'similar (another program calling the same gene, another paper showing the same thing): that is new '
         'evidence and earns, but less each time (S / (S + 1) in feature calling, 1 - 0.5^n in find), never '
         'nothing.\n'
         '\n'
         '3. The same child sent again on the same item. Pass back what it needs to continue, and read its '
         'credit as it is measured. A child whose credit is measured over every record it holds (the '
         'sequence homology head on one feature record, which the root returns to there when it left a job '
         'running; feature calling on the scope) is passed back every record it returned on that item and '
         'returns a standing credit, which the parent puts in place of the last one. A child that is handed '
         'a sheet and paid for what it adds to it (the experimental activity head on one claim) is passed '
         "back that claim's last sheet states and returns the rise over them, which the parent adds. Adding "
         'a standing credit would pay the first run again; replacing a rise would lose it. The parent keeps '
         'the credit per feature record a commission was on and sums over them, so moving to another feature '
         'record adds and overwrites nothing; a commission on a claim names no feature record, so the rises '
         'of every claim add into one. A third design reads no child credit at all: the answer question root '
         'sends find, with the goal, the findings it already holds for it; find counts and sends up only '
         "findings that are new, and the root's own credit counts the same words once.\n"
         '\n'
         '4. Names that may be one answer. When names are joined by a judgment that could later change (here '
         'one model call that sorts the candidate names by what they indicate), keep every joining as a '
         'record, read the measurements under each one held and under none, and let the credit be the '
         'highest of those readings. Each reading never falls and a held joining stays held, so a joining '
         'that makes the two leaders truly different raises the credit, and flipping back and forth without '
         'new evidence earns nothing; a new joining is made only when a held name is not yet sorted. Entries '
         'stay paid once, by name as found. Where several names are joined above, before anyone has rescored '
         'them as one, the root takes the highest score of the members, never their sum, which would count '
         'the same tests twice. Where sameness is a fixed rule and not a judgment (find treats findings '
         'under one address or one title as one paper), code applies it directly and there is nothing to '
         'flip.\n'
         '\n'
         'This lesson adds no number of its own; the numbers on its path are taught in the lessons of their '
         'files.',
 'seen_in': (('episodes/gene_annotation/feature_calling/task.py',
              'search_options() and tool_options(): every selection that can run now is offered, a repeat '
              'included; gene_findings_made() and rna_scans_made(): a repeat is a run whose result is held, '
              'and a failed run holds none'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'the module text and the max potentials: an action already made earns 0 if made again, so its '
              'forecast is zero while it stays offered'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'pairwise_options() and profile_scan_options() offer every held sequence, compared or not; '
              'DESCRIPTIONS and CHILD_DESCRIPTIONS tell the model that a held comparison, scan, search or '
              'alignment would return the same result, so its forecast is zero; CREDIT_TEXT: a repeat earns '
              'nothing'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'found_max_potential(): each repeat priced 0 by what it is (held_comparisons, '
              'held_profile_scans, a graded search, a held alignment product in reusable_alignments, '
              'all_vs_all_commission_keys); msa_refused() and metacats_refused(): an alignment or MetaCATS '
              'report held, or commissioned and not being continued, is a repeat; all_vs_all_value(): a '
              "clustering's bound less the dataset's best so far; max_potential(): a repeat stays 0 under a "
              'grouping, and grouping_room() adds one differential while a real joining is held; credit(): '
              "the candidate table's credit over the groupings held"),
             ('tools/all_vs_all_run.py',
              'commission_keys(): a commission is the search and its sorted candidates, every one made or '
              'graded, the sequences per candidate left out, so the same candidates of the same search again '
              'are a replicate; check_commission(): a candidate set commissioned before is not refused, '
              "because the head's max potential prices the replicate at 0"),
             ('records/data_products.py',
              "the module text, reuse_key and find_reusable(): a job's product is kept with its kind, the "
              'inputs it used and its settings, and the same inputs with the same settings find it held; the '
              "head's metacats_refused() reads a held report this way "
              '(bvbrc_metacats_search.reusable_report)'),
             ('grading/candidate_measurements.py',
              '_held_msa() and _held_cluster(): each test names the search it is drawn from as its dataset; '
              '_held_metacats(): a report measures only the positions no earlier report covered; '
              'held_groupings(): the joinings kept as records; dataset_bests(): what a dataset already '
              'earned, under the lowest reading'),
             ('grading/differential_credit.py',
              'differential_credit(): the tests of one dataset earn their largest test credit once and a '
              "candidate's sheet value from one dataset is its largest; regrouped(), credit_under() and "
              'grouped_credit(): the measurements read under each joining held, and the highest reading '
              'taken'),
             ('tools/annotation_settling.py',
              'settle_annotations(): a new joining is made only when a held candidate name is not yet '
              'sorted, and it is kept as a source record, so a joining once held stays held'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              'sequence_homology_evidence(): the records the head returned on that feature record go back '
              'with the next commission there; feature_calling(): every record feature calling returned goes '
              'back with its next commission; experimental_activity_evidence(): the last sheet states of '
              "that claim go back as sheet_state_refs, never another claim's"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'committed_record_refs: the records its credit reads, which a parent passes back on a later '
              'visit, so its credit continues where it stood'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              'sheet_state_refs: the sheet states the commissioner holds, read from the assignment, empty '
              'for the first run of a sheet'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              'given_sheet_state_refs: the sheet states passed down kept as the sheet this run was given, '
              'beside sheet_state_refs, the sheet as it stands'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'credit(): evidence_gain over the sheet held against the sheet given, so the run returns only '
              'the rise it brought'),
             ('literature/literature_strongest_evidence.py',
              'evidence_gain(): per independent group, the strongest result held less the strongest of those '
              'already on the sheet given'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'CREDIT_RETURNED: for each head, whether its returned credit is standing or a rise, read from '
              "its own credit file; feature_report(): feature calling's credit is a standing credit"),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'internal_summary(): per feature record a rise is added and a standing credit replaces, and '
              'the axis credit is the sum over feature records; the module text: a line takes the highest '
              'score a head gave its members, never their sum'),
             ('episodes/gene_annotation/task.py',
              'choices(): the case where an item done is taken off the list: the annotation head on a '
              'feature record until it is commissioned there, feature calling and organism identification '
              'while their remaining max potential is not 0; resume_action(): the return to the annotation '
              'head on a feature record where it left a job running, the one way it is sent again on the '
              'same item'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'options(): only the runs still to be made are offered (credit.made gives the runs held; a run '
              'that failed holds none and is offered again), and runs the model sets aside are offered no '
              'more'),
             ('episodes/answer_question/think/credit.py',
              'unaccounted(): a goal asked again word for word accounts for nothing more, so asking it again '
              'earns nothing while think may still ask it in other words'),
             ('episodes/answer_question/messages/msg_to_child.py',
              'find is sent earlier_runs_for_this_need and findings_already_kept_for_this_need with the '
              'goal'),
             ('episodes/answer_question/find/messages/read_from_parent.py',
              'already: the findings the parent holds for the need'),
             ('episodes/answer_question/find/messages/internal_summary.py',
              'hold(): a finding kept again is held once; new and distinct: a finding whose quoted words '
              'hold, or are held in, a held one is not new evidence'),
             ('episodes/answer_question/find/credit.py',
              'papers(): findings under one address or one title are one paper, counted once at its best; 1 '
              '- 0.5^n over papers, so a further paper adds less each time and never nothing'),
             ('episodes/answer_question/find/messages/final_to_parent.py',
              'only the new findings, those the parent does not hold, go up as found; findings kept of which '
              'none is new go up as nothing_there'),
             ('episodes/answer_question/messages/read_from_child.py',
              'read_from_child(): of find, its findings, its outcome word and its needs are read, and no '
              'credit'),
             ('episodes/answer_question/messages/internal_summary.py',
              "goals kept once by point and need; every report text handed in kept in tried; find's new "
              'findings appended'),
             ('episodes/answer_question/credit.py',
              'established(): a finding whose quoted words are those of one already counted counts nothing, '
              'so evidence found again moves nothing'),
             ('episodes/answer_question/task.py',
              'go(): a report text is handed in and judged once, on the go after it is written, never again'),
             ('episodes/answer_question/yield_estimator.py',
              'unhanded(): what a report could add is 0 once that text was handed in, whatever came of it'),
             ('grading/feature_candidates.py',
              'the module text, THE CREDIT: independent support of one call earns the rise of S / (S + 1), '
              'less each time and never nothing; what a waiting claim earned is taken off the entry that '
              'later counts it, never paid twice')),
 'leads_to': [('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'How the most each offered step can add is proved, a repeat priced at zero among them.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/only_new_evidence_earns_one_dataset_one_credit.py',
               'The dataset rule, the new positions of a site report and the evidence weight of a '
               'clustering, as this Episode applies them.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/joining_names_counts_by_its_best_reading.py',
               'The readings under joinings in detail, and the room a held joining adds to a forecast.'),
              ('episodes/lessons/gene_annotation/reading_childrens_credits_that_measure_different_things.py',
               'How the parent keeps one running credit from standing and rising returns, per item and per '
               'axis.'),
              ('episodes/lessons/gene_annotation/feature_calling/credit_is_what_the_sheet_gained.py',
               'Support that is independent but similar, in full: S / (S + 1), which adds less each time and '
               'never nothing.'),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'The wider choice between a credit that keeps the best and one that sums what was added.')],
 'shows': 'from function_library.grading.differential_credit import dataset_test_max_potential, '
          'differential_credit, grouped_credit\n'
          'from function_library.episodes.answer_question.find.messages.internal_summary import '
          'internal_summary\n'
          'from function_library.episodes.answer_question.find.credit import credit as find_credit\n'
          '\n'
          '# Tests on the same data: three tests of one dataset earn its best test credit once.\n'
          'first = {"test": "pairwise:p@c1", "candidate": "A", "value": 0.6, "dataset": "search1"}\n'
          'again = {"test": "pairwise:p@c2", "candidate": "A", "value": 0.6, "dataset": "search1"}\n'
          'better = [{"test": "pairwise:p@c3", "candidate": "B", "value": 0.9, "dataset": "search1"},\n'
          '          {"test": "pairwise:p@c3", "candidate": "C", "value": 0.2, "dataset": "search1"}]\n'
          'held = differential_credit([first, again, *better])\n'
          'assert held["datasets"]["search1"]["earned"]["pairwise:p@c2"] == 0.0          # the replicate '
          'earns nothing\n'
          'assert abs(held["credit"] - 1.1) < 1e-12                                       # the dataset '
          'earns its best, once\n'
          'alone = [{k: v for k, v in row.items() if k != "dataset"} for row in [first, again, *better]]\n'
          'assert abs(differential_credit(alone)["credit"] - 1.7) < 1e-12                 # as separate '
          'tests they would add up\n'
          'assert dataset_test_max_potential(0.6, 0.6) == 0.0                             # a test that '
          'cannot beat the best is forecast 0\n'
          '\n'
          '# Names that may be one answer: the highest reading counts, and flipping back earns nothing.\n'
          't = lambda n, c, v: {"test": f"pairwise:p@s{n}", "candidate": c, "value": v}\n'
          'm = [t(1, "A1", 0.9), t(1, "A2", 0.8), t(1, "B", 0.3), t(2, "A1", 0.9), t(2, "A2", 0.9), t(2, '
          '"B", 0.1)]\n'
          'joined = [["A1", "A2"]]\n'
          'assert grouped_credit(m, [joined]) > grouped_credit(m, [])                     # joining honestly '
          'earns\n'
          'assert grouped_credit(m, [joined, [], joined]) == grouped_credit(m, [joined])  # back and forth '
          'earns nothing more\n'
          '\n'
          '# A second run of find on the same need: what the parent already holds is not new and earns '
          'nothing.\n'
          'summary = internal_summary({"already": [{"quote": "X lowered Y by half", "url": "u1"}]},\n'
          '                           [{"kept_of_found": [{"shows": "s", "quote": "X lowered Y by half", '
          '"url": "u1", "title": "T1", "bears": 1.0},\n'
          '                                               {"shows": "s", "quote": "Z rose", "url": "u2", '
          '"title": "T2", "bears": 0.5}]}])\n'
          'assert [f["quote"] for f in summary["new"]] == ["Z rose"]\n'
          'assert abs(find_credit(summary) - (1 - 0.5 ** 0.5)) < 1e-12\n',
 'runs': 'python'}
