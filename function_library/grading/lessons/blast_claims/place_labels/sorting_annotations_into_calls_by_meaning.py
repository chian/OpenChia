LESSON = {'topic': "What has to be sorted by meaning before a hit list's claims can be counted: the labels of each "
          'place, family ids first, wordings otherwise',
 'use_when': 'deciding which hits of a search say the same thing when their annotations are worded '
             'differently, so that a run of agreeing hits is not broken by wording alone',
 'files': ('task.py',),
 'with': ('blast_claim_sheet',),
 'says': 'place_labels(grading, searched_mapping=None) returns, for each place of a graded search in the '
         'order of the places, the labels of its hits with the annotations the database gives them as '
         "written: [{'label', 'annotations'}]. A hit's label is its protein family id of the database "
         '(pgfam_id) when it has one, so two hits of one family are one label whatever their wording; '
         'otherwise the wording of its product, case and spacing apart. A hit with no annotation, or one '
         "whose product is a label of ignorance (uncharacterized_labels) other than 'conserved hypothetical "
         "protein', has no label and is not listed: it makes no call. 'Conserved hypothetical protein' keeps "
         'a label: unknowns are not counted as calls, except conserved hypotheticals. Which labels indicate '
         'the same thing is a judgement of meaning and is not made here; whoever calls blast_claim_sheet '
         'gives it as groups, one {label: group number} per place, the number 0 for a label that states '
         'nothing of what the feature is. A call is what an annotation indicates, not its wording, since '
         'names can be fluffy; and the judgement is made in the Episode that reads the search, not left for '
         'the root to settle. Compared as text, the wordings of one protein break apart: eleven hits with no '
         "family id and six wordings of one protein ('RNA-dependent RNA polymerase VP1', 'RdRp', 'VP1', ...) "
         'come out as ten calls. In the feature calling Episode the step that keeps the claims '
         '(tools/blast_claim_keeping.same_calls) asks one model call per place that has more than one label, '
         'showing it the annotations only and taking group numbers only, and raises when the answer does not '
         'give every item exactly one group; a place with one label needs no judgement and is group 1. Its '
         'hits and places are those of hit_statements and blast_claim_sheet, so a hit with no positions or '
         'no type is not listed either.',
 'leads_to': (('tools/lessons/blast_claim_keeping/same_calls/group_labels.py',
               'the one model call that gives the groups this function asks for: annotations only shown, '
               'group numbers only answered, and a partial sort refused'),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               'what the calls are for: each block of hits that make one call becomes a claim valued by its '
               'top hit, how far its run goes before a different call, and its taxa'),
              ('tools/lessons/blast_claim_keeping/keep_blast_claims/keep_feature_claims.py',
               'the step that, in the unit that fetched the search, groups the labels place by place, makes '
               'the claim sheet and keeps it, so no choice stands between the search and its claims'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the path from a graded search to a score that this sorting is one step of, and why it is the '
               'one place a model is asked between a graded result and its score'))}
