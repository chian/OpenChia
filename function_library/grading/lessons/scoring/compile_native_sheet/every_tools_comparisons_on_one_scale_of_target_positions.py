LESSON = {'topic': 'Putting the results of different search tools on one scale: each alignment read as the target '
          'positions it pairs, valued 0 to 1, and compiled as the best per position, the mean over the tools '
          'that searched and the geometric mean over the required regions',
 'use_when': 'several tools (database searches, pairwise comparisons, profile searches) measure one thing, '
             'how the residues of a target correspond to a reference, and their results must be compared, '
             'summed by a credit or reported on one scale; a repeated or overlapping hit must add nothing; a '
             'graded result that cannot be read must be refused rather than scored as a zero; adding a '
             'reader for another tool',
 'files': ('credit.py', 'messages/internal_summary.py'),
 'with': ('comparison_weight',
          'intervals',
          'route_native_grading',
          'blast_comparisons',
          'hmmer_comparisons',
          'A101ScoringUnavailable'),
 'says': "Results of different tools that measure the same thing are put on one scale by making the target's "
         'position the unit. Each graded result is turned into comparison rows, one per alignment, that name '
         'the positions of the target it pairs; each row is valued from 0 to 1 by how strong it is and how '
         'much of its reference it pairs; and the rows of a target are compiled position by position: the '
         'strongest row at each position, the mean over the tools that searched the target, the geometric '
         'mean over the required regions. So a BLAST hit, a HMMER domain and a pairwise comparison can be '
         'compared, summed and weighed by a credit, and a repeated result or a second reference over the '
         "same residues adds nothing (the docstring: 'A repeated result or another reference on the same "
         "residues cannot add an independent vote'). The sheet calls its value "
         "'native_correspondence_index_not_function_probability': it says how much of the target is matched "
         'and how strongly, never which function holds, and it leaves a function-specific index and a '
         "whole-target index 'not_assessed'. Everything here is automatic code: no model call, no choice.\n"
         '\n'
         'The path, in grading/scoring.py.\n'
         "(1) route_native_grading picks the reader from the sheet's schema: hmmer_search_sheet goes to "
         "hmmer_comparisons, any schema beginning 'blast_' to blast_comparisons ('Hard-coded schema "
         "dispatch. Neither callers nor models name a route.'). Grading happens by code on the go that made "
         "the result, so the route is the sheet's own kind, never an argument, and a sheet no reader is "
         'written for is refused, not guessed at.\n'
         '(2) A reader walks the aligned strings the grader kept and recalculates no score. The two readers '
         "are one piece adjusted for each tool. The same in both: bits and E-value are the grader's; each "
         "row gives 'target_intervals' (one zero-based [p, p+1] block for each target position paired), "
         "'reference_paired_count' (the distinct reference positions paired), 'reference_length', "
         "'target_symbols' and 'residue_pairs'; and a walk whose count of paired positions differs from the "
         "grader's count is refused (a101_native_map_conflict). Adjusted in blast_comparisons: it reads the "
         'pairwise sheet (one subject; a sheet with no reported alignment gives no rows) and the database '
         "sheets (blast_database_sheet and its record-locator and population forms, each hit's HSPs named "
         "through hsp_source_map and hsp_components); it turns BLAST's one-based starts into zero-based "
         "ones; '-' is its only gap; the reference is the hit and the hit's length the denominator; it adds "
         "'alignment_identity', identical pairs over all alignment columns, which comparison_weight uses for "
         'BLAST only; and it reads only blastp (any other program raises '
         'a101_translated_or_nucleotide_map_not_bound: the map of a translated or nucleotide search onto the '
         'query is not made). Adjusted in hmmer_comparisons: it joins each domain of the sheet to exactly '
         'one domain of the scores by its record key; it takes the coordinates the grader recorded and also '
         "requires the walk to end on them; '.', '-' and '~' are gaps; and which side is the target depends "
         "on the program ('with phmmer's query-profile orientation intact'). In phmmer the searched sequence "
         "is the query made into a profile, so the target's positions are the model's coordinates and the "
         "reference is the database sequence (the denominator is that sequence's length); in hmmsearch and "
         'hmmscan the target is the sequence side and the reference is the profile (the denominator is the '
         "profile's length); the row says which under 'orientation'. A designer who adds another tool writes "
         "one more reader that gives the same row, with the target's positions the right way round and the "
         "reference's own length as the denominator, gives the tool a scale in SCALES, and sends its sheet's "
         'schema to that reader in route_native_grading; read_details lets through only the HMMER sheet and '
         "sheets whose schema begins 'blast_', so the index over every tool takes the new tool's results "
         'only once that test names its schema too.\n'
         '(3) comparison_weight values one row: native_strength = 1 - exp(-s x max(bits, 0)), with s 0.025 '
         'per bit for BLAST and 0.020 for HMMER, which rises with the score and saturates (BLAST 40 bits '
         '0.63, 100 bits 0.92, 200 bits 0.99; a HMMER domain of 50 bits 0.63; a negative score counts as 0); '
         "times reference_paired_fraction, the reference positions paired over the reference's length, so a "
         'short local match on a long reference is held down; times identity_factor, 0.5 + 0.5 x '
         'alignment_identity for BLAST (an alignment with no identical pair keeps half its weight) and 1.0 '
         'for HMMER.\n'
         '(4) intervals unites half-open blocks so each position is counted once, never summed. With '
         "merge_adjacent True touching blocks are joined, since a row's [p, p+1] blocks are only how "
         'positions are written; with False touching blocks stay apart, which compile_native_sheet uses for '
         'the required regions, so two regions that touch are scored each on its own. Where the regions are '
         "made from a scope's segments by native_correspondence._regions (read_details over the scope's own "
         "subjects, the candidate measurements, the alignment tool's search_rows), touching blocks are "
         "joined there first, so touching segments of one target's scope arrive as one region; the BLAST "
         "search tool's ordered_hits passes the whole query as one region.\n"
         '(5) compile_native_sheet(rows, supplied_length=, regions=, profile=): for each region and each '
         "algorithm of the profile, the strongest weight at each position over that algorithm's rows, summed "
         "and divided by the region's length; then the mean over the algorithms of the profile; then the "
         'geometric mean over the regions, so a region with no correspondence makes the value 0, and no rows '
         'give 0. Without regions the region is the whole target. The profile is the algorithms that were '
         "run on the target, given by who produced the results ('Included algorithms are selected from "
         "producer identities, never by score'): an algorithm in it with no row counts 0 in the mean, and a "
         'row of an algorithm outside a given profile is refused.\n'
         '\n'
         'Two ways it is called, and when each is right.\n'
         '- The value of one reference in one test: the rows of one reference from one tool. The candidate '
         'measurements value a hit of a database search (rows grouped by hit), a family of a profile scan '
         "(grouped by family) and a pairwise comparison this way, over the target's length and the scope's "
         'regions; the BLAST search tool orders its hits by it over the whole query, and the alignment tool '
         "values the hits it plans from. The rows are of one tool, so the mean over tools is that tool's "
         'value. This is the value a credit weighs: use it when each reference must be put on one scale so '
         'candidates can be compared.\n'
         '- The index of a target over every tool: NativeCorrespondenceScoring.read_details '
         '(grading/native_correspondence.py) reads only the records the Episode received '
         '(known_record_refs), takes every tool observation of kind alignment or comparison on a target of '
         'the scope, finds the grading kept beside its source, routes it, joins each row to the target '
         "positions the observation declared, checks its residues against the target's own sequence, and "
         'compiles one sheet per target. Its profile is the algorithms whose rows reached the target '
         'together with those of the searches recorded for the target (the table SEARCHES, which the BLAST '
         "tools write when they run, with profile 'blast'): so a BLAST search that found nothing counts as a "
         "measured zero for BLAST, not as missing ('Included empty analyses remain in their algorithm "
         "profile'; the BLAST tool's comment: 'The profile records which analyses supply the calculation. It "
         'is not selected by maximizing the final score. A missing operand in an included channel cannot be '
         "removed as though the tool was never used.'); no HMMER tool writes that table. The value over "
         "targets is the mean of the targets' values weighed by the length of their regions, returned under "
         "the keys 'credit' and 'axis_components'. The profile scan's matches are stored as observations of "
         "kind profile_match, which this reading does not take, so a profile scan's families reach the "
         'candidate measurements and not this index. Because the mean over tools counts each tool over every '
         'residue it did not pair, a second tool can lower the index even when it agrees, so in the example '
         "Episode this value is not the credit, and each target's finding reports its per-algorithm "
         'components, not the value (the lesson this one leads to first). Use it to tell a parent or a '
         'decision how each target is covered and by which kind of search: the per-algorithm components stay '
         'apart in the sheet. The class defines no as_record, which read_details writes into the sheet as '
         'its policy: a subclass supplies it, as A101SequenceCredit does. details_limit and details_offset '
         'page the scored rows; they change what is listed, never the value. With an assignment or evidence '
         'regions it reads more narrowly, for one proposed annotation (the contribution lesson).\n'
         '\n'
         'Refused, never a zero. Every check of scoring.py, and every check read_details makes of the '
         'evidence, raises A101ScoringUnavailable(code, **detail), a ValueError whose message is its code '
         "and which keeps error.code and error.detail (read_details' checks of its own arguments, the page "
         'and the received references, raise a plain ValueError or TypeError).The design document of this '
         "index: 'Unsupported profiles, missing retained graders, missing bits and missing exact maps raise "
         'explicit scoring-unavailable errors; they do not fall back to the finding counter or become '
         "invented zero grades.' A result that cannot be read is not scored as if a zero had been measured: "
         'code is explicitly purposed, and a case nothing was planned for fails. read_details refuses an '
         'alignment whose source has no grading kept beside it or whose grading failed, a target that is not '
         'a protein or positions not in amino acids, an observation that declares no query positions, an '
         "observation that cannot be joined to exactly one graded row (for phmmer the row's positions must "
         'equal the declared ones, for BLAST lie inside them, and of several inside, the one whose span is '
         'exactly the declared span is taken: a rule of joining inside scoring code), residues that differ '
         "from the target's sequence, received alignments whose sheets are all of an unsupported kind, and "
         'an empty scope. It passes over, as it is: records that are not tool observations, observations of '
         'other kinds or on no target of the scope, a failed grading of a comparison that carries no '
         "native_blast, gradings of other schemas (an alignment's are listed under 'unsupported_profiles' "
         'and scored nowhere), and a target whose regions are empty. Where a tool reads the grading through '
         'this scale before it stores anything, it turns the error into the failed outcome of that unit, '
         'nothing is stored and the go adds nothing: the HMMER profile scan reads hmmer_comparisons first '
         "(category 'grading', with the code); the BLAST database search tool, ordering its hits by its "
         'default order (ordered_hits), reads the comparisons of every hit first and catches the error as a '
         "ValueError (failure code 'grading_refused', the code kept as the reason). The pairwise BLAST "
         'comparison and the other BLAST run store their gradings first; these are read later, by the '
         'candidate measurements and by read_details, where the error rises.\n'
         '\n'
         'Fixed numbers: the scales 0.025 and 0.020 and the identity mixture 0.5 + 0.5 x identity are '
         'weights inside scoring code; they set how fast a score saturates and how much identity counts, and '
         "no decision of an Episode turns on them. The design document calls them 'a declared numerical "
         "convention, not calibrated probabilities': such a value need only be directionally right, so the "
         "work that best tells candidate answers apart earns the most. Feature calling's claim value "
         "(grading/blast_claims.py) uses SCALES['blast'] alone to put a hit's bit score on the same 0 to 1 "
         'scale.',
 'seen_in': (('grading/scoring.py',
              'the whole scale: route_native_grading picks the reader; blast_comparisons and '
              'hmmer_comparisons are one reader adjusted per tool (one-based starts, identity and the hit as '
              "reference for BLAST; the join by record key, the end-coordinate check and phmmer's "
              'orientation for HMMER); comparison_weight values a row; intervals counts positions once; '
              'compile_native_sheet compiles; A101ScoringUnavailable refuses'),
             ('grading/native_correspondence.py',
              'read_details: the index of each target over every tool received, its profile widened by the '
              'recorded searches (SEARCHES), the join of rows to declared positions, the check against the '
              "target's sequence, the length-weighted mean over targets, and every refusal; an observation "
              'carrying native_blast is read only from the grading it names and only the row of its own hit '
              'and HSP; _regions joins touching scope segments'),
             ('grading/contribution.py',
              'where the narrow reading for one proposed annotation becomes a contribution record (the '
              'contribution lesson)'),
             ('grading/candidate_measurements.py',
              "the value of one reference in one test: search_hits and kept_search_hits group a search's "
              'rows by hit, _profile_scan by family, _pairwise takes the comparison whole; each valued with '
              "compile_native_sheet over the scope's regions"),
             ('tools/bvbrc_blast_search.py',
              "ordered_hits orders a search's hits by the same value over the whole query, before anything "
              'is stored, so fetch_and_grade_search turns a grading the scale cannot read into its failed '
              "outcome 'grading_refused'; it writes a SEARCHES row with profile 'blast' when it stores the "
              'graded search'),
             ('tools/pairwise_blast_comparison.py',
              "writes a SEARCHES row with profile 'blast', so an empty comparison stays in the target's "
              'profile'),
             ('tools/sequence_homology_evidence_tools.py',
              'the other BLAST run that writes a SEARCHES row for its subject'),
             ('tools/bvbrc_msa_alignment.py',
              'search_rows values the hits an alignment plan draws from with the same subscore'),
             ('tools/hmmer_profile_scan.py',
              "reads hmmer_comparisons before storing, turns A101ScoringUnavailable into the unit's failed "
              "outcome, and shows comparison_weight per domain as 'match_strength'; its matches are "
              'profile_match observations, which read_details does not take'),
             ('grading/blast_claims.py',
              "uses SCALES['blast'] alone to put a hit's bit score on the same saturating scale"),
             ('grading/blast_all_vs_all_graph.py',
              "counts the positions a pair's alignments cover through intervals: the union, never a sum"),
             ('grading/axis_features.py',
              "reads read_details' per-target sheet (with every row) into the controlled features of a "
              'finding'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'A101SequenceCredit subclasses NativeCorrespondenceScoring and supplies as_record; the credit '
              'itself is the differential credit over candidate measurements made from the one-reference '
              'values'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              'calls read_details over every held record with every row (axis_features.ALL) and reports each '
              "target's per-algorithm components of the index, not the index itself, as a finding")),
 'shows': 'import math\n'
          'from function_library.grading.scoring import (A101ScoringUnavailable, comparison_weight, '
          'compile_native_sheet,\n'
          '                                              hmmer_comparisons, route_native_grading)\n'
          "strong = {'algorithm': 'blast', 'bits': 100.0, 'reference_paired_count': 80, 'reference_length': "
          '100,\n'
          "          'alignment_identity': 0.6, 'target_intervals': [[0, 50]]}\n"
          'weak = dict(strong, bits=40.0, reference_paired_count=50, alignment_identity=0.3, '
          'target_intervals=[[25, 75]])\n'
          "w1, w2 = comparison_weight(strong)['weight'], comparison_weight(weak)['weight']\n"
          'assert math.isclose(w1, (1 - math.exp(-0.025 * 100)) * 0.8 * 0.8)\n'
          "alone = compile_native_sheet([strong], supplied_length=100)['value']\n"
          "assert math.isclose(compile_native_sheet([strong, weak], supplied_length=100)['value'], (50 * w1 "
          '+ 25 * w2) / 100)\n'
          "assert compile_native_sheet([strong, dict(strong, bits=90.0)], supplied_length=100)['value'] == "
          'alone  # no second vote\n'
          "domain = {'algorithm': 'hmmer', 'bits': 50.0, 'reference_paired_count': 30, 'reference_length': "
          '30,\n'
          "          'target_intervals': [[0, 30]]}\n"
          'both = compile_native_sheet([strong, domain], supplied_length=100)\n'
          "assert both['profile'] == ['blast', 'hmmer'] and both['value'] < alone  # the mean over tools can "
          'fall\n'
          "assert compile_native_sheet([strong], supplied_length=100, profile={'blast', 'hmmer'})['value'] "
          '== alone / 2\n'
          "assert compile_native_sheet([strong], supplied_length=100, regions=[[0, 50], [50, 100]])['value'] "
          '== 0.0\n'
          'grading = {\n'
          "    'sheet': {'schema': 'hmmer_search_sheet', 'operation': {'program': 'phmmer'},\n"
          "              'domains': [{'record_key': 'd1', 'target_name': 'ref1',\n"
          "                           'alignment': {'model': 'mkv.la', 'aseq': 'MKVQLS'}}]},\n"
          "    'scores': {'schema': 'hmmer_search_scores',\n"
          "               'domains': [{'record_key': 'd1', 'intervals': {'model': [0, 5], 'sequence': [10, "
          '16]},\n'
          "                            'paired_positions': 5, 'sequence_length': 40, 'model_length': 30,\n"
          "                            'native_domain_score_bits': 25.0, 'native_independent_evalue': "
          '1e-4}]}}\n'
          '(row,) = route_native_grading(grading)\n'
          "assert row['target_intervals'][0] == [0, 1] and row['reference_length'] == 40  # phmmer: the "
          'query is the model side\n'
          "grading['sheet']['operation']['program'] = 'hmmscan'\n"
          '(row,) = hmmer_comparisons(grading)\n'
          "assert row['target_intervals'][0] == [10, 11] and row['reference_length'] == 30  # hmmscan: the "
          'profile is the reference\n'
          'try:\n'
          "    route_native_grading({'sheet': {'schema': 'cluster_sheet'}})\n"
          "    raise AssertionError('an unsupported sheet was scored')\n"
          'except A101ScoringUnavailable as error:\n'
          "    assert error.code == 'a101_unsupported_score_profile' and isinstance(error, ValueError)\n",
 'runs': 'python',
 'leads_to': (('grading/lessons/native_correspondence/NativeCorrespondenceScoring/a_measure_that_can_fall_is_reported_not_credited.py',
               'Why the index of a target over every tool, which a second kind of search can lower, is '
               "reported through its per-algorithm components and is not the Episode's credit, and what the "
               'credit counts instead.'),
              ('grading/lessons/contribution/correspondence_scalar/what_correspondence_contributes_to_one_proposed_annotation.py',
               'The narrow reading of the same sheet for one proposed annotation, kept as a record that '
               'holds not measured, measured zero and evidence not shown to apply apart.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               'The whole path this scale is the middle of: graders fill one sheet per run, the value of one '
               'reference in one test enters a subscoring sheet per kind of test, and a weighted scoring '
               "sheet sums the kinds into each candidate's score."),
              ('grading/lessons/blast_database_features/grading_features/a_finding_read_by_code_from_a_kept_grading_and_checked_by_the_table_its_form_is_built_from.py',
               "How one target's sheet is read by code into the finding a parent receives, one component per "
               'algorithm, so a search that found nothing shows as its own zero and not as a drop in one '
               'mixed number.'))}
