LESSON = {'topic': 'Reading an all-against-all BLAST search as the graph a clustering reads: one edge per ordered '
          'pair, complete only when every sequence found itself, weighted by the score ratio so that length '
          'is not similarity',
 'use_when': 'grouping a set of protein sequences by how alike BLAST finds them; searching a set against '
             'itself and turning the hits into a similarity graph or matrix; one score per pair when BLAST '
             'reports several alignments for it; choosing the score of a pair for a clustering (bit score, '
             'E-value, raw score or a ratio) when the sequences differ in length; telling a sequence that '
             'was not searched from one with no relatives; joining the results of a search split into '
             'several jobs',
 'files': ('task.py',),
 'with': ('parse_report', 'completeness', 'merge_chunks'),
 'says': 'An all-against-all search becomes a graph a clustering can read in three steps, and each step '
         "refuses rather than guesses. First, one edge per ordered pair from the pair's best alignment, "
         'never a sum of its alignments. Second, the search counts only when every sequence of the set found '
         'itself: a sequence with no hit against itself was not searched (or was masked away entirely), and '
         "a run missing one is a failure, never a matrix read as 'no relatives'. Third, the weight of a pair "
         "is the BLAST score ratio, the pair's bit score over the best score the shorter of the two could "
         'reach (its score against itself), so a long sequence does not look close to everything.\n'
         '\n'
         "The report. parse_report reads BLAST's tabular report into typed rows; REPORT_FIELDS is the field "
         "list the search must be asked for (the library's all-vs-all tool runs blastp with '-outfmt', '6 ' "
         "and the fields joined by spaces). Blank lines and lines starting with '#' are passed over, so an "
         'empty report gives no rows; a row of the wrong width, a number that does not read, a count, '
         'position or length that is negative, or a length below 1 raises ValueError naming the line, so a '
         'malformed report is refused and never read as fewer hits. The tool searches with E-value 10, '
         "BLAST's default, so weak relatives are kept, and with max_target_seqs set to the size of the set, "
         'so no pair is cut off.\n'
         '\n'
         'The edges. build_edges gives one edge per ordered pair (query, subject), sorted by the pair. Its '
         "identity (identical positions over the alignment length) and bit score are those of the pair's "
         'best alignment (highest bit score; ties by lower E-value, then earlier query start, then earlier '
         "subject start); its E-value is the lowest of the pair's; the coverage of each of the two sequences "
         "is the union of the pair's alignment intervals on it over its length (scoring.intervals), so "
         'overlapping alignments count once; hsp_count says how many there were. This is the rule of the '
         "library's pairwise BLAST graders: alternative alignments of a pair are never summed. A sequence is "
         'its identifier only; nothing is read from its name and no cluster, function or credit is given '
         "here. Each sequence's hit against itself is kept with self True: it is the evidence that the "
         "sequence was searched, and its bit score is what the score ratio divides by; the graph's readers "
         'skip it as an edge. Rows of one pair that disagree on the two lengths, or an alignment outside a '
         'sequence, raise ValueError.\n'
         '\n'
         "Completeness. completeness(edges, expected_queries) reads the self edges: the status is 'complete' "
         'only when every expected query has its self hit, no searched query lies outside the expected set '
         "and no chunk is missing; otherwise 'incomplete', naming the missing and unexpected queries and the "
         'missing chunks. The all-vs-all tool reads the status and, when it is incomplete, fails the run '
         'with a_sequence_did_not_find_itself and the count of the missing queries, and keeps no matrix. A '
         'search run as several jobs, each over part of the queries, is joined first by merge_chunks, which '
         'refuses chunks that disagree on their count, repeat an index, share a query, repeat a pair or hold '
         'an edge from a query that no chunk lists (an edge from a query of another chunk is not caught '
         'unless it repeats a pair); a chunk that never came back is not an error there, its queries are '
         "simply absent, so completeness is then asked against the WHOLE set's identifiers with "
         'chunks_expected and chunks_present from the merge, and it names the missing chunk and its queries. '
         "The library's tool searches the whole set in one job and does not call merge_chunks.\n"
         '\n'
         'What is kept and what the clustering reads. The tool keeps as the matrix product only the query, '
         'the subject and the bit score of each edge, self rows included; the identity and coverage '
         'build_edges computes are not carried on. Every later reader (the check of a clustering choice, the '
         'facts of the matrix, each clustering try) reads the matrix back (all_vs_all_run.matrix_edges) and '
         'builds from it the score-ratio graph (cluster_sheet.score_ratio_graph): one undirected edge (a, b, '
         'weight) for each pair of distinct sequences that aligned in either direction, a before b in the '
         "set's order; a pair that aligned in neither direction has no edge. Why the bit score and then the "
         'ratio: a bit score does not depend on the size of the set searched, as an E-value does, nor on a '
         'choice of scoring system, as a raw score does, but it still grows with length, so it is divided by '
         "the smaller of the two self scores. Of the pair's two directions the larger bit score is taken, "
         "because they differ only by BLAST's heuristics. A sequence with no self row has nothing to divide "
         'by and raises KeyError, which is why completeness is checked before the graph is built; a row '
         "naming a sequence outside the set's ids raises KeyError too.\n"
         '\n'
         'Fixed numbers, none of which takes a decision from an Episode: identity and coverage are rounded '
         'to 6 places; completeness also lists as partial_self_hits the queries whose self hit has identity '
         'or coverage below 0.99, reported for whoever reads it and never changing the status (the tool does '
         'not read it); the ratio is capped at 1, which keeps every weight inside the 0 to 1 it is defined '
         'on.',
 'shows': 'from function_library.grading.blast_all_vs_all_graph import build_edges, completeness, '
          'parse_report\n'
          'from function_library.grading.cluster_sheet import score_ratio_graph\n'
          '\n'
          'def line(q, s, nident, length, qs, qe, ss, se, qlen, slen, evalue, bits):\n'
          "    return '\\t'.join(map(str, [q, s, 100.0 * nident / length, nident, length, 0, 0, qs, qe, ss, "
          'se, qlen, slen,\n'
          '                                evalue, bits]))\n'
          '\n'
          "report = '\\n'.join([\n"
          "    line('a', 'a', 100, 100, 1, 100, 1, 100, 100, 100, 1e-50, 200.0),\n"
          "    line('b', 'b', 120, 120, 1, 120, 1, 120, 120, 120, 1e-60, 240.0),\n"
          "    line('a', 'b', 30, 60, 1, 60, 11, 70, 100, 120, 1e-10, 60.0),   # two alignments of one "
          'pair,\n'
          "    line('a', 'b', 16, 40, 50, 89, 80, 119, 100, 120, 1e-3, 30.0),  # overlapping on a at 50 to "
          '60\n'
          '])\n'
          'edges = build_edges(parse_report(report))\n'
          "pair = next(edge for edge in edges if not edge['self'])\n"
          "assert pair['hsp_count'] == 2 and pair['bitscore'] == 60.0   # the best alignment's score, not a "
          'sum\n'
          "assert pair['identity'] == 0.5 and pair['query_coverage'] == 0.89   # 1 to 89 once, not 60 + 40\n"
          "assert completeness(edges, ['a', 'b'])['status'] == 'complete'\n"
          "missing = completeness(edges, ['a', 'b', 'c'])        # 'c' never found itself: not searched\n"
          "assert missing['status'] == 'incomplete' and missing['missing_queries'] == ['c']\n"
          "assert score_ratio_graph(edges, ['a', 'b']) == [('a', 'b', 60.0 / 200.0)]   # over the smaller "
          'self score\n',
 'runs': 'python',
 'seen_in': (('grading/blast_all_vs_all_graph.py',
              'the report read into typed rows (parse_report, REPORT_FIELDS), one edge per ordered pair from '
              'its best alignment with the union of its alignments as coverage (build_edges), whether every '
              'query found itself (completeness) and the joining of a split search (merge_chunks)'),
             ('grading/cluster_sheet.py',
              'score_ratio_graph: the undirected graph a clustering reads, weighted by the larger '
              "direction's bit score over the smaller self score, capped at 1; the module docstring says why "
              'the bit score and why the ratio'),
             ('grading/scoring.py',
              'intervals: the union of positions counted once, which build_edges uses for coverage'),
             ('tools/all_vs_all_run.py',
              "all_vs_all_blast asks blastp for REPORT_FIELDS at E-value 10 with max_target_seqs the set's "
              "size, fails the run when completeness is not 'complete', and keeps only query, subject and "
              'bit score as the matrix; matrix_edges reads that matrix back in the shape score_ratio_graph '
              'takes')),
 'leads_to': (('grading/lessons/cluster_sheet/contrast_graph/the_contrast_and_inflation_are_the_models_tuning_on_facts_of_the_set.py',
               'what is done with the score-ratio graph next: MCL on it, with a contrast and an inflation '
               "the Episode's model chooses for each set from facts of the set"),
              ('grading/lessons/evolutionary_history_evidence_blast_pairwise_grader/project_blast_union/several_alignments_of_one_pair_measured_alone_and_joined_by_position.py',
               'the rule of the pairwise graders that build_edges follows, set out whole: each alignment of '
               'a pair measured alone, their positions united once, their scores never summed'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/a_failure_is_never_read_as_an_empty_result.py',
               'the Episode in which a search where a sequence did not find itself fails with a code and '
               'keeps nothing, and how that failure reaches its model and its parent'),
              ('forms/lessons/blast_all_vs_all_job/validate_job/a_set_searched_against_itself_in_chunks_of_queries.py',
               'how a search too large for one job is split: slices of the queries against the whole set as '
               "subject, each job declaring its slice, so the chunks' reports merge into one graph measured "
               'against one search space'))}
