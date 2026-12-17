LESSON = {'topic': 'The whole answer chosen and scored by code, with one simple coherence term filled in and named '
          'slots for the rest',
 'use_when': 'the final answer is a set of parts chosen among rivals, the set should score by how its parts '
             'agree with each other and with the whole, and coherence is to be built up one measured term at '
             'a time',
 'files': ('messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': 'Code chooses the whole answer and scores it at every go (`genome_annotation`): organism factor * '
         'set coherence * the sum over the chosen feature calls of [feature call score * (1 + annotation '
         'score) * agreement * part coherence]. Rival parts must be chosen between, and the most parts with '
         'the best coherence give the highest score. Each feature call takes the better of its two leading '
         'annotations, or none, by its term, so a call with no annotation counts for its own score; rivals '
         'are taken from the highest term down. Agreement, the one coherence term filled in, is TAXA_FLOOR + '
         "(1 - TAXA_FLOOR) * the share of the hits behind the annotation from the leading taxon's family, "
         "because evidence from the organism's neighbourhood should reinforce the score; it can make the "
         'second annotation win. Evidence that names no organism has agreement 1, since it cannot disagree '
         'with the organism. Part and set coherence are named slots at 1.0 until a measured term fills them. '
         'The genome score earns no credit. Fixed numbers: the two leading lines the scheme compares, '
         "TAXA_FLOOR 0.5 (the library's BLAST claim floor) and the slots at 1.0, constants inside scoring "
         'code that no decision of the model turns on.',
 'leads_to': (('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'the whole path of coherence in this tree: which form of factor fits which kind of agreement, '
               'the smaller cases below the whole answer, and what the agreement term needs the annotation '
               'child to send up'),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               'the taxa factor the agreement term borrows: how the share of hits in one family is read from '
               'the taxonomy, and why the floor is 0.5'),
              ('episodes/lessons/gene_annotation/rivals_kept_and_the_two_leaders_told_apart.py',
               'why the rival feature calls and annotations this choice is made between are all still held: '
               'below the root rivals are kept and told apart, never removed'),
              ('episodes/lessons/gene_annotation/credit_is_progress_the_genome_score_is_the_answer.py',
               'why the genome score earns no credit, and what the credit counts instead'))}
