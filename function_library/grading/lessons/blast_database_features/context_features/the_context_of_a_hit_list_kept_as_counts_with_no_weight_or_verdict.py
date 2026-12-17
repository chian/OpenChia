LESSON = {'topic': "The support and the context of a search's whole hit list as data: counted by sequence group so "
          'repeats add no vote, kept apart by measuring method, classed by what the source reported, with no '
          'weight, no probability and no verdict made of them',
 'use_when': 'summing up many hits of a search for a parent or a later scoring step, where the same '
             'reference sequence can come back several times, where the per-candidate number is a relative '
             'weight and not a calibrated chance, and where the hit list says more than its scores (the taxa '
             'of the hits, the kind of source and the assembly quality of each reference, how common each '
             'candidate is in the searched database), which is to be shown as numbers and counts without '
             'code deciding what it means',
 'files': ('messages/internal_summary.py', 'messages/final_to_parent.py'),
 'with': ('rank_entry', 'taxonomy_features', 'quality_entries', 'representation_entries'),
 'says': 'Point. Report the whole hit list as measurements: support in sequence groups (the hits collapsed '
         'by demonstrated identity), never in hits, with the repeats counted apart; measurements kept per '
         'field and per the method that made them, never pooled; the kind of source of each reference as a '
         'class of a fixed vocabulary read only from fields the source reports. Compute no weight, '
         "probability or verdict from the context (no 'outlier', no 'horizontally transferred', no "
         "'contaminated'), and where the finding does carry a weight, say that it is not a probability.\n"
         '\n'
         "Why. The taxonomy and the sources enter no weight of the grading's probability model: source "
         'quality or taxonomic spread alone diagnoses neither horizontal transfer, contamination nor '
         'function, and no weighting of them has been worked out. Having every piece of the search as data '
         'comes before any formula over them, so they are kept for a later scoring or an investigation '
         "decision to use without extracting the search again. Where how closely the hits' taxa sit together "
         'is to change a value, that is done by the rule that values a hit list '
         '(hit_list_claim.claim_value), not here.\n'
         '\n'
         'The support (grading_features). supporting_group_count, total_group_count and '
         'groups_without_function are groups; duplicate_hit_count, the hits that only repeated a group, is '
         'reported apart, beside sequence_identity_unresolved (whether identity across hits stayed unknown), '
         'so a reference returned five times does not look like five independent ones and the parent sees '
         "when the grouping itself is uncertain. conditional_weight is the function's weight under the "
         "grading's reference-kernel model, conditional on the functions the hits name: a single named "
         "function can get weight 1 without that proving it, and the form's meaning says it is not a "
         "probability. representation_adjusted_weight is the same weight divided by each function's count in "
         'the searched database and normalised again, present only when counts matching that database were '
         'supplied and every function the hits name has a count above 0; the database counts are the one '
         'piece of the context that enters a weight.unannotated_fraction and groups_without_function show '
         'how much of the result names no function, competing_function_count how many other functions share '
         'the weight, and search_limit_reached whether the hits reached the requested limit, so more may lie '
         'beyond them.\n'
         '\n'
         "The context (context_features), one retained grading in, {'taxonomy', 'source', 'representation', "
         "'functions'} out, every piece validated against a table of this module (RANK_RULES, QUALITY_RULES, "
         'CLASS_RULES, REPRESENTATION_ROW_RULES, FUNCTION_RULES):\n'
         '- taxonomy_features and rank_entry: the rank rows in the order of RANKS, top rank down to species; '
         'a rank outside RANKS is not read. Per rank, the groups with exactly one taxon there, the ambiguous '
         'and the unknown ones, the distinct taxa among the first, the share of the commonest (absent when '
         'no group has exactly one taxon), and as the sheet gives them the fraction of group pairs sharing a '
         "taxon and the agreement with the target's own taxon (absent when that taxon is not known at the "
         'rank). top_rank_mixing, whether the groups fall in more than one taxon at the top rank, is read '
         "from the first of 'superkingdom' or 'domain' that has a group of one taxon, and left out when "
         'there is none: no mixing is not assumed. Both names are listed because older taxonomy records call '
         "the top rank 'superkingdom' and newer ones 'domain'.\n"
         '- the source (blast_source_class): source_class reads three reported fields of one association, in '
         'order, and the first found in its table decides: a genome note that it was derived from a '
         "metagenome or a single cell, then the assembly level, then a curated database's reviewed or "
         'unreviewed status of its own entry. So a reference noted as derived from a metagenome is '
         "'metagenome_derived' whatever assembly level it reports. No name, title or description is read; a "
         "value the table does not hold, or no field, is 'unclassified' with no basis. source_class_counts "
         'counts a group once under each distinct class its hits carry: duplicates never raise a count, a '
         "group whose hits come from two kinds of source counts under both (as the sheet's taxonomy counts), "
         "a group with no association counts as 'unclassified', and an association that is itself "
         "unclassified adds 'unclassified' to its group beside any other class. A class is not a weight: a "
         'cultured, closed genome or a curated entry is a different kind of evidence from a metagenome '
         'assembly, and a metagenome is the less reliable source, but how a class should move a weight is '
         'for a later scoring once real values have been seen. A class says only what the source reported: a '
         'complete assembly does not establish that the organism was cultured. The tables are a parameter: '
         'DEFAULT_TABLES holds only the exact strings the services document, matched exactly, so a '
         "differently written value falls to 'unclassified'; a real report's strings are to be checked "
         'against them before the classes are relied on, and a designer whose source writes them otherwise '
         'passes its own tables, which are checked on every call.\n'
         '- quality_entries: one row per reported assembly measurement (completeness, contamination, contig '
         'count, N50, total length) and the method that measured it, with its count and, where given, '
         'minimum, maximum and mean; a field outside QUALITY_FIELDS is passed over. These are reported '
         'measurements, not grades.\n'
         '- representation_entries: how often each function occurs in the searched database, from a profile '
         'of the database supplied independently, never from the returned hits, one row per function the '
         'profile counts or the hits name (no rows when no profile was supplied). adjustment_available is '
         'true only when the sheet found no reason against the counts (they match the database, its release '
         'and scope); a row can still carry its counts when it is false, so a reader looks at '
         'adjustment_available before relying on them.\n'
         '- per function: its own taxonomy summary and, when the profile gave one, its database_fraction, '
         'checked to lie from 0 to 1.\n'
         "The context tables write optional rules in the wrapped spelling (('optional', rule)); no form is "
         'built from them. No Episode of this library calls context_features yet: the database-search '
         'Episodes return only grading_features.\n'
         '\n'
         "Fixed things. RANKS, the top-rank names, QUALITY_FIELDS and the source classes are the data's own "
         'names, and the order in which source_class reads its three fields is part of the automatic '
         'classing inside a grading, which only records a class; no decision of an Episode turns on them. '
         'There are no tuned numbers.',
 'shows': 'from function_library.grading.blast_database_features import context_features\n'
          'from function_library.grading.blast_source_class import source_class\n'
          '\n'
          'def genus(counts):\n'
          "    return {'rank': 'genus', 'taxon_group_counts': counts, 'unambiguous_group_count': "
          'sum(counts.values()),\n'
          "            'ambiguous_group_count': 0, 'unknown_group_count': 0, 'same_taxon_pair_fraction': "
          'None,\n'
          "            'target_matching_fraction': None, 'target_conflicting_groups': None}\n"
          '\n'
          "sheet = {'schema': 'blast_database_sheet', 'taxonomy': {'ranks': [genus({'561': 2})]},\n"
          "         'functions': [{'function': 'EC 2.7.7.7', 'taxonomy': {'ranks': [genus({'561': 2})]}}],\n"
          "         'sequence_groups': [{'group_index': 0}, {'group_index': 1}],\n"
          "         'hits': [{'sequence_group_index': 0, 'associations': [{'assembly': {'assembly_level': "
          "'Complete Genome'}}]},\n"
          "                  {'sequence_group_index': 0, 'associations': [{'assembly': {'assembly_level': "
          "'Complete Genome'}}]},\n"
          "                  {'sequence_group_index': 1, 'associations': [{'origin': {'genome_notes': "
          "['derived from metagenome']}}]}],\n"
          "         'source_quality': {'numerical_summaries': [\n"
          "             {'field': 'completeness_fraction', 'quality_method': 'CheckM', 'count': 1, "
          "'minimum': 0.9, 'maximum': 0.9, 'mean': 0.9},\n"
          "             {'field': 'completeness_fraction', 'quality_method': 'BUSCO', 'count': 1, 'minimum': "
          "0.8, 'maximum': 0.8, 'mean': 0.8}]},\n"
          "         'database_representation': {'available_for_adjustment': True, 'reasons': [], "
          "'function_representation': [\n"
          "             {'function': 'EC 2.7.7.7', 'database_sequence_count': 50, "
          "'database_total_sequence_count': 1000,\n"
          "              'database_fraction': 0.05}]}}\n"
          "context = context_features({'sheet': sheet, 'probabilities': {}})\n"
          "assert context['source']['class_counts'] == [{'source_class': 'complete_genome', "
          "'sequence_group_count': 1},\n"
          "                                             {'source_class': 'metagenome_derived', "
          "'sequence_group_count': 1}]\n"
          "assert [row['quality_method'] for row in context['source']['quality']] == ['CheckM', 'BUSCO']   # "
          'never pooled\n'
          "(function,) = context['functions']\n"
          "assert function['database_fraction'] == 0.05 and "
          "function['taxonomy']['ranks'][0]['dominant_taxon_share'] == 1.0\n"
          "assert 'top_rank_mixing' not in context['taxonomy']          # no top rank in the summary: mixing "
          'is not assumed\n'
          '\n'
          "mag = {'origin': {'genome_notes': ['derived from metagenome']}, 'assembly': {'assembly_level': "
          "'Complete Genome'}}\n"
          "assert source_class(mag) == {'source_class': 'metagenome_derived', 'basis': 'genome_notes'}\n"
          "assert source_class({'assembly': {'assembly_level': 'complete genome'}}) == {'source_class': "
          "'unclassified', 'basis': None}\n",
 'runs': 'python',
 'seen_in': (('grading/blast_database_features.py',
              'context_features and its steps rank_entry, taxonomy_features, quality_entries and '
              'representation_entries, with RANKS, TOP_RANKS, QUALITY_FIELDS and the rule tables; in '
              'grading_features, the counts in groups, duplicate_hit_count and the two weights, and in '
              "MEANINGS the words 'not a probability'"),
             ('grading/blast_source_class.py',
              'source_class, the three reported fields read in order and matched exactly; DEFAULT_TABLES, a '
              'parameter checked on every call; source_class_counts, once per group per class'),
             ('grading/feature_rules.py',
              "validated checks every piece of the context; valid checks a function's database_fraction read "
              'beside its table'),
             ('grading/sequence_homology_evidence_blast_database_grader.py',
              'where the sheet these counts are read from is built: the hits collapsed into sequence groups, '
              'the taxonomy by rank, the source quality summaries per field and method, the database '
              'representation, and the weights'),
             ('grading/hit_list_claim.py',
              "claim_value: the place where how closely the hits' taxa sit together does change a value")),
 'leads_to': (('grading/lessons/blast_database_features/grading_features/a_finding_read_by_code_from_a_kept_grading_and_checked_by_the_table_its_form_is_built_from.py',
               'the first half of the database reader: how the support counts are read, checked against '
               'their table and turned into the form the parent reads'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/build_database_sheet/one_database_search_graded_into_a_sheet_each_reference_once_and_what_the_list_cannot_show.py',
               'how the sheet collapses the hits into sequence groups, on which every count here rests, and '
               'where the taxonomy, sources and database census it summarises are kept'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/calculate_database_probabilities/function_weights_summed_over_sequences_from_a_kept_sheet_not_the_value_of_a_claim.py',
               'where the conditional weight comes from, and why it is a relative spread of the matches and '
               'not a probability'),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               "the one place where how closely the hits' taxa sit together does change a value: the claim a "
               'ranked hit list makes'))}
