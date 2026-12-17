LESSON = {'topic': "Putting different kinds of test on one scale: within a test the tool's output is read as values "
          "or bits of at most 1, and every test is weighed by one over its sheet's typical strong value, "
          'stated beside the constants or by the converter, and refused when nobody stated it',
 'use_when': 'adding up evidence from tools whose raw results sit on very different scales (a search, a '
             'profile scan, an alignment score, a cluster share, a share of k-mers, a probability of a kind '
             'of DNA) so that a typical strong result of each counts about the same; choosing and writing '
             'down the weights of a scoring sheet; adding a new tool or database to a sheet of candidates; '
             'refusing evidence whose weight nobody stated',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': "Every value a test gives a candidate is multiplied by the weight of the test's sheet before it "
         "enters a score, a credit or a max potential, and the weight is one over the sheet's typical strong "
         'value, so the typical strong result of every kind of test is worth about 1. Inside one test the '
         "reader first puts the tool's own output on a scale whose values (or bits) are at most 1, so one "
         'test can move a candidate by at most its weight (except where noted below: an alignment and a site '
         'report among the names, and a slot of feature calls on which several statements of one test fall, '
         'their bits adding). Why: the scoring sheet weighs the subscoring sheets into the score with stated '
         "weights, derived from the runs' data, so each sheet's typical strong result counts comparably, and "
         'the weights and their derivation are written beside them. The same scale puts the max potentials '
         'of different tools on one footing, so a yield estimator can weigh them against their very '
         'different run times. Copy the method, not the numbers: read the typical strong value of each kind '
         'of test from real runs and write the derivation beside it.\n'
         '\n'
         'The variation: what a weight is stated for, and who states it.\n'
         '- Names of functions (differential_credit.sheet_weight): per family of test, the part of the test '
         "name before the first ':' or '@' (database_search, profile_scan, msa, cluster, pairwise; the site "
         'reports are of the msa family and share its weight). TYPICAL_STRONG_VALUE is written in the module '
         "with its derivation as a comment: database_search and profile_scan the leading candidate's value "
         'in stored real runs of one target; msa 1.0, the leading group of one alignment, which PSSM_SCALE '
         'makes 1; cluster 1.0, the median share of the leading candidate over the stored clusterings; '
         'pairwise 1.0 until a stored run holds a pairwise value. The comment asks that they be derived '
         'again as runs of other targets accumulate. A family not in SHEET_WEIGHT raises KeyError.\n'
         '- Taxa (taxon_candidates.sheet_weight): per sheet AND database (kraken2:viral, '
         'kraken2:standard_8gb, genomad:1.9, vitap:<database>), the value of the right candidate when the '
         "sequence's own genome is in the database. The scale matters most for an index that holds only part "
         "of its genomes' k-mers, whose strong share is small (0.068 for the 8 GB standard index): "
         "unweighted, its right answer would count for a fraction of another tool's. A new database for a "
         'tool is a new sheet and needs its own value. Every claim sheet of searches (is_claim_sheet: the '
         "sheet name's first part is the claim family, 'search_hits') carries the one weight of that family "
         'whatever its program and database (1.0, a starting value). A sheet with no stated weight raises '
         "ValueError 'taxon_sheet_has_no_stated_weight:<sheet>'.\n"
         '- Feature calls (feature_candidates.sheet_weight): per family of technique (sheet_family: the '
         "sheet name's first part, protein_similarity, nucleotide_similarity, sequence_signal, "
         'family_model), so every sheet of one family carries one weight. SHEET_WEIGHT starts empty: each '
         "converter enters its family's weight beside its reader when its module is imported (each 1.0, "
         "because each one's bit is already a share of at most 1), so a credit.py that uses this sheet "
         'imports every converter whose sheets it will hold. A family with no stated weight raises '
         "ValueError 'feature_sheet_family_has_no_stated_weight:<family>'. sheet_family also finds the "
         "statements of database searches (HIT_FAMILIES) for a slot's strongest_hit.\n"
         '\n'
         'Within a test, the taxa readers show the form most plainly (READERS: one grading -> sheet name, '
         "covers, rows). Kraken 2: the bit at a taxon is the share of the sequence's k-mers the index maps "
         'to that taxon itself; summed along a lineage this is how Kraken 2 itself decides. geNomad: its '
         'three scores of the kind of DNA are shares of one; chromosome and plasmid together are the bit at '
         "cellular organisms; of the virus score, the share its genes' agreement on a lineage carries sits "
         'at the deepest taxon of that lineage and the rest at Viruses; geNomad writes the scores rounded, '
         'so when they sum above 1 they are divided by their sum. VITAP: the lineage it settled on, then the '
         'others it considered by score, each taken only if it resolves, scores above 0 and is not nested '
         "with one taken; the bit of lineage i is s_i / (1 + the sum of the taken scores), since VITAP's "
         'score has no stated maximum (the 1 is part of that form, not a cut). Claim sheets read their bits '
         'from search_taxon_claims, divided down to a sum of at most 1. No reader cuts at a threshold: each '
         "tool's own measure of support goes into the score by degree, and what an answer means is settled "
         'with the other signals in the table. The cap at 1 is what lets test_max_potential bound one test '
         'by its weight. To add a classifier: write its reader to this form, give its sheet a weight and say '
         'what its database covers. Among the names the values are subscores between 0 and 1, except an '
         "alignment's (PSSM_SCALE x a score in bits), which can pass 1 and fall below 0, and a site report's "
         '(its new positions / 70), which passes 1 when it newly covers more than 70 positions; their max '
         'potentials allow for that.\n'
         '\n'
         'The weights are tuned settings inside scoring code: they trade how much one kind of test counts '
         'against another, and no decision of an Episode turns on them. Refusing an unweighted sheet means '
         'evidence is never counted at a guessed weight.',
 'shows': 'from function_library.grading import differential_credit, taxon_candidates\n'
          "from function_library.grading import prodigal_calls  # importing a converter enters its family's "
          'weight\n'
          'from function_library.grading import feature_candidates\n'
          '\n'
          '# One over the typical strong value: a strong result of each kind of test counts about 1.\n'
          "assert differential_credit.sheet_weight('profile_scan:pfam@scan1') == 1 / "
          "differential_credit.TYPICAL_STRONG_VALUE['profile_scan']\n"
          '# A partial index whose strong share is small is weighed up, so its right answer is not worth a '
          "fraction of another's.\n"
          "assert taxon_candidates.sheet_weight('kraken2:standard_8gb@s1') == 1 / 0.068\n"
          '# Every claim sheet of searches carries the one weight of its family.\n'
          "assert taxon_candidates.sheet_weight('search_hits:blastp:refseq@q1') == "
          "taxon_candidates.SHEET_WEIGHT['search_hits']\n"
          '# Feature calls: the weight is per family of technique, entered by the converter.\n'
          "assert feature_candidates.sheet_weight('sequence_signal:prodigal:11:single@a') == 1.0\n"
          '# Evidence whose weight nobody stated is refused, never counted at a guess.\n'
          "for sheet_weight, test in ((differential_credit.sheet_weight, 'named_hits@x'),\n"
          "                           (taxon_candidates.sheet_weight, 'kraken2:other@s1'),\n"
          "                           (feature_candidates.sheet_weight, 'motif_scan:x@a')):\n"
          '    try:\n'
          '        sheet_weight(test)\n'
          '    except (KeyError, ValueError):\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('a test with no stated weight was weighed')\n",
 'runs': 'python',
 'seen_in': (('grading/differential_credit.py',
              'TYPICAL_STRONG_VALUE with its derivation as a comment, SHEET_WEIGHT, sheet_weight by the '
              'family of the test'),
             ('grading/taxon_candidates.py',
              'TYPICAL_STRONG_VALUE per sheet and database, is_claim_sheet and the one claim weight, '
              "sheet_weight's refusal; the readers _kraken2, _genomad and _vitap putting each tool's output "
              'into bits of at most 1'),
             ('grading/feature_candidates.py',
              "SHEET_WEIGHT empty until converters enter weights, sheet_family, sheet_weight's refusal"),
             ('grading/prodigal_calls.py',
              "a converter entering its reader and its family's weight on import"),
             ('grading/blast_claims.py', 'a converter entering the weights of the two similarity families'),
             ('grading/infernal_calls.py', 'a converter entering the weight of the family_model family'),
             ('grading/search_taxon_claims.py', "the claim sheets' bits, divided down to a sum of at most 1"),
             ('grading/msa_alignment_sheet.py',
              "PSSM_SCALE, which puts an alignment's bits on the scale of the other tests"),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'imports every converter whose sheets it will hold, so their weights are entered')),
 'leads_to': (('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               "the bound of one more test, which is its weight because a test's values are at most 1"),
              ('grading/lessons/candidate_measurements/candidate_measurements/one_test_one_graded_sheet_held_in_receipt_order.py',
               'what one test is, whose values are weighed here'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               "the Episode's three layers of code these weights sit in: graders, subscoring sheets and the "
               'scoring sheet that weighs them'))}
