LESSON = {'topic': 'What a candidate table carries beside the scores and that enters no credit: the families, '
          'organisms and feature types of the hits behind each answer as ids and counts, and the hits that '
          'named nothing in three kinds kept apart (never asked, asked with no name, named only by a label '
          'of ignorance)',
 'use_when': 'returning with each candidate answer the facts behind it (which organisms, which protein '
             'families, which kinds of feature its supporting hits are) so a later step can decide how to '
             "use them; a search whose hits carry names that say nothing ('hypothetical protein'); a lookup "
             "of names that stops early so some hits were never looked up; telling apart 'not looked', "
             "'looked and found nothing' and 'found only an unknown' instead of one count of unnamed hits; "
             'deciding what an Episode reports that is not part of its credit',
 'files': ('messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': "Beside the candidates' scores a table carries facts for a later decision, as ids and counts that "
         'enter no score and no credit: they are not evidence weighed here. And the hits that name no '
         'candidate are neither dropped nor lumped together: they are counted in three kinds kept apart.\n'
         '\n'
         'THE FACTS BEHIND EACH NAMED ANSWER (candidate_table, per target, from the rows of search_hits). '
         "'function_identifiers' (product_families: the global protein family of each hit that names the "
         "candidate, with the number of hits carrying each, most first), 'identifier_sources' and "
         "'hits_without_identifier': an answer is a function, one function is named in several ways, and the "
         'identifiers of the proteins behind a name are read from its hits, never from a search by its name; '
         'the joining of names is a separate automatic step that passes each leading answer on with them. '
         "'hit_organisms' (product_taxa: the NCBI taxon id of each hit with counts, most first and ties by "
         "id, and 'hits_without_taxon'), so the Episode can return the organisms its evidence comes from. "
         "'hit_feature_kinds' (product_feature_types: the database's feature type of each hit, matched to a "
         'type of the one fixed list by database_feature_types.bvbrc_feature_kind, with '
         "'hits_with_unmapped_feature_type', values the matching does not cover yet, whose value stays in "
         "the sheet, and 'hits_without_feature_type'; the three add up to the candidate's hits), extracted "
         "now so a later step can decide how to use them. A hit's taxon id does enter the search's test "
         "value by another road (the share of a ranked block of hits in its top hit's family); these lists "
         'are the report, not that value.\n'
         '\n'
         "THE HITS THAT NAME NO CANDIDATE. A function name that is a label of ignorance ('hypothetical "
         "protein' and the others of uncharacterized_labels) names no candidate in any test, because it is a "
         'label of ignorance, not of positive knowledge. A hit all of whose names are such labels is kept as '
         "evidence instead (uncharacterized_hits: its value, on the scale of a candidate's value in that "
         "test, and its family) and shown as 'uncharacterized_hit_count', 'uncharacterized_best_value' "
         "(absent when there is none) and 'uncharacterized_families' (by family, the highest value first), "
         'because listing them tells whether the target is closer to something else unknown or to an '
         'actually named function, and by how much, and an unknown family is something a later investigation '
         'can start from. The head does not go out of its way to gather these: it gathers the names of the '
         'hits, sums up all of what it gathered, and that summary goes up whole. The parent then filters. '
         "The root's reading takes the candidates and their scores and leaves these counts out, because for "
         'its task a name that says only that nothing is known is uninformative, and read as a candidate it '
         'would mislead. The child sums up sensibly; the parent takes what informs its decision. A hit that '
         "names no function at all is NOT ASKED or NO PRODUCT: the naming of a search's hits asks for them "
         'in the order of their value and stops once the candidates settle, so the hits after the stop were '
         'never asked, and their function is unknown, not absent. hit_naming reads that naming record '
         "('not_asked') from the held hit-metadata product made from the search's report (None when none is "
         'held, or it has no naming record because every hit was asked); every other hit with no function '
         'was asked and carries none, and with no record every such hit counts as asked. Kept as one count, '
         'hits never looked up would read as hits that carry no function. Reading stops with ValueError when '
         'the naming record says more hits were not asked than the search has hits with no function (the two '
         'records disagree), or when one search report has more than one hit-metadata product.\n'
         '\n'
         'The other two tables carry facts of the same standing: the sheet of candidate taxa gives the '
         'leader, its rival, the deepest taxon they share and the waiting claims with their reasons; the '
         'sheet of feature calls gives with each row its rivals with the facts of the letters they share, '
         'its versions, the claims in it, the feature records that match it, and its strongest_hit (the '
         "highest bit of a database search's statement at the slot), given because an alignment score tells "
         'how likely an easy annotation of it is to be scored: the fastest points first. None of these '
         'enters a credit. The orders of these lists are presentation.\n'
         '\n'
         "Where they go: the sequence homology Episode's internal summary puts the candidates, counts and "
         "families into each target's finding, and its final_to_parent offers the organisms and feature "
         'types as the selectable fields candidate_hit_organisms and candidate_hit_feature_kinds, ids and '
         "counts only; the database's own values stay in the Episode's records.",
 'shows': 'from function_library.grading.candidate_measurements import (product_families, '
          'product_feature_types, product_taxa,\n'
          '                                                            uncharacterized_hits)\n'
          '\n'
          'def hit(index, product, value, family, taxon, feature_type):\n'
          "    return {'hit_index': index, 'product': product, 'value': value, 'pgfam_id': family, "
          "'taxon_id': taxon,\n"
          "            'feature_type': feature_type}\n"
          "hits = [hit(1, 'Cold shock protein CspA', 0.95, 'PGF_1', 562, 'CDS'),\n"
          "        hit(2, 'Cold shock protein CspA', 0.90, None, 562, 'CDS'),\n"
          "        hit(3, 'hypothetical protein', 0.85, 'PGF_9', 1280, 'CDS'),\n"
          '        hit(4, None, 0.80, None, None, None)]\n'
          '# Beside each named answer: the family, organism and feature type of every hit that names it.\n'
          "assert product_families(hits) == {'Cold shock protein CspA': ['PGF_1', None]}\n"
          "assert product_taxa(hits) == {'Cold shock protein CspA': [562, 562]}\n"
          "assert product_feature_types(hits) == {'Cold shock protein CspA': ['CDS', 'CDS']}\n"
          '# A hit named only by a label of ignorance is no candidate; it is kept as evidence with its value '
          'and family.\n'
          "assert uncharacterized_hits(hits) == [{'value': 0.85, 'pgfam_id': 'PGF_9'}]\n",
 'runs': 'python',
 'seen_in': (('grading/candidate_measurements.py',
              'candidate_table with _identity, _hit_organisms, _hit_feature_kinds and _uncharacterized; '
              'product_families, product_taxa, product_feature_types, uncharacterized_hits; hit_naming and '
              'the not-asked count in _read; search_hits, the rows they read'),
             ('grading/uncharacterized_labels.py', 'is_uncharacterized_label, the labels of ignorance'),
             ('grading/database_feature_types.py',
              "bvbrc_feature_kind, the database's feature types matched to the fixed list"),
             ('tools/bvbrc_hit_metadata.py',
              'name_hits, which asks for the hits in the order of their value, stops once the candidates '
              'settle, and writes the naming record'),
             ('grading/taxon_candidates.py',
              'taxon_table: leader, rival, agreed_taxon_id and the waiting claims'),
             ('grading/feature_candidates.py',
              'feature_table: rivals with overlap_facts, versions, claim_count, feature_refs, strongest_hit'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              "the candidates, counts and families put into each target's finding"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'candidate_hit_organisms and candidate_hit_feature_kinds offered as selectable fields, ids and '
              'counts only'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              "sequence_homology_rows and read_from_child: the parent filters the head's summary, taking "
              "each target's candidates with their scores, identifiers, organisms and feature types and "
              'leaving out the counts of hits whose names say only that nothing is known')),
 'leads_to': (('grading/lessons/database_feature_types/bvbrc_feature_kind/closed_vocabularies_of_ours_and_how_outside_words_enter_them.py',
               "the closed list of feature types the hits' types are matched to, and why a label of "
               'ignorance names no candidate but is counted'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/what_comes_back_and_what_goes_up_in_dense_form.py',
               'what of these facts the Episode passes up, in what form, and which only when the parent '
               'selects them'),
              ('grading/lessons/candidate_measurements/candidate_measurements/one_test_one_graded_sheet_held_in_receipt_order.py',
               'how the same hits are read into tests and one value per candidate'))}
