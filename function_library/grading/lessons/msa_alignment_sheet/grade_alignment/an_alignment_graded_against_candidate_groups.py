LESSON = {'topic': 'Grading a multiple alignment of a target with candidate groups into one sheet: identity per '
          'reference, a PSSM score of the target against each group, and the conserved sites that tell two '
          'groups apart, anchored on the target',
 'use_when': 'a go has an aligned file of one sequence with reference sequences that belong to competing '
             'candidate answers (functions, families, classes) and must turn it by code, in the same go, '
             'into numbers per candidate group: how well the sequence fits each group without near-copies '
             'counting many times or a smaller group scoring higher, and which positions tell the groups '
             "apart and whether the sequence carries each group's residue there; refusing an alignment whose "
             "rows are not the sequences sent; keeping found sites by the sequence's own positions so a new "
             'alignment does not make them new',
 'files': ('task.py', 'credit.py'),
 'with': ('group_pssm', 'henikoff_weights', 'information_bits', 'conserved_sites', 'matched_stretches'),
 'says': 'grade_alignment(aligned, given=..., target_name=..., ...) turns an aligned FASTA of a target and '
         'reference sequences, each reference labelled with the candidate it supports, into one sheet '
         "('msa_alignment_sheet') of three sections, each with its own reader. It aligns nothing and chooses "
         'nothing: the rows and their groups are what the commission sent, since an alignment takes every '
         'sequence given to it. It first checks that the alignment is the sequences that were sent: readable '
         "whole and rectangular, every name given there once, the target's row without gaps equal to the "
         "target, and each reference row without gaps carrying the MD5 of its hit's protein. A mismatch is a "
         "ValueError, which the fetching go returns once as the failure 'grading_refused'. The grading runs "
         'in that same go by code, with no step a model chooses between the fetched file and its sheet. '
         "'references': per reference, the columns where it and the target both have a residue, how many are "
         "identical (case ignored), and identical / the target's length. The fetching go keeps each as one "
         "alignment observation; the alignment's test does not read it. 'pssm': per candidate group (the "
         'references sharing a candidate; the target is in no group), its size, N_eff and score_bits from '
         "group_pssm. The group's rows are weighted by henikoff_weights: at each column every residue type "
         'present gets an equal share, split among the rows that carry it, so two identical rows and a '
         'different one weigh 1/4, 1/4, 1/2 and a near-copy shares one vote with its copies. Only columns '
         'where the target and the group both have a residue are scored. N_eff = exp(mean weighted column '
         "entropy in nats), the effective number of residue types (HH-suite's Neff). At each scored column, "
         "q the target's residue and f the weighted frequencies, p_q = (N_eff f_q + B bg_q) / (N_eff + B) "
         'and the column scores log2(p_q / bg_q); score_bits is the sum, kept as it is when below 0 (the '
         "target fits that group worse than the background). Two groups' scores differ by a log-likelihood "
         'ratio, how much likelier the target is a member of one than of the other, which is what the '
         'differential of the two leading candidates rewards in the credit that reads it (value = PSSM_SCALE '
         'x score_bits, one test per alignment, the search as its dataset). Why this form: groups of '
         'database hits named by function can hold many copies from related genomes, and weighting keeps one '
         'over-sampled lineage from dominating; the pseudocount toward the background rewards a diverse '
         'group; size enters only as evidence, since 20 identical copies have N_eff 1 and score as one '
         'sequence, and a group of one sequence earns only a small positive score where it matches. '
         "'conserved_sites': from the alignment already read, no new job. Per group and column the group's "
         'residues are counted, each sequence once and unweighted, gaps left out, and the group conserves '
         'its most frequent residue when information_bits of those counts, log2(20) - H - (20 - 1) / (2 ln 2 '
         "n) (Schneider's small-sample correction), is at least MINIMUM_INFORMATION_BITS. A distinguishing "
         "site is a group's conserved residue at a column where another group conserves a different one; it "
         "is listed once per group with the target's 1-based position through the target's row, the target's "
         "residue and 'matched' (the target carries the group's residue). A column where the target has a "
         'gap has no position and matched None: neither matched nor mismatched. Each pair of disagreeing '
         "groups at a column is listed once in 'pairs'. A site is identified by (target position, the "
         "group's residue, the candidate), never by column or job, so small differences between alignments "
         "do not make new sites. This section is read by the site report's test, not by the alignment's "
         "test. matched_stretches joins a candidate's matched sites into stretches of the target, "
         'consecutive sites at most STRETCH_GAP positions apart, optionally only on given columns: the site '
         "report's grading passes the columns it found significant, the credit values a report by the target "
         'positions its stretches newly cover, and with no columns it gives, for a held alignment, the most '
         'a further report could newly cover. A site report thus earns only when it shows new regions, not '
         'because it ran on a new alignment; a shifted copy of a known stretch covers few new positions, and '
         'a long run of sites covers more than a lone site. Group size is measured in two ways on purpose. '
         'The PSSM is weighted so near-copies count about once; the site measure counts sequences '
         'absolutely, so a group cannot look conserved on a few sequences (with all agreeing: 2.36 bits at n '
         '= 7, 2.61 at 8, 2.95 at 10, 4.18 at 100, the cap log2(20) = 4.32), a larger group may carry a '
         'dissenter (19 to 1 passes; 7 to 1 gives 2.07 and fails), and fewer than 8 sequences never conserve '
         'a column, however they are chosen; dropping a dissenter can still make a column pass (9 agreeing '
         'and 1 dissenting give 2.48 bits and fail, the 9 alone 2.80). A percentage rule would let a test '
         'earn by dropping sequences while learning nothing; a sum-of-pairs score also captures size but '
         "grows too fast as sequences are added, where this one is bounded. In use the alignment's "
         'references are one per distinct MD5, so exact copies never arrive, but near-copies do and each '
         'counts toward the eight. When it fits: the per-group numbers separate answers only when the groups '
         "are real alternatives. Where the groups' labels are raw function names that may name the same "
         'thing, nothing shows what a separation would mean, so an alignment cannot score much; clustering '
         'and all-against-all comparison raise the sureness of the groups, a step the Episode may choose '
         'among the others. Fixed numbers, all settings inside automatic scoring on which no decision of an '
         "Episode turns. PSEUDOCOUNT_WEIGHT B = 80 sets how much a group's own frequencies count against the "
         'background, and at 80 it removes the reward for smaller groups: with a lower B a subset of a group '
         'could outscore the whole group, so cutting sequences out of an alignment would pay; 80 is the '
         'lowest B at which no subset outscored its group on the target it was tuned on, and a designer with '
         'another kind of target re-derives it the same way. PSSM_SCALE = 1 / 719.78 turns bits into the '
         "test's value so that a typical strong result is worth 1, like the typical strong results of the "
         'other tests once weighted; it changes no ranking, sets how much an alignment weighs beside them, '
         'and is set again whenever B changes. BACKGROUND is the BLOSUM62 background frequencies, published '
         'constants. MINIMUM_INFORMATION_BITS = 2.5, tuned by replaying real alignments, sets that a fully '
         'agreeing group needs 8 sequences and how much dissent a larger group may carry. ALPHABET_SIZE = 20 '
         'is the amino acids. STRETCH_GAP = 5 positions sets how far apart matched sites may be and still be '
         'one stretch. Among equally frequent residues the first met is taken. What it raises as it is: the '
         'refusals above are ValueErrors; group_pssm raises ZeroDivisionError for a group with a residue in '
         'no column where the target has one and KeyError for a target residue outside the 20 letters (an '
         "X), and these are not ValueErrors, so the fetching go does not return them as 'grading_refused'.",
 'seen_in': (('grading/msa_alignment_sheet.py',
              'grade_alignment: the checks, then the three sections; group_pssm and henikoff_weights for '
              "'pssm' (weighted); conserved_sites and information_bits for 'conserved_sites' (unweighted "
              'counts); matched_stretches, which grade_alignment does not call, for the readers of the '
              'sites; the settings and why each is set at the top'),
             ('tools/bvbrc_msa_alignment.py',
              'extract grades the fetched file in the go that fetches it, returns a ValueError once as '
              "'grading_refused', and keeps one alignment observation per reference; alignment_rows takes "
              "every hit of the named candidates, one per distinct MD5, each in its own candidate's group"),
             ('grading/candidate_measurements.py',
              "_held_msa reads 'pssm' only (PSSM_SCALE x score_bits per group, the search as its dataset); "
              "unconfirmed_positions calls matched_stretches with no columns on a held alignment's sites"),
             ('tools/bvbrc_metacats_analysis.py',
              'grade calls matched_stretches with the columns the site report found significant, for its '
              "'confirmed_stretches'"),
             ('grading/differential_credit.py',
              "TYPICAL_STRONG_VALUE['msa'] = 1, the value PSSM_SCALE is set to give a typical strong result"),
             ('readers/phylogeny_formats.py',
              'parse_aligned_fasta, which reads the aligned file with each row named by its first whitespace '
              'token')),
 'shows': 'import hashlib\n'
          'from function_library.grading.msa_alignment_sheet import conserved_sites, grade_alignment, '
          'group_pssm, matched_stretches\n'
          '\n'
          'md5 = lambda text: hashlib.md5(text.encode()).hexdigest()\n'
          "rows = {'target': 'MKV-LIAG', 'r1': 'MKVQLIAG', 'r2': 'MKVQLLAG', 'r3': 'MRT-WYPG'}\n"
          "aligned = ''.join('>' + name + '\\n' + row + '\\n' for name, row in rows.items()).encode()\n"
          "given = [{'name': 'target', 'sequence': 'MKVLIAG'},\n"
          "         {'name': 'r1', 'candidate': 'kinase', 'accession': 'A1', 'md5': md5('MKVQLIAG')},\n"
          "         {'name': 'r2', 'candidate': 'kinase', 'accession': 'A2', 'md5': md5('MKVQLLAG')},\n"
          "         {'name': 'r3', 'candidate': 'lyase', 'accession': 'B1', 'md5': md5('MRTWYPG')}]\n"
          "sheet = grade_alignment(aligned, given=given, target_name='target', aligner='muscle', "
          "alphabet='protein',\n"
          "                        source_ref='job_1', search_ref='search_1')['sheet']\n"
          "assert [(row['name'], row['identical_columns'], row['paired_columns']) for row in "
          "sheet['references']] == \\\n"
          "    [('r1', 7, 7), ('r2', 6, 7), ('r3', 2, 7)]\n"
          "scores = {row['candidate']: row['score_bits'] for row in sheet['pssm']}\n"
          "assert scores['kinase'] > scores['lyase'] > 0\n"
          'try:\n'
          "    grade_alignment(aligned, given=[dict(given[0], sequence='MKVLIAA'), *given[1:]], "
          "target_name='target',\n"
          "                    aligner='muscle', alphabet='protein', source_ref='job_1', "
          "search_ref='search_1')\n"
          "    raise AssertionError('a row that is not the target was graded')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'alignment_row_differs_from_input:target'\n"
          '\n'
          '# near-copies: one vote in the PSSM, but each sequence counts toward conserving a site\n'
          "copies = {'target': 'AK-D', **{'x%d' % i: 'AKWD' for i in range(8)}, **{'y%d' % i: 'GKFE' for i "
          'in range(8)}}\n'
          "groups = {'x': ['x%d' % i for i in range(8)], 'y': ['y%d' % i for i in range(8)]}\n"
          "assert group_pssm([copies[name] for name in groups['x']], 'AK-D')[0] == 1.0          # N_eff 1\n"
          "section = conserved_sites(copies, groups, 'target')\n"
          "assert [(site['target_position'], site['candidate']) for site in section['sites'] if "
          "site['matched']] == [(1, 'x'), (3, 'x')]\n"
          "assert all(site['matched'] is None for site in section['sites'] if site['column'] == 3)  # a "
          'target gap\n'
          "assert matched_stretches(section['sites']) == {'x': [{'first_position': 1, 'last_position': 3, "
          "'sites': 2}]}\n"
          "copies['y7'] = 'GKFQ'                                         # one dissenter among 8: y no "
          'longer conserves column 4\n'
          "assert [site['column'] for site in conserved_sites(copies, groups, 'target')['sites']] == [1, 1, "
          '3, 3]\n',
 'runs': 'python',
 'leads_to': (('grading/lessons/msa_alignment_sheet/score_bound/proved_bounds_of_a_group_score_price_an_alignment_not_yet_made.py',
               "the most and the least a group's PSSM score can be, from its size and the target's length, "
               'which price an alignment before it is made'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/graded_by_code_in_the_extract_go_into_a_sheet_two_tests_read.py',
               'the Episode that fetches the alignment and grades it in the same go, and how one sheet feeds '
               "two of its parent's tests"),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'how the PSSM value is credited as one dataset per search, and how a site report is paid only '
               'for the new positions of its matched stretches'))}
