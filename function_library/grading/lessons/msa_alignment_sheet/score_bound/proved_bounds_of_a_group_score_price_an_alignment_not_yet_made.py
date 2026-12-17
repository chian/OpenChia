LESSON = {'topic': "Proved upper and lower bounds on a group's PSSM score from its size and the target's length "
          'alone, so the most an alignment not yet made can add is known before it is launched',
 'use_when': 'pricing a step before it runs: the most an alignment, a profile score or any bounded '
             'measurement could add to the credit, computed from what is known before the job (group sizes, '
             "the sequence's length), so that the step's forecast rests on a proved ceiling and never on a "
             "model's guess; bounding from below a measurement that can be negative (a log-odds score, a "
             "signed effect), since the widest difference two candidates can show needs one's highest and "
             "the other's lowest",
 'files': ('credit.py', 'yield_estimator.py'),
 'with': ('score_floor',),
 'says': 'score_bound(size, length) and score_floor(size, length) are the most and the least the score of '
         "group_pssm can be for a group of 'size' sequences and a target of 'length' residues, whatever the "
         'aligner does: score_bound = length x log2((size + B bg_min) / ((size + B) bg_min)), with B = '
         'PSEUDOCOUNT_WEIGHT and bg_min the rarest background frequency (W, 0.0133); score_floor = -length x '
         "log2((size + B) / B). Their docstrings prove them. N_eff is at most the group's size; a column's "
         'p_q / bg_q rises with f_q and, above the background, with N_eff, so it is at most its value at f_q '
         '= 1 and N_eff = size, largest for the rarest residue; it is least at f_q = 0, where it is B / '
         "(N_eff + B), smallest at N_eff = size; and at most 'length' columns are scored. Per column, a "
         'group of one lies between -0.018 and 0.94 bits and a group of 20 between -0.32 and 3.99. The bound '
         'is positive and grows with size; the floor is at most 0 and falls with size. They take the '
         "target's length, not the group's own columns, and the size for N_eff, so they are bounds and not "
         'tight. Both are known before the job because the alignment takes every hit of the chosen '
         "candidates, one per distinct MD5, so each group's size is fixed by the plan. How they are used: "
         'each step an Episode offers has a max potential, the most the credit can rise if that step is '
         'next, and its forecast is the share of their max potential such steps realized before, times the '
         "max potential: a formula, never the model's estimate; the Episode stops when no step's forecast is "
         'worth its expected seconds. For an alignment the max potential is msa_test_max_potential over the '
         "plan's groups, each group's highest value m_c = score_bound(its size, the target's length) x "
         "PSSM_SCALE x the alignment sheet's weight and its lowest l_c the same with score_floor: the new "
         "candidates' m_c plus, with two listed candidates measured, the largest m_a - l_b, since the "
         "differential |v_a - v_b| of two listed candidates is at most one's highest less the other's "
         'lowest. The room one differential under a grouping can add is (score_bound - score_floor) for the '
         "largest group a search can return (the service's hit limit) over the longest target, x PSSM_SCALE "
         'x that weight. When the floor is needed: a score that can fall below 0 needs its floor for that '
         'ceiling; a measurement bounded below by 0 (a share, a mean hit value) needs only its highest '
         "value, and its test's max potential takes values from 0 up. Their only numbers are B (80) and the "
         'background table, shared with group_pssm: a change of B changes the bounds with the scores. No '
         'decision of an Episode turns on them.',
 'seen_in': (('grading/msa_alignment_sheet.py',
              'score_bound and score_floor, each with its proof in the docstring, beside group_pssm whose '
              'score they bound'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'msa_value gives each planned group its highest and lowest value from score_bound and '
              'score_floor; grouping_room bounds one differential with score_bound less score_floor for '
              "bvbrc_hit_bound over the longest target; MAX_POTENTIALS names this action's max potential"),
             ('grading/differential_credit.py',
              "msa_test_max_potential: the proof that the rise is at most the new candidates' highest values "
              'plus the largest highest-less-lowest of two listed candidates'),
             ('tools/bvbrc_msa_alignment.py',
              "alignment_rows, which fixes each group's size before the job: every hit of a named candidate, "
              'one per distinct MD5'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'the forecast of a step is the share of its max potential realized before times the max '
              "potential, and the stop compares it with the step's expected seconds")),
 'shows': 'from function_library.grading.msa_alignment_sheet import group_pssm, score_bound, score_floor\n'
          '\n'
          "for group, target in ((['MKVLIAGW'], 'MKVLIAGW'), (['MKVLIAGW', 'MKVLLAGF'], 'MKVLIAGW'),\n"
          "                      (['WWWWWWWW'] * 3, 'WWWWWWWW'), (['WWWW', 'WWWW'], 'AAAA')):   # W, the "
          'rarest residue\n'
          '    assert score_floor(len(group), len(target)) <= group_pssm(group, target)[1] <= '
          'score_bound(len(group), len(target))\n'
          'assert score_bound(2, 100) < score_bound(20, 100) and score_bound(20, 100) == 2 * score_bound(20, '
          '50)\n'
          'assert score_floor(20, 100) < score_floor(2, 100) < 0\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'the pathway this is one step of: a proved most possible gain for every step an Episode '
               'offers'),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               'where these bounds become the most one more alignment can add, beside the bounds of every '
               'other kind of test'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/stop_when_no_step_is_worth_its_seconds.py',
               'the stop rule that reads the forecasts built on these ceilings'),
              ('grading/lessons/msa_alignment_sheet/grade_alignment/an_alignment_graded_against_candidate_groups.py',
               'the score these bounds are of, and how the alignment is graded'))}
