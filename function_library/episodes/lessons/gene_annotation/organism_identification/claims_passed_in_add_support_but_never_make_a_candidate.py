LESSON = {'topic': "Evidence passed in from another Episode's searches raises the candidates it agrees with but never "
          'makes a candidate; a claim with no candidate to support waits, and a finer one earns half once',
 'use_when': 'evidence handed in from elsewhere (another kind of search, a whole-genome hit) should raise '
             'the score of answers it agrees with, but must not create an answer by itself, and should be '
             'scored by code with no new commission',
 'files': ('messages/read_from_parent.py', 'credit.py', 'task.py'),
 'says': "Taxon claim sheets passed in as evidence_refs (the taxa a database search's hits name, each with a "
         'bit, one search summing to at most 1) raise the score of every listed candidate that is the '
         'claimed taxon or lies inside it, and never make a candidate. Evidence of another kind adds to the '
         'organism side by automatic scoring, as a claim does for feature calls, with no new commission. A '
         'claim that no candidate is or lies inside waits, with its reason: finer_than_its_candidate (it '
         'agrees with a listed candidate and is finer) earns half its weighted bit, once, because a finer '
         'claim consistent with what is called is worth something before any run can confirm it; '
         'no_candidate_on_its_lineage and taxon_not_in_taxonomy earn nothing, and the second is listed so '
         'the gap shows rather than guessed. A claim earns at most its weighted bit, once. The model is '
         'shown the waiting claims, so that a run able to name taxa at that depth may confirm one. With no '
         'claim sheet held the sheet is exactly what it is without claims. Where the parent merges the '
         'claims of its other children into its own copy of the same sheet, as the root of gene_annotation '
         'does, this path inside the Episode is not fed.',
 'leads_to': (('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'the scoring code in full: a claim also moves the two leaders and its test is paid that '
               'differential, its bit is paid at most once through its half and any later entry, and why a '
               'claim waits is read from the candidates listed at the end'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               "where the claims come from and where they earn in the whole tree: other Episodes' searches "
               "keep them, the parent's own sheet scores them over this Episode's records, and when evidence "
               'for another part needs a checking Episode instead'),
              ('tools/lessons/blast_claim_keeping/keep_taxon_claims/keep_taxon_claims.py',
               'how a claim sheet is made from one graded search: one claim per taxon the hits name, from '
               'the closeness and the covered share of its best hit, about the sequence a translated or cut '
               'query came from'),
              ('grading/lessons/ncbi_taxonomy/prepared_taxonomy/the_taxa_of_every_sheet_placed_on_one_prepared_taxonomy.py',
               'why a claim needs to carry only a taxon id, and how a taxon the prepared taxonomy does not '
               'hold is reported rather than guessed'))}
