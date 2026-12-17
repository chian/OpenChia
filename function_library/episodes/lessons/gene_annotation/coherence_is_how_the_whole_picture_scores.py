LESSON = {'topic': 'Coherence is how the whole picture scores: where a part must agree with the rest, its score is '
          'multiplied by a measure of that agreement; parts that need not agree add',
 'use_when': 'scoring an answer made of many parts so that the whole scores by how its parts fit together '
             'and with what else is known, not as parts each scored alone; deciding where to multiply by '
             'agreement and where to add; merging several kinds of evidence, a hierarchy of candidates, a '
             'ranked list of hits, or one setting of the whole input that another source also speaks to',
 'files': ('messages/internal_summary.py',
           'credit.py',
           'messages/final_to_parent.py',
           'messages/msg_to_child.py',
           'task.py'),
 'says': 'Coherence is how the whole picture scores. A part is never scored alone where it must agree with '
         'something else that is held: its score is multiplied by a measure of that agreement, so a '
         'disagreement shows in every score built on it and agreement raises it. What are separate '
         'contributions, which need not agree with each other, add: more feature calls, more tests of one '
         'kind, more support on one lineage. Pick the form of the factor by what a disagreement should do. A '
         'factor between a floor and 1 discounts and never erases (the hit list, the agreement of an '
         'annotation with the organism). A pure multiple outside everything else makes the rest worth '
         'nothing until that thing is there (the organism). A share (1 + s) / (1 + m) keeps another reading '
         'possible and makes it pay for going against what is held (the genetic code). An offset product '
         'makes several kinds that agree earn more than the same amount from one kind, while a kind with '
         'nothing yet erases nothing. A factor that every candidate shares ranks nothing: to change which '
         'candidate wins, agreement must be measured per candidate.\n'
         '\n'
         "The simple examples, smallest first. Inside one ranked list of hits: an answer's value is its top "
         'hit x run / (run + 1) x (0.5 + 0.5 x the share of the hits of that run in the family of the '
         'first), because a good list is a good top hit, the same answer held down the ranking (no better '
         'hit and no controversy) and top hits from one part of the tree. It is never a mean of the hits: '
         'the top hit carries the value, and the hits below it count only by how long they hold its answer '
         "and where their taxa sit. A test that is no ranked list gives its candidate's largest measurement "
         'instead. Within one sheet of nested candidates: support on one lineage adds, since a vaguer call '
         'and a finer one are different supporting pieces of one answer and never rivals; only candidates on '
         'different branches compete, and the finest candidate the tools agree on scores most. The taxa the '
         'hits of a search name come in as claims: a claim adds to every candidate that is its taxon or lies '
         'inside it and never opens one, so a technique of another kind adds up on the same lineage. Among '
         'features nested by type the support flows the other way: a whole has the support of its parts. '
         "With flat answers there is no nesting to add along. One sheet held against another Episode's: a "
         'sequence has one genetic code, so tests under different codes are alternatives and never added, '
         'only the best supported code is held, and each test counts for (1 + s) / (1 + m) of itself, s the '
         "organism's support of its code and m its highest support of any code; the share multiplies every "
         "bit the test states, so overturning the organism's code costs the same whatever the number of "
         'genes. Nothing forbids the other code: every code is offered, the expected first, each with its '
         'share shown. Across kinds of evidence: prod_i (1 + K v_i) ** w_i - 1, linear in one kind alone, '
         'larger for the same total spread over kinds, because evidence of several kinds should always '
         'outweigh the same amount from one; the credit unit each kind is commissioned with is set so that '
         'no one kind dominates by accident. The organism stands outside that product as a pure multiple, so '
         'an annotation its evidence gives zero stays zero and no score comes from an organism call alone. '
         'The whole answer: organism factor x set coherence x the sum over the chosen feature calls of '
         '[feature call score x (1 + annotation score) x agreement x part coherence]. Feature calls add, '
         'since the whole scores most with the most features and the best coherence; rival feature calls are '
         'chosen between, and each feature call takes the better of its two leading annotations or none. '
         'Agreement is the per-annotation coherence the organism factor cannot give: 0.5 + 0.5 x the share '
         "of the hits behind the annotation in the leading taxon's family, the same floor and rank as the "
         'hit list, so it can make the second annotation win. Evidence that names no organism (a profile '
         'family) has agreement 1: held at the floor it would halve the term, and such an annotation scoring '
         'below 1 over its kinds of evidence would lose to no annotation. A coherence term not measured yet '
         'is a named slot at 1 (part coherence, set coherence), returned with the score, so it has its place '
         'and changes nothing until it is filled.\n'
         '\n'
         'What agreement needs from the child is small: per candidate, the taxon ids of the hits behind it '
         'with their counts. The head gathers them from its searches, returns them as one selectable field '
         "of controlled data, the parent's commission asks for that field, its reader keeps them on each "
         "row, and the parent's code scores with them; the head's own score does not read them.\n"
         '\n'
         "These terms are the task score: it picks the answer and can fall when a choice flips. The root's "
         "model is shown the whole answer's score with its factors and counts; the steps earn credit, which "
         'is progress and a separate number. Where the same arithmetic also merges credits (the offset '
         "product of the evidence credits, the organism's credit as a pure multiple of the root's), the "
         'score and the credit never read each other.\n'
         '\n'
         'Fixed numbers: the floor 0.5 and the family as the rank where taxa are compared, K = 1 (EPSILON '
         "0.5, a pair of kinds weighs as much as one kind alone), every weight 1, the organism's weight 1, "
         'the slots at 1 and the two leading annotations a feature call chooses from are constants of '
         'scoring code: they set how hard a disagreement discounts and how much agreement across kinds '
         'earns, and no decision of an Episode turns on them.',
 'seen_in': (('grading/hit_list_claim.py',
              'claim_value, taxa_share and family: the coherence of one ranked list, top hit x run / (run + '
              '1) x the taxa factor with its floor TAXA_FLOOR'),
             ('grading/blast_claims.py',
              '_claims_of_place counts the run before anything different (another call, frame or strand; '
              'hits that make no call are passed over) and the taxa share of that run; claim_bit carries one '
              'value per place into the sheet of feature calls'),
             ('grading/differential_credit.py',
              'test_value: a ranked list values a candidate by claim_value of its block, any other test by '
              'its largest measurement, so the same reading of a list scores the product candidates of the '
              'annotation head'),
             ('grading/candidate_measurements.py',
              "_database_search keeps each hit's rank and taxon id with its value for the list rule; "
              '_hit_organisms counts the taxa of the hits behind each candidate, ids and counts, which no '
              'score of the head reads'),
             ('grading/taxon_candidates.py',
              "target_table and lead_rivals: a candidate's move is the test's bits summed along its lineage, "
              "rivals are only off the leader's lineage, a finer candidate's entry earns what it adds, a "
              'taxon claim adds to every candidate that is or lies inside it and opens none'),
             ('grading/search_taxon_claims.py',
              "the taxa a search's hits name become claims for the organism's sheet: a search made for "
              "features adds to the organism's candidates"),
             ('tools/blast_claim_keeping.py',
              'keep_blast_claims keeps, from the hits of one search and in one step, its feature claims and '
              "its taxon claims, the latter on a source of the provider TAXON_PROVIDER, which the root's "
              'taxon_sources reads'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              "held_table and credit: the organism head's credit is that sheet's credit; a candidate's score "
              'is not the credit'),
             ('grading/feature_candidates.py',
              'target_table, parts and value: a slot scores S / (S + 1) at itself plus at every slot within '
              'it, the nesting flowing up; expected_readings, reading_share and held_readings: the code held '
              'against the organism, alternatives never added, the share multiplying every bit'),
             ('grading/prodigal_calls.py',
              "ALTERNATIVES: a gene finding states its code, its support for it (the finder's summed gene "
              'score, which a wrong code that breaks genes into pieces cannot raise) and the codes it stands '
              'for'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              "feature_calling: the organism head's records go with the commission, so feature calling's own "
              'sheet reads the candidate taxa; SELECTION: of the annotation head the root asks '
              'candidate_hit_organisms, the one thing agreement needs'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              'expected_readings: per sequence, the genetic codes of the leading candidate taxon and of its '
              "rival, each with that candidate's score, read from the organism records passed down; "
              'code_share in task.py reads it'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'code_share, offered_codes and the genetic_codes the model is shown: every code the length '
              'takes is offered, the expected first, each with the share a run under it counts for'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "the credit definition's one_reading, reading_share and share_applies_to, and MAX_POTENTIALS: "
              "a gene finding's most is priced at the share of its code"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              'candidate_hit_organisms: per target, the taxa of the hits behind each candidate, read from '
              "the head's table"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'candidate_hit_organisms, a selectable field of controlled data: ids and counts only, no '
              'records'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'sequence_homology_rows: the hit organisms are kept on each annotation row beside its score '
              'and enter no score there'),
             ('episodes/gene_annotation/credit.py',
              'hypervolume and axis_gain: the offset product over kinds of evidence, K from EPSILON, '
              "AXIS_WEIGHTS and AXIS_CREDIT_UNITS; root_credit: the organism's credit a pure multiple of "
              'everything'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              "annotation_score: the offset product of the axis scores times the organism's factor times the "
              "feature call's score, pure multiples outside the product; organism_table and taxon_sources: "
              "the root's taxon sheet over the organism head's classifications and the searching heads' "
              'taxon claims; genome_annotation: the whole answer with agreement, the choice among rivals and '
              'the two slots'),
             ('episodes/gene_annotation/messages/final_to_parent.py',
              'GENOME_ANNOTATION_FORM and GENOME_FEATURE_CALL_FORM: every factor goes up with the score '
              '(organism_factor, set_coherence, agreement, part_coherence, term, chosen, lost_to), so the '
              'score explains itself'),
             ('episodes/gene_annotation/task.py',
              "genome_annotation_view and INSTRUCTIONS: the model is shown the whole answer's score, its "
              'factors and the counts chosen, annotated and lost; the steps earn the credit, not this '
              'score')),
 'leads_to': (('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               'the smallest case in full: how a ranked hit list is cut into claims, where a run ends, and '
               "how the top hit's strength is scaled"),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'the nested case in full, for taxa and for feature calls: support adding along the nesting in '
               'each direction, and claims that wait for a candidate'),
              ('grading/lessons/feature_candidates/held_readings/one_reading_of_the_whole_sequence_weighed_by_the_organism.py',
               'the share case in full: why tests under different genetic codes are alternatives, and how '
               "the organism's code weighs each test"),
              ('episodes/lessons/gene_annotation/spread_over_several_kinds_of_evidence_earns_more.py',
               'the offset product across kinds of evidence, with worked numbers'))}
