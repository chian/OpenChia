LESSON = {'topic': "A ranked hit list's claim for a candidate is valued by its top hit, how far its block runs before "
          "a different answer, and whether the block's taxa sit together",
 'use_when': 'a search returns a ranked list of hits that each name an answer, and the value of one answer '
             'should rise when the hits below its top hit agree with it and come from one part of the tree, '
             'not from the mean of the hits',
 'files': ('credit.py',),
 'says': 'Every database search claim is valued by one rule (hit_list_claim.claim_value): top x run / (run + '
         "1) x (0.5 + 0.5 x share). top is the value of the candidate's highest-ranked hit (0 to 1), run the "
         'ranks of its hits before the first later hit that names another candidate, share the fraction of '
         'those hits whose taxon lies in the family of the first. It reads a hit list as an expert does: a '
         'good top score; the same answer holding down the list, which says there is no better hit in the '
         'database and no controversy; and top hits from one part of the tree. A lone top hit with a '
         'different answer right below counts half; a block whose taxa share no family keeps half. Labels of '
         'ignorance name no candidate and do not end a block. The 0.5 floor and the family rank are tuning '
         'constants of scoring code; no decision of an Episode turns on them.',
 'leads_to': (('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               'The rule in full: what ends a run, how the family of the taxa is found, why each constant is '
               'what it is, and its other use on the feature claims of a search.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               "Where a claim value goes next: it is one candidate's value in one test, summed on the "
               "database-search subscoring sheet and weighed into the candidate's score."),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/fetched_graded_and_kept_in_the_one_extract_go.py',
               'Where the hit list it reads is made: the search child grades the report, names the hits in '
               'the order of this value until the candidates settle, and keeps the observations.'))}
