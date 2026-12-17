LESSON = {'topic': 'Reading a ranked hit list into claims and valuing each: the hits that say one thing are one '
          "claim, worth the top hit's strength times how far its block runs down the ranking before anything "
          'different times whether the taxa of that run sit together',
 'use_when': 'valuing what a ranked list of database search hits says for one call, function, feature or '
             'candidate; turning a hit list into one number between 0 and 1 without taking the mean of its '
             'hits or counting every hit; letting a long undisputed run of agreeing hits below a strong top '
             'hit count for more, and an early disagreement count against it; weighing a search result by '
             'the consistency and the taxa of its top hits; deciding which hits of a list say the same thing',
 'files': ('credit.py', 'task.py'),
 'with': ('taxa_share', 'family'),
 'says': 'The point. A ranked hit list is read by three things, in this order: the top hit that makes the '
         'claim; the consistency below it, how far down the ranking its block runs before a hit says '
         'something different, since sameness down the list says there is no better hit in the database and '
         'no controversy (hits 1 to 10 the same and the first different call at 11 is better than a '
         'different call at ranks 1 and 2, even with much stronger bit scores); and whether the taxa of that '
         'run sit together in the tree. claim_value(top, run, share) = top x run / (run + 1) x (TAXA_FLOOR + '
         '(1 - TAXA_FLOOR) x share), TAXA_FLOOR 0.5. It starts from the top hit and is never above it; a '
         'weaker hit below the top lowers nothing, it only lengthens the run; many hits of one thing '
         '(variants of it in the database) make one claim, not many; the value is 0 for a run of 0. '
         "taxa_share(taxon_ids) is the share of the run's hits that carry a taxon id whose family is the "
         'family of the first of them (a hit with no id counts in neither part; a hit whose taxon has no '
         'family counts against); it is 0 when no hit carries an id or the first has no family, so a run '
         'that cannot be placed gets the floor, not full marks. family(taxon) walks up the prepared NCBI '
         "taxonomy to the node of rank code TAXA_RANK 'F', one taxonomy for every kind of organism with no "
         'special case. The share reads only whether the run sits in one family; it does not read whether '
         'hits grow more distant further down, nor compare the run with an organism already called. What is '
         "the caller's: what a hit says, what ends a run, and what the top is. Two callers, two settings. "
         'The feature claims of a search (blast_claims) go down the hits by rank: a PLACE is the hits that '
         'say the same kind of thing of letters they share with its first hit (one type, strand and frame, '
         'feature_candidates.same_reading); a hit makes a CALL when the database says something positive of '
         "it (hits with no annotation or a label of ignorance make none, except 'conserved hypothetical "
         "protein', and are passed over: they neither agree nor disagree, and they are a block of their own "
         'only when the place has no other, the claim that a feature of that type is there, which needs no '
         'name); a BLOCK is the hits of a place that make one call, and each block is one claim, at its top '
         "hit's positions, strand and ends, nothing made up from the other hits. Which labels are one call "
         'is a judgement of meaning given to blast_claim_sheet as groups. The run '
         '(run_before_anything_different) ends at the first later hit of the place with another call, or at '
         'the first later hit of any place that shares letters with the top hit and reads them otherwise '
         "(another type, strand or frame; a type above or below the top hit's counts as the same reading "
         "when strand and frame agree), and top = 1 - exp(-0.025 x bit score) (scoring.SCALES['blast'], "
         'negative bit scores taken as 0). claim_bit gives that value only to the first block of each place '
         "and 0 to the others, because the claims of one place all say the same of the feature's type and "
         'reading: the place has one value, the table drops statements worth 0, and the other blocks stay on '
         'the sheet for naming the feature. A different call further down is not lost: it is a second claim '
         'of the same search. The sheet also keeps, for whoever reads it, the run before a different call '
         'and before a different frame with whether each was met, the hits of the block, its taxon count, '
         'and unlabeled_run, the longest row of hits of the place that make no call (a long row of them is a '
         'sign of its own). The protein evidence credit (differential_credit.test_value) reads rows that '
         'each name a candidate: the run ends at the first later hit that names another candidate, the top '
         "is the value of the candidate's best-ranked hit, and hits that name no candidate are not among the "
         'rows. When to use it, and when not. Use it where the evidence is a ranked list whose order and '
         'agreement carry information: a database search. Rows with no order (replicates of a profile scan, '
         "of an alignment, of a clustering) are valued by the largest of a candidate's measurements, which "
         'test_value takes for rows without a rank. The taxon claims made from the very same hits are valued '
         "by another rule, closeness times share covered of each taxon's best hit (search_taxon_claims), "
         'because there the question is which organism, not which feature. The family test of the taxa '
         'factor has a second use: the genome annotation weighs an annotation by TAXA_FLOOR + (1 - '
         'TAXA_FLOOR) x the share of the hits behind it that are of the family of the leading candidate '
         'taxon (there a line whose evidence names no organism gets agreement 1). Fixed numbers, all tuned '
         'constants inside scoring code, on which no decision of an Episode turns: run / (run + 1) is 0.5 '
         'for a run of one and about 0.91 for ten, so each further agreeing hit adds less; TAXA_FLOOR 0.5 '
         'lets scattered taxa halve a value and never erase it; the family is the rank compared; 0.025, the '
         "inverse bit scale shared with the protein annotation scoring, sets how fast the top hit's strength "
         "saturates (about 0.63 at 40 bits, 0.92 at 100); the 200 steps of family's walk are a guard on the "
         'loop. family and taxa_share read the prepared taxonomy, so they run only where it is installed.',
 'shows': 'from function_library.grading.hit_list_claim import claim_value\n'
          'from function_library.grading.blast_claims import claim_bit\n'
          '\n'
          '# ten agreeing hits under a top hit of 0.8, all of one family\n'
          'steady = claim_value(0.8, 10, 1.0)\n'
          'assert abs(steady - 0.8 * 10 / 11) < 1e-12\n'
          '# a stronger top hit whose run is broken at once, its taxa scattered\n'
          'broken = claim_value(0.95, 1, 0.0)\n'
          'assert abs(broken - 0.95 * 1 / 2 * 0.5) < 1e-12\n'
          'assert steady > broken\n'
          '# never above the top hit, and nothing for an empty run\n'
          'assert claim_value(0.8, 1000, 1.0) < 0.8\n'
          'assert claim_value(0.8, 0, 1.0) == 0.0\n'
          "# a search's place: its first block carries the value, the other blocks of the place carry none\n"
          "first = {'first_of_place': True, 'bit_score': 100.0, 'run_before_anything_different': 10, "
          "'taxa_share': 1.0}\n"
          'assert 0.83 < claim_bit(first) < 0.84\n'
          "assert claim_bit({**first, 'first_of_place': False}) == 0.0\n",
 'runs': 'python',
 'seen_in': (('grading/hit_list_claim.py',
              'claim_value, taxa_share and family: the rule and its constants TAXA_RANK and TAXA_FLOOR'),
             ('grading/blast_claims.py',
              'hit_statements, _places and _claims_of_place read the list into places, calls and blocks and '
              "measure each run; claim_bit gives the place's value to its first block only"),
             ('grading/differential_credit.py',
              'test_value: a ranked list values a candidate by claim_value of its block, rows with no rank '
              'by their largest value'),
             ('grading/scoring.py', "SCALES['blast'], the bit scale that makes the top hit's strength"),
             ('grading/feature_candidates.py',
              'same_reading and shared_letters, which decide a place and what breaks a run by frame'),
             ('tools/blast_claim_keeping.py',
              'same_calls: the model sorts the labels of a place into calls before the claims are counted'),
             ('grading/search_taxon_claims.py', 'the same hits valued for the organism by another rule'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'genome_annotation: family and TAXA_FLOOR weigh an annotation by the agreement of its hits '
              'with the leading taxon')),
 'leads_to': (('grading/lessons/blast_claims/place_labels/sorting_annotations_into_calls_by_meaning.py',
               'how the hits that make one call are found by meaning, not wording'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/calculate_database_probabilities/function_weights_summed_over_sequences_from_a_kept_sheet_not_the_value_of_a_claim.py',
               'the other design over the same hits: weights summed over every returned sequence, and when '
               'that spread is the right question instead of a claim'),
              ('grading/lessons/candidate_measurements/candidate_measurements/one_test_one_graded_sheet_held_in_receipt_order.py',
               'how the protein evidence credit reads rows that name candidates into one value per candidate '
               'per test with this rule'),
              ('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               "the taxa factor as a simple case of coherence: a part's score multiplied by how well it "
               'agrees'))}
