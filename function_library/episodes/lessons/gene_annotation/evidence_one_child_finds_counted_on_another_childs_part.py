LESSON = {'topic': "Evidence one child finds that bears on another child's part of the answer: the finder returns it "
          "named by what it is about, the parent's code puts it on that part and counts it there, with no "
          'new commission when it is already graded and a commission of the checking child when it is a '
          'proposition to test',
 'use_when': "one child's work turns up evidence about a part of the answer that a sister child owns (a "
             'search whose hits also say which organism, an annotation whose meaning another kind of '
             'evidence could test, a finding that supports a point another child writes), and a designer '
             'must decide whether that evidence counts by itself, needs the other child to check it, or must '
             'wait for the other child to write it in, and where it is placed, scored and credited',
 'files': ('messages/internal_summary.py',
           'messages/read_from_child.py',
           'messages/msg_to_child.py',
           'task.py',
           'credit.py',
           'messages/final_to_parent.py'),
 'says': 'Let the child that finds the evidence make it, as an automatic step of the go that produced it, '
         'and return it as controlled data named exactly by what it is about (a taxon id with a bit; an '
         "annotation named as found with a predicate and a looked-up molecule). Let the parent's own code "
         'put it on the part it belongs to and count it there, since the parent is the only place where both '
         "children's work is held. Then choose by what the evidence still needs. If it is already a graded "
         "measure of the other part, the parent's code scores it on that part's sheet together with the "
         'records of the child that owns that part, at every go, and that child is not commissioned for it: '
         'the credit is earned where that sheet is scored. If it is a proposition that only the other '
         "child's own kind of work can test, the parent's code places it on its line and offers checking it "
         'as a step to every child that can check its kind; the checker is told the proposition and not '
         "where it belongs, and what it returns lands on that same line by code. If the other child's part "
         "is text that child writes, the evidence reaches the answer only through that child's next "
         'commission and counts only where its writing cites it for the part it was sought for.\n'
         '\n'
         "Already graded: taxon claims. Every database search, in feature calling's search child and in the "
         "sequence-homology head's search child, keeps on the go that fetches and grades it the taxa its "
         "hits name, one claim per taxon, its bit the closeness of the taxon's best hit times the share of "
         'the searched sequence it covers, as a source of its own on the searched sequence (or, when that '
         'was translated or cut from another, on the sequence it came from). The searching child needs to '
         'know nothing of the organism: its own sheet has no reader for that source and passes it over; it '
         "fills the field and the parent's code scores it. The claims go up among the graded records each "
         'search child returns, which its head gathers into the records the root selects of it. The root '
         "reads none of the organism head's verdict, only its credit, its records and the most its remaining "
         'runs could add; at every go it computes the sheet of candidate taxa itself, with the same function '
         "the organism head uses, over the organism head's graded classifications and every taxon claim "
         "source feature calling or the sequence-homology head returned, and that sheet's credit, not the "
         "organism head's returned credit, is the organism's credit in the root's credit, so that a claim "
         "another head's search kept earns there: the organism head's own credit counts only what it holds. "
         'A claim adds its bit to every candidate that is its taxon or lies inside it and never opens a '
         'candidate. The root reads the classifications first and the claim sources after them, so there a '
         "search's claims earn by how differently they move the two leading rivals, and half a claim's "
         "weighted bit, once, while it waits finer than a listed candidate; the share of a later candidate's "
         'entry that the scoring function pays a claim held before it does not arise at the root. With only '
         "the organism head's records the root's sheet and credit are what that head reported. The root's "
         'model is told that taxon claims add to the candidate taxa by themselves.\n'
         '\n'
         'A proposition to test: annotation claims. Two heads have to score the same annotations, or the '
         "root's line has nothing to merge across kinds of evidence. So the sequence-homology head, by code "
         'after every go that changes its candidates (a pairwise comparison, a profile scan, a database '
         'search extracted, an alignment, a clustering), turns each of the two leading annotations of each '
         'protein that has none yet into claims: hypothesis records that the protein binds, catalyzes or '
         "transports one looked-up molecule, the system's ordinary form that any head able to check the "
         'predicate reads as it reads a proposed annotation. Claims are made in the head that finds the '
         'annotation and passed up; the root makes none, since making them is not one of its decisions. The '
         'head returns them when selected, each with the annotation it was made from named exactly as in its '
         "finding; the root's reader adds the feature record. The root's code puts each claim on the line of "
         "the annotation it was made from, on that claim's own feature call, and a claim whose annotation no "
         'head names any more keeps a line of its own once a head has checked it; it offers each claim to '
         'every head whose claim contract lists its predicate. Which claim is checked, and how often, is the '
         "root's model's choice, as every step is: it is shown each claim with its annotation, told that a "
         'check takes hours, and told that a claim the leading annotation makes and its rival does not is '
         "worth more. The checking head is commissioned on one claim by reference, with the claim's records "
         "in custody and, of sheet states, that claim's own only, and knows nothing of lines; it returns its "
         'scores keyed by the claim (status, support, opposition, a number of unknown status left out, never '
         "written as 0). The root's reader makes them claim rows; its code sums the support and the "
         "opposition of a line's claims of known status into that head's row on the line, and the line is "
         "scored over every head's row by the offset product, so the checking head's evidence and the "
         "finding head's score of one annotation multiply. The checking head returns its credit as a rise "
         "since the sheet it was given, which the root adds to that axis's credit; the axis credits multiply "
         "feature calling's base, so a check can raise nothing before an organism and a feature are "
         'credited. All claim checks are one kind of step and share one forecast; one check of one claim is '
         'a noisy sample and says little about the next.\n'
         '\n'
         "The other choice: a part the other child writes. In answer_question find's findings bear on the "
         'points think works out, but the answer is the report think writes from the findings. So the '
         "parent's code ties each finding to the point of the goal it was found for, think is passed every "
         'finding when it is commissioned again and writes sections that cite them, and the credit counts a '
         'finding for its own point only, when a section written for that point in the report handed in '
         'cites it, and not when its quoted words are those of a finding already counted, so the size of the '
         'outline and findings found again move nothing. Use code placement where the other part is scored '
         "from records; use the other child's next commission where the other part is made of what that "
         'child writes.\n'
         '\n'
         'Fixed numbers. Claims are made for the two leading annotations, the ones the checks are spent to '
         "tell apart; it is a count inside automatic code, and which claims are checked stays the model's "
         "choice. The divisor 2 of tanh((support - opposition) / 2) on a line is the one the checking head's "
         "own sheet uses, so one claim's row on the line is exactly that head's scalar. The bits of one "
         "search's taxon claims sum to at most 1, which the bound of the most a test can add needs; the half "
         'paid to a finer waiting claim and the weight 1 of the taxon claim sheets are constants of scoring '
         'code, the weight a setting to be tuned. No decision of an Episode turns on any of them.\n'
         '\n'
         'What is passed over. A claim whose annotation sits on a feature call that feature calling no '
         'longer calls has no line and stays recorded. A taxon claim at a taxon the taxonomy does not hold '
         'adds to nothing and is listed with that reason, not guessed. A claim line with no row of known '
         'status has status unknown and no score.',
 'shows': 'from function_library.episodes.answer_question.credit import established\n'
          'summary = {"findings": [{"id": "F1", "point": "P1", "goal": "G1", "quote": "X lowered Y by half", '
          '"bears": 0.8}]}\n'
          '# a finding counts for the point it was found for, when a section written for that point cites '
          'it\n'
          'assert established(summary, [{"point": "P1", "cites": ["F1"]}]) == {"P1": 0.8}\n'
          '# cited in a section of another point it counts nothing\n'
          'assert established(summary, [{"point": "P2", "cites": ["F1"]}]) == {}\n',
 'runs': 'python',
 'seen_in': (('tools/blast_claim_keeping.py',
              'keep_taxon_claims, and keep_blast_claims calling it in the same transaction: the taxa a '
              "search's hits name kept as a source of their own provider (TAXON_PROVIDER) on the searched "
              'sequence, or on the sequence its mapping leads back to; the sheet of feature calls has no '
              'reader for it'),
             ('grading/search_taxon_claims.py',
              'search_taxon_claim_sheet and claim_bits: a claim is a taxon id and a bit (closeness times '
              "share covered, one search's bits summing to at most 1); whoever keeps it needs to know "
              'nothing of the taxa; read_search_taxon_claim_sheet: the reader the sheet of candidate taxa '
              "calls, one row per claim with what the search's database covers"),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              'extract: fetch, grade and keep the claims in one go; nobody chooses whether the taxon claims '
              'are kept'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/task.py',
              'extract: fetch and grade, keep the taxon claims, settle the annotations (claims of the two '
              'leading ones), one go'),
             ('episodes/gene_annotation/*/*_bvbrc_blast/messages/final_to_parent.py',
              'graded_refs: the graded records of the extract, the taxon claim source, its sheet and its '
              'data-product row among them, which the head gathers'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              "committed: each search child's graded_refs gathered, the taxon claim sources among them"),
             ('episodes/gene_annotation/feature_calling/messages/final_to_parent.py',
              'record_refs, selectable: the committed records, the taxon claim sources among them, which the '
              'root holds'),
             ('tools/annotation_settling.py',
              'settle_annotations: after a go that changes the candidates, by code, claims for each of the '
              'two leading annotations that has none'),
             ('tools/claim_generation.py',
              'generate_claims and the module text: a claim is a hypothesis record any head that checks its '
              'predicate reads as a proposed annotation; PREDICATES binds, catalyzes, transports; every '
              'molecule a looked-up name; the trace tells the head which annotations it made claims for'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'pairwise_blast and profile_scan: grading then settle_annotations in the same go'),
             ('episodes/gene_annotation/sequence_homology_evidence/*/task.py',
              "every go of the head's children that changes the candidates (commit of a clustering, extract "
              'of an alignment or of a comparison of groups) settles the annotations too'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              "claims: read from the claim tool's traces, each with the annotation it was made from and its "
              "records closed under naming; committed: each child's graded_refs gathered, the taxon claim "
              "sources of the head's searches among them, returned as committed_record_refs"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'CLAIM_FORM and the selectable claims: the annotation named as in the finding, a predicate '
              "from a fixed list, the molecule's looked-up name and kind, the records a checker is given"),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              'SELECTION: the root asks the homology head for its claims and every head for its records; '
              "experimental_activity_evidence: commissioned on one claim by reference, the claim's records "
              "in custody, that claim's sheet states only; organism_identification: no claim is passed down, "
              'the root scores them itself'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'sequence_homology_claims and CLAIMS: the claims with their feature record; '
              "experimental_activity_rows and CLAIM_ROWS: the checker's scores become claim rows keyed by "
              'the claim; organism_report: of the organism head only credit, records and '
              "remaining_max_potential, never its candidate taxa; CREDIT_RETURNED: the checker's credit is a "
              'rise'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              "taxon_sources and organism_table: the root's sheet of candidate taxa over the organism head's "
              'classifications first and then the taxon claim sources feature calling and the '
              "sequence-homology head returned, its credit replacing the organism head's returned credit; "
              "on_line, claim_axis_row and scoring_sheet: each claim's row put on the line of the annotation "
              "it was made from and merged with the finding head's row by the offset product, orphan claims "
              'keeping a line; internal_summary: a rise added per commission to the axis credit'),
             ('grading/taxon_candidates.py',
              'taxon_tests and target_table: tests read in the order of the sources given; a claim is read '
              'only for a sequence of the scope, adds to every candidate that is or lies inside its taxon, '
              'never admits one, earns by the differential of the two leading rivals and half its weighted '
              "bit once while it waits finer; with no claim held the sheet is the organism head's own"),
             ('episodes/gene_annotation/organism_identification/credit.py',
              "held_table and credit: the head's sheet and credit are taxon_candidates.taxon_table, the same "
              "function the root's organism_table calls, so one table serves the head and the root"),
             ('episodes/gene_annotation/task.py',
              'CLAIM_CHECKERS and choices: each claim offered to every head whose contract lists its '
              "predicate; claim_view and history; INSTRUCTIONS: claims are not the root's to make, taxon "
              'claims add to the candidates by themselves, spend checks where they tell the leading '
              'annotations apart'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              "proposed_annotation_ref: the checking head's form takes the claim as what it evaluates"),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/final_to_parent.py',
              'final_to_parent: its scores and row features keyed by the claim and the sheet states; it '
              'makes no claim and names no line'),
             ('literature/literature_finding_forms.py',
              'SCORE_FORM: assertion_ref, status, support and opposition, a number of unknown status left '
              'out rather than written as 0'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'credit: the rise of the strongest evidence over the sheet it was given, which the root adds '
              'to the axis credit'),
             ('episodes/gene_annotation/credit.py',
              "root_credit and hypervolume: the organism's credit (the root's own sheet) multiplies "
              "everything, the axis credits multiply feature calling's base; max_potential: a check can "
              'raise nothing before an organism and a feature are credited'),
             ('episodes/gene_annotation/yield_estimator.py',
              'all claim checks one kind of step sharing one forecast; one check of one claim is a noisy '
              'sample and says little about the next'),
             ('episodes/answer_question/messages/internal_summary.py',
              'each finding find returns is tied by code to the point of the goal it was found for'),
             ('episodes/answer_question/messages/msg_to_child.py',
              'think is passed every finding on its next commission, since it writes the report from them'),
             ('episodes/answer_question/think/task.py',
              "the check of think's answer: a section belongs to one point and cites only findings given"),
             ('episodes/answer_question/credit.py',
              'established and MEANING: a finding counts for its own point only, when a section for that '
              'point cites it, and once for the same words')),
 'leads_to': (('episodes/lessons/gene_annotation/a_sheet_the_parent_scores_from_what_several_children_hold.py',
               "the taxon claim case as a single point: the sheet the parent's own code scores over records "
               'several children returned'),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'the arithmetic of that sheet: a claim adding to every candidate on its lineage, the half a '
               "finer waiting claim earns once, and a claim's bit paid at most once"),
              ('episodes/lessons/gene_annotation/claims_made_by_children_and_placed_by_code.py',
               'the annotation claim case as a single point: made by one child, put on its line by the '
               "parent's code, offered to the child that checks it"),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_claim_tester_that_sends_rounds.py',
               'what the checking child does with the one claim it is handed: each go it chooses whether to '
               'send another literature round'),
              ('episodes/lessons/gene_annotation/nest_a_narrower_loop_or_set_kinds_of_work_side_by_side.py',
               'the sister layout this crossing happens in: why work another sister can do goes back up to '
               'the parent, and how each sister is passed only what its own item stands on'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               'the third case: two sisters whose evidence reaches the answer only through the next '
               'commission of the one that writes it'),
              ('episodes/lessons/choose_columns/find_aspects/look_before_choosing_and_let_every_later_step_draw_on_it.py',
               "One child's checked words used by the next child as they stand, so that it need not "
               'search.'))}
