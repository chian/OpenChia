LESSON = {'topic': 'A credit for working out which of several candidate answers is right: each new candidate is paid '
          'its score once, each later test the difference of how it moved the two leaders (never a sum over '
          'every pair); one design built three times, for flat names, nested taxa and located features',
 'use_when': 'an Episode that names possible answers (functions, organisms, located features, causes, '
             'labels) and runs tests that score each of them, and should earn by finding real possibilities '
             'and by tests that tell the leading two apart, not by piling up support; a credit with no fixed '
             'maximum that never falls while the scores of the answers move; choosing who is the rival of '
             'the leader when candidates are flat, nested or located; a test that can measure a long list of '
             'candidates at once',
 'files': ('credit.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': 'An Episode that works out which of several candidate answers is right keeps a table of candidates '
         'scored from graded tests, gone through in the order the tests arrived, and its credit pays two '
         'things. ENTRY: a candidate is listed at the first test that gives it positive evidence and earns '
         'its score then, once. DIFFERENTIAL: every later test earns the absolute difference of its moves of '
         'the two leading candidates listed BEFORE it that it can measure, one pair a test and nothing for '
         "any other pair (if the leader's score moves +0.5 and the second's +0.1, the test told them apart "
         'by 0.4). Every term is fixed once its test is held and is never negative, so the credit has no '
         'fixed maximum and never falls (one variant below is the exception; and since an entry is the '
         "candidate's score when it is admitted, a name's entry would be below zero only if an alignment, "
         'whose values can be, had measured it below zero before anything gave it a value above zero), while '
         'the scores, which rank the answers and are what the Episode returns about them, may move. The '
         'scores are the task score; the credit is the progress.\n'
         '\n'
         'Why each part. A candidate is a possibility only on positive evidence: one tested and found at '
         'zero was never a real possibility, so testing a random answer to show it negative earns nothing '
         '(in all three tables a value or bit of 0 admits nothing). The test that admits a candidate pays '
         'its entry only; its rise from nothing is not paid again as a differential, or a weak candidate '
         "entering under the same test as the leader would earn the leader's whole score. Paying the "
         'difference of moves draws the Episode to apply the same test to the leading candidates and to '
         'choose tests whose results differ: a test that lifts both leaders alike, a repeat that moves '
         'nothing, and a test while only one candidate is known earn nothing. One pair and not every pair: a '
         'sum over every pair of n measured candidates has n(n-1)/2 terms, so a test that names a long list '
         "(a search naming a hundred products) would earn with the square of the list's length rather than "
         'with how well the leaders are told apart, and the most one more test can add would grow the same '
         'way; with the top pair it stays its new entries plus one pair. A rival is a competitor, not a '
         'verdict: nothing is removed or lowered for having one, every possibility stays listed, and the '
         'work goes to the top pair. In all three tables the candidates a test cannot measure are left out '
         'before the leader is picked, so the pair can differ from test to test: for a classifier of viruses '
         'alone it is the two leading viral candidates.\n'
         '\n'
         'Per target. Each sequence is its own table: measurements of different targets are never compared, '
         "and the scope's credit is the sum over targets (math.fsum); every target of the scope has an "
         'entry, with credit 0.0 when nothing is held for it. In the three Episodes that use these tables '
         'the credit is counted as soon as a graded sheet is held, with no model step between a graded '
         'result and its being counted, and since the sum has no maximum each stops by a forecast controller '
         'over the most each offered action can add.\n'
         '\n'
         'The variation: what a candidate is, which two are the pair, what a score is, and what else earns.\n'
         '- Names of functions, flat (differential_credit.differential_credit, per target through '
         'candidate_measurements.candidate_table). Any two listed candidates are a pair: lead_pair takes the '
         'two highest scores before the test, a tie going to the candidate key, among the listed candidates '
         'the test MEASURES, which here means those it gave a measurement: a database search measures the '
         'products its hits name, so a search whose hits do not name the leader cannot be paid for '
         "separating it. A score is the sum of the candidate's weighted values in its tests (one subscoring "
         'sheet per kind of test, the sheets summed into the score), so a test moves a score by exactly the '
         "candidate's value in it. Its own variants are in other lessons: tests that re-work one dataset "
         'earn only their best and a clustering is weighed by the data behind it; the credit read under '
         'joinings of names. Right where the candidates are names at one level and any two differ.\n'
         '- Taxa, nested (taxon_candidates.target_table, per sequence through taxon_table). A taxon and its '
         'ancestor are never rivals: lead_rivals takes the leader and the highest-scoring candidate NOT on '
         "its lineage, among those the test's database covers; when the leader has no such rival nothing is "
         'paid, even if lower candidates are rivals of one another. A test measures every candidate in the '
         'part of the taxonomy its database holds, so one that gives the rival no bit moves it by zero and '
         'that separation is paid. Entries are adjusted for nesting: a new possibility (nothing listed on '
         'its lineage) earns its score; a finer candidate under a listed one earns only what it adds, its '
         "score less its deepest listed ancestor's; a vaguer candidate above a listed one earns nothing, "
         'being a supporting bit of a possibility already listed. Within one test the coarser candidates are '
         'admitted first, so a finer one in the same test earns only what it adds. A claim test also earns '
         'the halves of its waiting claims. Ties of the order go to the finer candidate, then the lower id. '
         'One function, taxon_table, serves every place that reads the organism, so each reads it the same '
         "way: the organism Episode's credit, the root's summary (over the classifications that Episode "
         "returned and the claims other Episodes' searches kept, the leading candidate's score entering "
         'every annotation line) and the sheet of feature calls (the codes its leader and rival support); '
         'with the same records in the same order it gives the same table wherever it is computed. Right '
         'where the candidates are one call made at different depths of a hierarchy.\n'
         '- Feature calls, located (feature_candidates.target_table, per sequence through feature_table). A '
         'candidate is a slot, one candidate feature call settled from all the calls held; only slots of a '
         'type a stretch is made into compete, and two are rivals when they share enough letters and are '
         'neither one slot nor nested; lead_rivals is of the same form as for taxa, among the slots of kinds '
         "the test can speak of, a tie going to the outer type, then the slot called first. A slot's score "
         'is S / (S + 1) of its support plus that of every slot within it, so the credit pays an entry of '
         'the value of its own support, the RISE of that value for more support of a listed slot, what '
         'claims that wait for a slot earn, and the differential. This credit CAN fall, because what there '
         'is is settled again from all the records held and only who earned what follows arrival: when a '
         'later call joins two slots into one, the entry the second had earned is gone and the credit steps '
         'down once, because it was not a new possibility; and when a later test makes another genetic code '
         'the better supported, the tests of the code held before are set aside and what they earned is no '
         'longer counted. Right where the candidates are located statements whose units are refined as calls '
         'arrive.\n'
         '\n'
         'What keeps a repeat from earning also differs. The taxa reading holds a classification of one '
         'sheet on one sequence once (a claim test is one test per search), the feature reading any sheet of '
         "one sequence once, and their target_table raises ValueError ('taxon_test_held_twice:<test>', "
         "'feature_test_held_twice:<test>') if a test comes twice. differential_credit has no such check: "
         'each graded source is a new test, and a repeat is kept from earning by the one-dataset rule, by a '
         "site report paying only new positions, and by the Episode's request checks that refuse a search or "
         'report it already holds. A designer who copies the name credit where the same result can be held '
         'twice needs one of these.\n'
         '\n'
         "What comes back. differential_credit gives 'scores' and 'sheets' for the listed candidates only, "
         "'entries', 'entry_credits' and 'test_credits' per test, 'differentials' (at most one row a test: "
         "'pair' with the higher score first, 'value', 'difference', 'moves', 'evidence'), 'datasets' and "
         "'credit'; it raises ValueError ('replicates_of_a_candidate_differ_in_evidence:<test>') when two "
         'measurements of one candidate in one test carry different evidence. candidate_table shows the '
         'candidates by score with their sheets, each test with the admitted candidates it measured, and '
         "each differential; taxon_table gives the rows in order, 'leader', 'rival' and 'agreed_taxon_id' "
         '(the deepest taxon the two share); feature_table the rows in order with their rivals, '
         "'rival_rank', the waiting claims and the readings. The order of rows is presentation: no credit is "
         'read from it.\n'
         '\n'
         "Fixed numbers: 'above zero' for admission is the rule of positive evidence; 'the top two' is where "
         'the measure is defined; the tie-breaks are orderings. No decision of an Episode turns on them.',
 'shows': 'from function_library.grading.differential_credit import differential_credit\n'
          'from function_library.grading.taxon_candidates import SHEET_WEIGHT, target_table\n'
          '\n'
          '# Names of functions: any two listed candidates the test measures are the pair.\n'
          "rows = [{'test': 'pairwise:blastp@s1', 'candidate': 'A', 'value': 0.9},\n"
          "        {'test': 'pairwise:blastp@s1', 'candidate': 'B', 'value': 0.6},\n"
          "        {'test': 'pairwise:blastp@s2', 'candidate': 'A', 'value': 0.8},\n"
          "        {'test': 'pairwise:blastp@s2', 'candidate': 'B', 'value': 0.2},\n"
          "        {'test': 'pairwise:blastp@s2', 'candidate': 'C', 'value': 0.0}]\n"
          'result = differential_credit(rows)\n'
          '# s1 admits A and B (entries 0.9 + 0.6, no pair yet); s2 separates them by |0.8 - 0.2|; C at zero '
          'is never listed.\n'
          "assert result['entries'] == {'A': 0.9, 'B': 0.6} and 'C' not in result['scores']\n"
          "assert result['differentials'][0]['pair'] == ['A', 'B'] and abs(result['credit'] - 2.1) < 1e-9\n"
          '\n'
          '# Taxa: a family and a species inside it are never a pair; the pair is the leader and the best '
          'candidate off its lineage.\n'
          'def bits(test, *rows):\n'
          "    return {'test': test, 'target': 's1', 'covers': [10239], 'claim': False, 'unplaced': [],\n"
          "            'rows': [{'taxon_id': lineage[-1], 'name': '', 'rank_code': '', 'lineage_taxon_ids': "
          "lineage, 'bit': bit}\n"
          '                     for lineage, bit in rows]}\n'
          'family, species_a, species_b = [10239, 100], [10239, 100, 200, 300], [10239, 100, 201, 400]\n'
          "w = SHEET_WEIGHT['kraken2:viral']\n"
          "table = target_table([bits('kraken2:viral@s1', (family, 0.5), (species_a, 0.4)),\n"
          "                      bits('kraken2:viral@s2', (species_b, 0.6)),\n"
          "                      bits('kraken2:viral@s3', (species_a, 0.7))])\n"
          '# s1 admits the family (its score) and the species inside it (only what it adds); no pair: they '
          'are nested.\n'
          "assert abs(table['entries'][100]['credit'] - w * 0.5) < 1e-12 and "
          "abs(table['entries'][300]['credit'] - w * 0.4) < 1e-12\n"
          '# s2 admits a second species of the family: it earns what it adds; there was no rival before s2, '
          'so no differential.\n'
          "assert abs(table['entries'][400]['credit'] - w * 0.6) < 1e-12 and "
          "table['differentials'][0]['test'] == 'kraken2:viral@s3'\n"
          "# s3: the leader (species 400, with the family's bits under it) and its rival off its lineage "
          '(species 300): |0 - 0.7 w|.\n'
          "assert table['differentials'][0]['pair'] == [400, 300] and "
          "abs(table['differentials'][0]['difference'] - w * 0.7) < 1e-12\n",
 'runs': 'python',
 'seen_in': (('grading/differential_credit.py',
              'differential_credit and lead_pair: flat names, the pair any two listed candidates the test '
              'gave a measurement; the module text gives the rules of entry and of one pair a test'),
             ('grading/candidate_measurements.py',
              'candidate_table: differential_credit run on each target alone, the targets summed, the '
              'candidates, tests and differentials shown'),
             ('grading/taxon_candidates.py',
              "target_table, lead_rivals and taxon_table: the rival is the best candidate off the leader's "
              'lineage among those the database covers; a finer candidate earns what it adds, a vaguer one '
              'nothing; coarser rows admitted first; leader, rival and agreed_taxon_id'),
             ('grading/feature_candidates.py',
              'target_table, lead_rivals and feature_table: slots, the rise of S / (S + 1), the credit '
              'stepping down once when a join removes an entry or a reading is set aside'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              "its credit is candidate_table's credit over what it holds"),
             ('episodes/gene_annotation/organism_identification/credit.py',
              "its credit is taxon_table's credit over what it holds"),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "its credit is feature_table's credit over what it holds; the score of a slot is not the "
              'credit')),
 'leads_to': (('episodes/lessons/gene_annotation/rivals_kept_and_the_two_leaders_told_apart.py',
               'the pathway of this credit through the three Episodes: what a rival is in each, what each '
               'shows its model and what goes up'),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               'the most one more test can add to this credit, which a forecast stop needs because the sum '
               'has no maximum'),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'the variant for tests that re-work data already held: one dataset one credit, a clustering '
               'weighed by its data, a site report paid only for new positions'),
              ('grading/lessons/differential_credit/grouped_credit/names_of_one_answer_joined_by_kept_groupings.py',
               'the variant for when the two leaders may be two names of one answer'),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'how nested candidates add up instead of competing, and how claims that fit no candidate '
               'wait'))}
