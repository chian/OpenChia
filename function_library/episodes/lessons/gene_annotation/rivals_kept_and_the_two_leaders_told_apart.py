LESSON = {'topic': 'Competing candidates kept as rivals and never removed, each test paid by how far it moves the two '
          'leaders apart, and the choice between rivals left to the score of the whole answer',
 'use_when': 'several possible answers compete for the same place (which organism, which function, which '
             'feature lies on these letters) and the work is to find which one holds: no possibility should '
             'be lost, yet tests should go where they decide between the leading ones; also for deciding '
             'when a credit for separating the leaders is the wrong credit',
 'files': ('credit.py',
           'goal.py',
           'task.py',
           'messages/final_to_parent.py',
           'messages/internal_summary.py',
           'messages/read_from_parent.py'),
 'says': 'Where several possible answers compete for the same place and the work is to find which one holds, '
         'keep every candidate that positive evidence admits, never remove or lower one for having a rival, '
         'and pay each further test one differential: the absolute difference between how far it moved the '
         "leading candidate and how far it moved the leader's highest rival, among the listed candidates "
         'that test can measure. Keeping every candidate loses no possibility; paying only the leading pair '
         'sends the work to the comparison that decides the answer and spends no time on candidates that may '
         'not matter. Choosing between rivals is left to the code that scores the whole answer at the top, '
         'recomputed from everything held.\n'
         '\n'
         'Why each part. A candidate enters only on positive evidence, because one tested only to be found '
         'negative was never a real possibility; it earns its own score at entry, so finding a better '
         'possibility earns more than finding a weak one. With one candidate there is nothing to tell apart, '
         'so nothing is paid. The pair must undergo the same test: a test of one candidate alone earns no '
         'differential, which draws the Episode to apply the same test to both and to choose tests whose '
         'results differ. A test that moves both alike earns nothing however strong it is; where a test can '
         "lower a score (an alignment's value can be below zero), one that lowers the leader and leaves the "
         'rival earns the size of the drop. A rival is a competitor, not a verdict: two overlapping genes of '
         'a virus may both stand, so neither is taken off.\n'
         '\n'
         'The path, in the three heads that use it. (1) What a rival is is settled first, by what the '
         'candidates are. Annotation names (sequence homology): any two listed candidates are a pair, and '
         'names of one function are joined first, so that the two leaders are two different functions and '
         'not two spellings of one. Taxa (organism identification): a taxon and its ancestor are never '
         'rivals, only support; the pair is the leader and the best candidate off its lineage. Feature calls '
         '(feature calling): only slots of a type a stretch is made into compete, and two are rivals when '
         'they share enough letters and are neither one slot nor nested; a domain or a regulatory element is '
         'listed with no rival. (2) Which candidates a test measures is settled by what the test can speak '
         'of, and the heads differ here: an organism index measures every candidate whose part of the '
         'taxonomy it holds, so one that finds nothing for the rival moves it by zero and that separation is '
         'paid, while a virus index says nothing for or against a bacterium; a feature test measures the '
         'slots of the kinds it can speak of; in the homology head a test measures the candidates it gives a '
         'value, so a database search measures the products its hits name, and an alignment or a clustering '
         "every group of its plan, a group with none of its sequences in the target's cluster included. (3) "
         'The tests are gone through in the order they came: the pair is taken from the scores before the '
         "test, the test's moves are added, and only then are the candidates it admits listed, so a "
         "candidate's rise from nothing is paid once, as its entry, and never as a differential (the same "
         'test can still earn the differential of two candidates listed before it). In the homology and '
         'organism heads scores add, so a test moves a score by its weighted value (over taxa, the weighted '
         "bits along the candidate's lineage); in feature calling a slot's score is S / (S + 1) of its "
         'support, with that of the slots within it, so a test moves it by the rise of that value, which is '
         'less each time the same call is supported again. Credit is the entries plus one differential a '
         'test (in feature calling also the rise of support of listed calls and what claims waiting for a '
         'call earn; in organism identification also the halves of waiting claims); a repeat earns nothing, '
         'and nothing is subtracted, so it never falls, except that in feature calling a later call that '
         'joins two slots into one takes back, once, the entry the second had earned. (4) The most possible '
         'gain of every offered step counts one differential besides its entries. In the homology and '
         'organism heads it is counted only while two listed rivals the step can measure exist, so the '
         'forecast and the stop rule see when no test can separate the leaders any more; it is at most the '
         "sheet's weight where a test's values lie between 0 and 1, and for an alignment or a MetaCATS "
         'report it is bounded by the most and least values its candidates can take. In feature calling '
         "every step's most possible gain adds one weight for the differential whether or not two rivals are "
         'listed. (5) The deciding model is shown what it can act on: in feature calling the counts of the '
         "calls and only the calls with a rival, each with its rank and its rivals' ranks; in organism "
         'identification the leader, its rival and the deepest taxon they share; in the homology head the '
         "candidates with their scores, and the credit's rule in the words of every action that earns it. "
         '(6) What goes up keeps the rivals: every feature call with its rivals and the facts of the letters '
         'they share; every candidate taxon with the leader, the rival and the taxon they share; every '
         "candidate annotation with its score, each test's differential, and the claims made from the two "
         'leading annotations. (7) Above the heads the rivals are still used: the root passes a head the '
         'leading organism, the vaguer taxa on its lineage and its rival; the leading organism and its rival '
         'each support their own genetic code, at their own score, in the sheet of feature calls; and the '
         'whole answer chooses between rival feature calls by code, the highest term first, keeping the one '
         "not chosen with the rival it lost to. The root's own credit has no differential; its model is told "
         'to spend its expensive steps where they tell the leading annotations apart.\n'
         '\n'
         'When this credit is the wrong one. It answers a sheet of possible answers for one place, where '
         'every test result stays and adds to what is held. Where candidates are nested, a finer one and the '
         'one above it are not rivals: their support adds up on one lineage and the finer earns what it '
         'adds. Where runs are each made under a different assumed value of something the subject can only '
         'have one of (a gene finder run under one genetic code or another), the runs are alternatives, not '
         'rivals measured by one test: only the value its tests support most counts, the others are set '
         'aside, and another value gains only by being the better one; in the same way the tests of one '
         'dataset earn their best test credit once. Where an Episode is given one claim to check, there are '
         'no rivals to separate: its credit is the rise of the strongest evidence in each independent group, '
         'support and opposition alike. Where all the parts of an answer belong in it together, as the '
         "points of the answer_question example's think, credit counts how many are accounted for; where "
         "whole answers replace each other, as that example's reports do, credit rises only when a report "
         'handed in is better than the best before it, and a worse one adds nothing and takes nothing away.\n'
         '\n'
         'Fixed numbers. "The top two" is where the measure is defined, not a choice taken from an Episode: '
         'the leaders are fixed by the scores before the test, a tie broken by a fixed order (the '
         "candidate's key; the finer taxon, then the lower id; the outer type, then the call made first). "
         "The sheet weights, one over each sheet's typical strong value, make a typical strong result of any "
         'sheet worth about 1, so differentials on different sheets compare; in a clustering a pair counts '
         'only as much as its weaker side, n / (n + 4) of its n sequences. The cuts that make two feature '
         'calls rivals (60 shared letters, or more than half of an RNA gene) are cuts inside scoring code, '
         'taught with them. The two leading annotations a feature call is scored with and claims are made '
         'for are picks defined on the leaders. None of these takes a decision from an Episode.',
 'shows': 'from function_library.grading.differential_credit import differential_credit\n'
          '\n'
          'admit = [{"test": "pairwise:blastp@s1", "candidate": "A", "value": 0.6},\n'
          '         {"test": "pairwise:blastp@s1", "candidate": "B", "value": 0.5},\n'
          '         {"test": "pairwise:blastp@s1", "candidate": "C", "value": 0.2}]\n'
          '# A later test moves the leader A by 0.8 and B by 0.1: it earns 0.7 for telling the two leaders '
          'apart.\n'
          'apart = admit + [{"test": "pairwise:blastp@s2", "candidate": "A", "value": 0.8},\n'
          '                 {"test": "pairwise:blastp@s2", "candidate": "B", "value": 0.1}]\n'
          'held = differential_credit(apart)\n'
          'assert [(row["pair"], round(row["difference"], 3)) for row in held["differentials"]] == [(["A", '
          '"B"], 0.7)]\n'
          '# The third candidate is kept with its score though it leads nothing.\n'
          'assert sorted(held["scores"]) == ["A", "B", "C"]\n'
          '# A test that moves both leaders alike earns no differential, however strong it is.\n'
          'alike = admit + [{"test": "pairwise:blastp@s2", "candidate": "A", "value": 0.9},\n'
          '                 {"test": "pairwise:blastp@s2", "candidate": "B", "value": 0.9}]\n'
          'assert differential_credit(alike)["differentials"][0]["value"] == 0.0\n'
          '# Moving the third candidate earns nothing: only the top two of those the test measures are a '
          'pair.\n'
          'third = admit + [{"test": "pairwise:blastp@s2", "candidate": "A", "value": 0.5},\n'
          '                 {"test": "pairwise:blastp@s2", "candidate": "B", "value": 0.5},\n'
          '                 {"test": "pairwise:blastp@s2", "candidate": "C", "value": 0.0}]\n'
          'assert differential_credit(third)["differentials"][0]["pair"] == ["A", "B"]\n'
          'assert differential_credit(third)["differentials"][0]["value"] == 0.0\n'
          '# Here a test measures only the candidates it gives a value: one that names only the leader has '
          'no pair.\n'
          'assert differential_credit(admit + [{"test": "pairwise:blastp@s3", "candidate": "A", "value": '
          '0.8}])["differentials"] == []\n',
 'runs': 'python',
 'seen_in': (('grading/differential_credit.py',
              'lead_pair() and differential_credit(): the plainest form; per test the pair is the top two by '
              'score before it among the listed candidates it measures, the test earns |d_A - d_B| for that '
              "pair and nothing for any other, a candidate's rise in the test that admits it is paid as its "
              'entry and never again as a differential; test_max_potential(): one differential, at most the '
              "family's weight, only with two listed candidates measured; msa_test_max_potential() and "
              "metacats_test_max_potential(): the one differential bounded by the candidates' own most and "
              'least values; cluster_evidence(): a pair weighed by its weaker side'),
             ('grading/candidate_measurements.py',
              '_database_search() and _read(): in the homology head a test measures the candidates it gives '
              'a value, so a search measures the products its hits name; candidate_table(): every admitted '
              "candidate stays a row, the highest score first, beside the differentials, and the target's "
              'credit is grouped_credit over the joinings held'),
             ('grading/taxon_candidates.py',
              'nested() and lead_rivals(): a taxon and its ancestor are never rivals, the pair is the leader '
              'and the best candidate off its lineage; measurable(): a test measures what its database '
              'holds, so silence there is a zero move; target_table(): the differential taken before the '
              "test's entries, a finer candidate earning only what it adds; taxon_table(): leader, rival and "
              'the taxon they share'),
             ('grading/feature_candidates.py',
              'rivals() and lead_rivals(): only competing types, enough shared letters, neither one slot nor '
              'nested; overlap_facts(): the facts of the shared letters kept with the pair, nothing lowered; '
              'target_table(): the same differential beside the support and claim credits; ALTERNATIVES and '
              'held_readings(): runs under different genetic codes are alternatives, not rivals, and only '
              "the best supported counts; expected_readings(): the organism's leader and its rival each "
              'support their own code'),
             ('episodes/gene_annotation/sequence_homology_evidence/goal.py',
              'GOAL: a candidate found with positive evidence earns its score, applying the same test to '
              'listed candidates earns by how differently they respond'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              "credit(): the candidate table's credit, counted as soon as a graded sheet is held; "
              "found_max_potential(): every step's bound carries one differential of the top two; "
              'grouping_room(): what a joining can add to it'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'CREDIT_TEXT: the rule in words, in the description of every action that earns it; decide(): '
              "the candidates with their scores and the organism's leader and rival"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              "DIFFERENTIAL_FORM: each test's pair and what it earned; candidates with their scores; claims "
              'made from the two leading annotations'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              'ORGANISM_ROLES and organism_candidates: what the head receives of the organism, the leader, '
              'the vaguer candidates on its lineage and the rival, each with its role and score'),
             ('tools/annotation_settling.py',
              'settle_annotations(): names of one function are joined before the leaders are read, then '
              'claims are made for the two leading annotations'),
             ('episodes/gene_annotation/organism_identification/goal.py',
              'GOAL: rivals are calls that are not nested; a classification earns by how differently the two '
              'leading rivals respond to it'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              "credit(): the taxon table's credit; max_potential(): one new test's bound, its differential "
              'only with two listed rivals the database can measure'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'INSTRUCTIONS and decide(): candidates with leader_taxon_id, rival_taxon_id and '
              'agreed_taxon_id, which say how far the placement is settled'),
             ('episodes/gene_annotation/organism_identification/messages/final_to_parent.py',
              'every candidate taxon goes up with the leader, its rival and the deepest taxon they share'),
             ('episodes/gene_annotation/feature_calling/goal.py',
              'GOAL: how well the leading candidates that compete for the same letters are told apart; '
              'nothing found is removed'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'FeatureDifferentialCredit: a rival is a competitor for letters, not a verdict; the '
              'differential of the two leading rival slots; each max potential adds one differential, at '
              'most the weight'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'feature_calls_view(): the decision sees counts and only the calls with a rival, with ranks; '
              'INSTRUCTIONS: a search that could tell two competing calls apart'),
             ('episodes/gene_annotation/feature_calling/messages/final_to_parent.py',
              'every feature call goes up with its rivals and the facts of the letters shared, and '
              'rival_rank; no row removed or lowered for having one'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'passed_down(): the leading organism, the taxa on its lineage and its rival go to a head; '
              'genome_annotation(): each call takes the better of its two leading annotations, rival calls '
              'are chosen between by term, the one not chosen kept with lost_to'),
             ('episodes/gene_annotation/messages/final_to_parent.py',
              'GENOME_FEATURE_CALL_FORM: chosen and lost_to, so the rival not chosen is still returned'),
             ('episodes/gene_annotation/task.py',
              "INSTRUCTIONS: the root's credit is made of the heads' credits, with no differential of its "
              'own; its model is told to spend expensive steps where they tell the leading annotations '
              'apart'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'the other circumstance: one claim to check, no rivals, credit the rise of the strongest '
              'evidence per independent group'),
             ('episodes/answer_question/think/credit.py',
              'the other circumstance: points that all belong in the answer, credit by how many are '
              'accounted for'),
             ('episodes/answer_question/credit.py',
              'the other circumstance: whole reports that replace each other; only the best report handed in '
              'counts, and a worse one adds nothing and takes nothing away')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/credit_for_admitting_and_separating_the_leading_two.py',
               'the credit in its plainest form, as a single point: an entry on positive evidence and one '
               'differential per test'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/joining_names_counts_by_its_best_reading.py',
               'how names of one function are joined so that the two leaders are two different answers, and '
               'why the credit takes the highest reading'),
              ('episodes/lessons/gene_annotation/feature_calling/rivals_kept_and_told_apart.py',
               'what makes two feature calls rivals, and how many letters they must share'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'how the most each offered step can add is proved from where the candidates stand, with one '
               'differential besides its entries and a repeat priced at 0'),
              ('episodes/lessons/gene_annotation/organism_identification/nested_candidates_add_up_on_one_lineage.py',
               'the other circumstance, nested candidates: support adds along one lineage and only '
               'candidates on different branches are rivals'),
              ('episodes/lessons/gene_annotation/a_simple_coherence_term_in_the_whole_answer.py',
               'where the rivals kept below are finally chosen between, by the score of the whole answer'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/credit_as_the_strongest_evidence_gained.py',
               'the credit where one claim is checked and there are no rivals'),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'the wider choice between a credit that adds and one that keeps the best, for work where '
               'whole answers replace each other'))}
