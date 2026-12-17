LESSON = {'topic': 'Differential credit: a candidate earns its score when positive evidence admits it, and each later '
          'test earns how far it separates the leading two',
 'use_when': 'several possible answers are held at once and the work is to tell them apart, so a test should '
             'earn by how well it separates the leading candidates and a candidate should count only once '
             'something positive supports it',
 'files': ('credit.py',),
 'says': 'The credit is a pure function of the graded sources held, in the order obtained (candidate_table '
         "over differential_credit), summed over the scope's targets; one test is one graded source. Two "
         'terms earn. (1) A candidate is admitted by its first value above zero and earns its score after '
         'that test. Positive evidence is needed to admit a possibility, so testing a random candidate only '
         "to negate it pays nothing; a candidate's entry pays its own score, so adding a possibility earns "
         'and finding a better one earns more. (2) A test earns ONE differential: of the candidates listed '
         'before it that it measures, the top two by score earn |d_A - d_B|, the difference of their moves '
         'in that test (A moves +0.5, B +0.1: 0.4). No other pair earns; with one candidate there is nothing '
         'to tell apart; the admitting test pays no differential for its rise from nothing. This rewards '
         'applying the same test across the candidates, and tests that separate them. No term is negative or '
         'changes once held, so the credit never falls; it has no maximum. Its circumstance: the result is a '
         'ranking of possible answers and progress is what tells the leaders apart, so a test that moves '
         'both alike earns nothing however strong it is. Where one answer is checked, or the result is one '
         'measured quality, this is the wrong credit.',
 'leads_to': (('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'The credit function in full: why one pair and never every pair, what it hands back, and the '
               'same design built for nested taxa and for located feature calls.'),
              ('episodes/lessons/gene_annotation/rivals_kept_and_the_two_leaders_told_apart.py',
               'The whole path this credit is one step of: what a rival is in each head, which candidates a '
               'test measures, what the deciding model is shown and what goes up.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'What keeps this credit from paying again for evidence already held: a repeat, another test '
               'on the same data, or two names of one answer.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/credit_as_the_strongest_evidence_gained.py',
               'The credit where one claim is checked and there are no candidates to tell apart: the rise of '
               'the strongest evidence in each independent group over the sheet given.')),
 'shows': 'from function_library.grading.differential_credit import differential_credit\n'
          'tests = [\n'
          "    {'test': 'pairwise:blastp@source_1', 'candidate': 'A', 'value': 0.9},\n"
          "    {'test': 'pairwise:blastp@source_1', 'candidate': 'B', 'value': 0.6},\n"
          "    {'test': 'pairwise:blastp@source_2', 'candidate': 'A', 'value': 0.8},\n"
          "    {'test': 'pairwise:blastp@source_2', 'candidate': 'B', 'value': 0.2},\n"
          "    {'test': 'pairwise:blastp@source_2', 'candidate': 'C', 'value': 0.0},\n"
          ']\n'
          'first = differential_credit(tests[:2])\n'
          "print(first['entries'], first['credit'])  # both admitted by the first test: 0.9 + 0.6, no "
          'differential\n'
          'both = differential_credit(tests)\n'
          "print([(row['pair'], round(row['value'], 3)) for row in both['differentials']], "
          "round(both['credit'], 3))\n"
          '# the second test moves A by 0.8 and B by 0.2: it earns 0.6; C, never above zero, earns nothing\n',
 'runs': 'python'}
