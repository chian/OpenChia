LESSON = {'topic': "A parent that makes no claims: one child makes them, the parent's code puts each on its "
          "annotation's line and offers it to the children that can check its kind",
 'use_when': 'a candidate found by one child must be checked by another kind of evidence, and what the check '
             "finds should land on that same candidate's line of the parent's sheet",
 'files': ('task.py', 'messages/internal_summary.py', 'messages/msg_to_child.py'),
 'says': 'Claims are made, as an automatic step, in the child that finds the annotation, and passed up; '
         'making them is not a decision of the parent. The sequence-homology child turns its two leading '
         'annotations for a protein into claims (binds, catalyzes or transports a named molecule). The '
         "parent's code puts each on the line of the annotation it was made from (`on_line`) and offers it "
         "to every child whose claim contract lists its predicate (`CLAIM_CHECKERS`); the checker's row "
         "becomes that axis's row on the same line, so two children score one annotation. A claim check "
         'takes hours, so the model is told to spend checks where they tell the leading annotations apart: a '
         'claim the leader makes and its rival does not is worth more than one both make.',
 'leads_to': (('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               'the whole path this is one case of, beside taxon claims that count with no commission and '
               'findings that count only once another child writes them in'),
              ('tools/lessons/annotation_settling/settle_annotations/settling_after_a_unit_changed_the_candidates.py',
               'the step in the finding child that makes the claims by code after every unit that changed '
               'its candidates, and which annotations get them'),
              ('tools/lessons/claim_generation/generate_claims/one_set_path_for_the_claims_of_an_annotation.py',
               'how one annotation is turned into claims, each naming a molecule found by lookup'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_claim_tester_that_sends_rounds.py',
               'what the checking child does with the one claim it is handed'))}
