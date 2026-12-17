LESSON = {'topic': 'Grading one search against a sequence database into a sheet: every hit kept with what is known of '
          'its reference, each reference sequence counted once, what the hit list cannot show said beside '
          'it, nothing judged; and the inputs only the caller can know',
 'use_when': 'turning the ranked hit list of one similarity search against a reference database into '
             'measurements (per hit, per distinct sequence, per candidate function, per taxon, per source) '
             'that later scoring reads, graded by code as soon as the result arrives, where many hits may be '
             'one sequence, some references may be undescribed, the list may be cut off by a limit, and '
             "facts about the database and the query's organism come from records the caller holds",
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'build_database_sheet(result, reference_metadata=..., target_context=..., database_profile=..., '
         "calculation_context=...) takes one parsed database search (schema 'blast_normalized_result', mode "
         "'database', as parse_blast_json or parse_blast_tabular of grading/blast_grading_inputs.py make it) "
         "and returns its grading sheet (schema 'blast_database_sheet'). The sheet keeps every hit with what "
         'is known of its reference, counts each reference sequence once however many hits and aliases name '
         'it, says what the hit list cannot show, and chooses no answer. What only the caller can know '
         '(which database and release was searched, how the result was reported, how often each function '
         "occurs in that database, the query's own taxon) comes in through the shapes built by "
         'grading/blast_database_grading_inputs.py, and metadata_accounting of that file says how much of '
         'the hit list the fetched metadata covers.\n'
         '\n'
         'What the sheet holds. The parsed result and every input, as supplied; hits, one per native hit, '
         'each with its associations (each description of the hit joined to the metadata row for it: '
         'accession, taxid, lineage, functions with their source and evidence, origin, assembly and its '
         'quality measurements, study groups), its HSP components and its measurements (largest bit score, '
         'smallest E-value, HSP count, whether the traceback is complete, paired positions and paired '
         'coverage of query and reference, distinct and identical residue pairs, counted by the common '
         "correspondence calculator of tools/alignment_correspondence.py through the copy's alignment "
         'grader); sequence_groups; functions, one row per function some metadata row names, with its group '
         'and hit counts, summaries of their bit scores and coverages, and the taxonomy and source quality '
         'of those hits alone; taxonomy and source_quality for the whole search (assembly measurements as '
         'reported, summarised separately for each measuring method); dependence; database_representation; '
         'coverage; search_limits; issues.\n'
         '\n'
         "It measures and does not judge. Its module performs 'no searches, metadata requests, episode "
         "decisions or annotation-credit updates', and 'Reported functions are supplied by source readers, "
         "never inferred from hit titles.' A grading sheet is the first of three steps (grading sheet, "
         'subscoring sheet, scoring sheet): the grader takes out what the search measured, and a threshold, '
         'cut or weighting belongs to the step that scores. Grading is code run on every result in the go '
         'that fetched it, never a choice of the model: the BV-BRC BLAST Episodes of sequence homology '
         'evidence and of feature calling fetch each finished search through '
         'tools/bvbrc_blast_search.fetch_and_grade_search, which grades it at once through '
         'grading/blast_graders.grade_blast_result, with one metadata row per hit accession from '
         'tools/bvbrc_hit_metadata.py. Facts beyond what these readers take are kept, so that a later model '
         'can use them without searching or grading again. Three readers take what each needs from the one '
         'sheet: grading/candidate_measurements.search_hits (the hit rows the sequence homology Episode '
         "values as a ranked-list claim), grading/blast_claims.py (feature calling's claims) and "
         'grading/blast_database_features.py (the finding the BV-BRC BLAST Episode returns to its parent).\n'
         '\n'
         'Two ways to join what is known of each reference to the hits, chosen by whether the two binding '
         "lists are given; one list without the other raises 'blast_explicit_binding_pair_required'. Without "
         "them, a metadata row joins each hit description whose accession (else its id) equals the row's, "
         "unless the row's taxid is malformed ('metadata_taxid_invalid') or differs from the description's "
         "own ('metadata_taxon_conflicts_with_native'); such a row is not joined and is listed among the "
         "unmatched rows. This is the way for metadata that comes keyed by the hit's own accession from the "
         "searched database's records, where nothing finer is known, and the way the BV-BRC route grades. "
         'With description_bindings and sequence_identity_bindings (either may be empty), no accession is '
         'matched: the parsed result, each hit and each description must carry a source_locator, and each '
         'description binding names the report, hit, description and metadata row by their original '
         "ordinals, repeats the description's id, accession, title and taxid, names the row's identifier and "
         'where the row and the link were read; it is used only when every part agrees with what it names, '
         'else it is set aside with an issue naming the part (for example '
         "'blast_description_binding_native_identity_mismatch'), and its hit stays, unlinked. The bindings, "
         'the way used (association_mode) and every refused binding stay in the sheet. The grader checks '
         "only that the links agree with each other and with the result: 'The caller authenticates the "
         "supplied bytes and relationships.' This is the way for records captured apart from the search, "
         'where the link from each record to each description must be shown and kept; the calculations of '
         'each kind of evidence (calculations/*_evidence_blast_sequence_database.py) build their sheets this '
         "way, through the private _build_database_sheet, with the copy's calculation context and a "
         "qualification per hit (the selected query interval, and whether the hit's native rows are "
         'complete). A record_locator in any row or binding selects the record-locator sheet '
         "('blast_database_sheet_record_locator', and needs the bindings); a database_population_context, "
         'which needs the bindings and a calculation_context, selects the population sheet '
         "('blast_database_sheet_population') and 'neither changes native identities nor supplies absent "
         "population measurements.'\n"
         '\n'
         'Each reference sequence counted once. Every count past the raw hits is a count of sequence groups '
         "(each function's, each taxon's and each source's group count, the database representation, the "
         "dependence block), and a group's bit score is the largest of its hits, used once; the docstring: "
         "'aliases and overlapping HSPs are never independent replicates.' Only an identity shown in what "
         'was supplied joins hits, never a likeness of alignments. Without bindings, hits with the same '
         'accession or the same sequence_group named by their metadata are one group, unless the join would '
         'put two taxa on one accession or two named groups together: then it is refused with '
         "'sequence_identity_conflict' (a hit whose own metadata names two groups gets "
         "'conflicting_sequence_group_metadata'). With bindings, only a supplied full-sequence sha256 digest "
         'with its molecule and length joins hits; a metadata group label is kept as reported_sequence_group '
         'and joins nothing; a digest given with two molecules or lengths joins nothing '
         "('blast_sequence_identity_operand_conflict'); a hit with no usable digest is a group of its own, "
         "which 'is not evidence of a different full sequence or an independent experiment'. So the sheet "
         'claims no more independence than it shows: dependence gives duplicate_native_hit_count, the groups '
         'of each shared study and unknown_cross_hit_sequence_identity, true when there are two or more '
         'groups and some group has no sequence group among its identity basis (a label named by the '
         'metadata without bindings, a digest with them; a group known only by its accession counts as '
         'unknown). On the BV-BRC route the metadata names no group, so with two or more groups it is always '
         'true there; it goes up as sequence_identity_unresolved, and duplicate_native_hit_count as '
         'duplicate_hit_count, in the finding. Two close variants of one protein from two genomes are two '
         'groups here: that many hits of one search are often one claim is settled by the valuation of the '
         "ranked list (grading/hit_list_claim.claim_value), not by this grouping. Inside each function's row "
         'a hit keeps only the associations that carry that function, or that describe the same description '
         "with a compatible taxon (the assembly record of the same reference), so 'Another alias's different "
         "function/taxon is not silently transferred to this row merely because it shares a native hit.'\n"
         '\n'
         'What the hit list cannot show is said beside it, never filled in. search_limits holds the '
         "requested hit limit (the request's hitlist_size, else max_target_seqs, or calculation_context's "
         'requested_hit_limit when a context is given), the reported hit count, limit_reached (reported '
         'count at or above the limit; null when either is unknown) and whole_database_result_complete, '
         "always null: 'hitting a limit can censor evidence, fewer hits do not establish database "
         "completeness'. coverage counts the hits and groups, the groups with and without an explicit "
         'function, and the metadata rows matched and unmatched; a hit with no metadata keeps an empty '
         'association and is counted among the groups without an explicit function, so a reference nobody '
         'described is not a reference with no function. metadata_accounting(normalized, rows) gives the '
         'same coverage from the side of the hit accessions: how many are covered, which are missing, which '
         'rows match no hit (a possible wrong join), and complete only when a hit list is present, holds at '
         'least one accession and every one is covered (a result that did not report its hit array is not a '
         'result of zero hits). The BV-BRC route computes it after grading and puts its counts in the '
         "search's outcome; the BV-BRC BLAST Episodes show them in their summary from go to go and return "
         'metadata_hit_count and metadata_covered_count in their report. database_representation sets a '
         'database_profile (a census of the searched database) against the search, and is '
         'available_for_adjustment only when the census names the searched database, the same release when '
         'either names one, and the searched scope, counts unique_sequences or sequence_groups, names its '
         'source, has a positive whole total, and gives every function a whole count within the total and '
         'not below the groups seen with it; each failure is a reason code (also an issue), and with no '
         "census the reason is 'database_profile_not_supplied'. A count of a function in the database is "
         'never taken from the returned hits.\n'
         '\n'
         'The inputs only the caller can know (grading/blast_database_grading_inputs.py) read no file, '
         'record or network: the caller reads its records and hands the values in, and the grader checks '
         "each shape again. database_identity gives the database's name as the service spells it, its "
         'release and scope, and where that was read (a record reference and an RFC 6901 pointer); a None '
         "release or scope leaves the adjustment unavailable ('database_context_release_unavailable', "
         "'database_context_scope_unavailable'). calculation_context(normalized, identity, "
         'requested_hit_limit=...) carries the reporting facts: whether the hit array was present and the '
         'hit count, read from the parsed result, and the limits, return code and whether the producer '
         'completed, from the caller; a limit it does not know is None and the sheet then cannot say whether '
         "it was reached, and 'A producer that is not known to have completed is None, never True.' With a "
         "context, search_limits and the database's name, release and scope come from it and not from the "
         'request, and a disagreement between them is a reason. database_profile(identity, ...) carries the '
         "identity's name, release and scope, so it fits only that database and release: give it together "
         'with a calculation_context built on the same identity, for without one the census is compared with '
         "the request's database_release and database_scope ('searched_database' when the request says "
         'nothing) and is refused unless the request states the same release and scope. '
         'grading/blast_graders.grade_blast_result takes no calculation_context: a caller that holds one '
         'calls build_database_sheet itself. target_context(taxid=, lineage=, source=, '
         "independent_of_search=) gives the query's own taxon, and says whether it was established without "
         "this search (False for a taxon read from the search's own best hit); the sheet carries the flag as "
         'target_independent_of_search and discounts nothing for it. Agreement with the target is counted '
         'per rank from the lineages of the metadata rows: a row with a taxid alone leaves its group unknown '
         'at every rank, so target agreement needs lineages in the metadata. A target whose taxon is unknown '
         'is given no context.\n'
         '\n'
         'On the BV-BRC route the grading is given the metadata alone (taxid, functions, origin; no '
         'lineage), no target, no census, no context and a request that names no hit limit: there '
         'limit_reached is null and the finding leaves search_limit_reached out, the ranks are empty, and '
         'the adjusted weights are null. A designer who wants these facts passes what the inputs build.\n'
         '\n'
         'Three copies hold this code, one per kind of evidence: '
         "grading/sequence_homology_evidence_blast_database_grader.py (the copy the library's Episodes run), "
         'grading/evolutionary_history_evidence_blast_database_grader.py and '
         "grading/gene_context_evidence_blast_database_grader.py (each reached through its own kind's "
         'calculations file). They differ only in the alignment grader and the record-identity module they '
         'import, which in turn differ only in their own imports (the shared similarity-search grader writes '
         'the program table into itself), and in the code of one error (a result not in database mode raises '
         "'blast_database_mode_required' in the sequence homology copy and 'database_blast_mode_required' in "
         'the other two). Nothing that is graded differs: a copy for another kind of evidence changes its '
         'import lines (and, here, the code of that one error) and nothing else.\n'
         '\n'
         'What is wrong in one row becomes an issue and that row is left out or its value nulled while the '
         'rest of the sheet stands (a completeness of 98.0 where a fraction is meant: the measurement is '
         'null, the row stays as supplied in reference_metadata; a lineage node with no rank is dropped; an '
         'HSP whose alignment cannot be read keeps its native scores with '
         "'alignment_components_unavailable'). It raises ValueError when the input as a whole cannot be "
         'graded: not a parsed result, not a database search, a hit with no integer hit_index or a repeated '
         'one, metadata that is not a list or a target that is not a dict, one binding list alone, a '
         "geometry_program unknown or not the search's own, a calculation or population context of the wrong "
         'shape; a NaN or an infinity raises, and the whole sheet is checked to be strict JSON before it is '
         'returned, so it can be kept and read back. The private flag _retain_correspondence=True, which the '
         'BV-BRC route sets, adds the common correspondence sheet of each hit.\n'
         '\n'
         'Its fixed numbers define the form of what it reads, the counts it makes, or the size of what is '
         'kept, and no decision of an Episode turns on any of them: a completeness fraction lies between 0 '
         'and 1, the other assembly measurements and an E-value are not negative, a taxid is a positive '
         'whole number and a length at least 1; an alignment failure keeps the first 200 characters of its '
         'message; a digest is 64 hexadecimal letters, ordinals count from 0 and a pointer is in RFC 6901 '
         'form; association versions 1 and 2 are the two forms of metadata addressing; a geometry_program '
         'given for the iterative protein programs (psiblast, deltablast) must be blastp; a limit is reached '
         'when the reported hits are at least the limit; a taxon is counted for a group at a rank only when '
         "the group has exactly one taxid there, and the target's taxon at a rank is compared only when the "
         "target's lineage names exactly one taxid there (a rank naming more is listed under "
         "ambiguous_target_ranks); and inside a function's row an association with no taxid stays beside the "
         "function's association of the same description only when that description names at most one taxon.",
 'shows': 'import json\n'
          'from function_library.grading.blast_grading_inputs import parse_blast_json\n'
          'from function_library.grading.blast_database_grading_inputs import (\n'
          '    calculation_context, database_identity, database_profile, metadata_accounting, '
          'target_context)\n'
          'from function_library.grading.sequence_homology_evidence_blast_database_grader import '
          'build_database_sheet\n'
          '\n'
          'def hit(number, accession, bits):\n'
          "    return {'num': number, 'len': 10, 'description': [{'accession': accession, 'id': "
          'accession}],\n'
          "            'hsps': [{'num': 1, 'bit_score': bits, 'score': 2 * bits, 'evalue': 0.01, 'identity': "
          "10, 'gaps': 0,\n"
          "                      'align_len': 10, 'query_from': 1, 'query_to': 10, 'hit_from': 1, 'hit_to': "
          '10,\n'
          "                      'qseq': 'MACDEFGHIK', 'hseq': 'MACDEFGHIK'}]}\n"
          '\n'
          '# four hits: REF_A twice (one reference named by two hits), REF_B, and REF_C that nobody '
          'described\n'
          "report = {'BlastOutput2': [{'report': {'program': 'blastp', 'search_target': {'db': "
          "'made_up_db'}, 'results': {'search': {\n"
          "    'query_id': 'q', 'query_len': 10,\n"
          "    'hits': [hit(1, 'REF_A', 50), hit(2, 'REF_A', 48), hit(3, 'REF_B', 45), hit(4, 'REF_C', "
          '44)]}}}}]}\n'
          "normalized = parse_blast_json(json.dumps(report).encode(), mode='database', resource='api')\n"
          "bacteria, coli = {'taxid': 2, 'rank': 'superkingdom'}, {'taxid': 562, 'rank': 'species'}\n"
          "metadata = [{'accession': 'REF_A', 'taxid': 562, 'lineage': [bacteria, coli], 'functions': "
          "[{'function': 'kinase'}]},\n"
          "            {'accession': 'REF_B', 'taxid': 562, 'functions': [{'function': 'kinase'}]}]\n"
          '\n'
          '# what the caller holds, built into the shapes the grader takes\n'
          "identity = database_identity(namespace='made_up', value='made_up_db', version=None, "
          "release='r1',\n"
          "                             scope='all_sequences', source_ref='database_record', pointer='')\n"
          "profile = database_profile(identity, count_unit='unique_sequences', total_count=1000,\n"
          "                           function_counts={'kinase': 40}, source='census_record')\n"
          "target = target_context(taxid=562, lineage=[bacteria, coli], source='assembly_record', "
          'independent_of_search=True)\n'
          'context = calculation_context(normalized, identity, requested_hit_limit=4)\n'
          'sheet = build_database_sheet(normalized, reference_metadata=metadata, target_context=target,\n'
          '                             database_profile=profile, calculation_context=context)\n'
          '\n'
          '# each reference sequence counted once, and no more independence claimed than shown\n'
          "assert [group['hit_indices'] for group in sheet['sequence_groups']] == [[0, 1], [2], [3]]\n"
          "assert sheet['dependence']['duplicate_native_hit_count'] == 1\n"
          "assert sheet['dependence']['unknown_cross_hit_sequence_identity'] is True\n"
          "assert (sheet['functions'][0]['sequence_group_count'], sheet['functions'][0]['native_hit_count']) "
          '== (2, 3)\n'
          '# what the hit list cannot show: the limit was reached, and one reference was never described\n'
          "assert sheet['search_limits']['limit_reached'] is True\n"
          "assert sheet['search_limits']['whole_database_result_complete'] is None\n"
          "assert sheet['coverage']['groups_without_explicit_function'] == 1\n"
          'accounting = metadata_accounting(normalized, metadata)\n'
          "assert accounting['missing_accessions'] == ['REF_C'] and accounting['complete'] is False\n"
          '# the census is used because it names the database, release and scope the context names\n'
          "assert sheet['database_representation']['available_for_adjustment'] is True\n"
          '# the same census without the context is compared with the request, which states neither release '
          'nor scope\n'
          'alone = build_database_sheet(normalized, reference_metadata=metadata, database_profile=profile)\n'
          "assert alone['database_representation']['reasons'] == ['database_profile_release_unmatched', "
          "'database_profile_scope_mismatch']\n"
          '# agreement with the target is counted only from lineages: REF_B, with a taxid alone, is unknown '
          'at each rank\n'
          "species = [rank for rank in sheet['taxonomy']['ranks'] if rank['rank'] == 'species'][0]\n"
          "assert (species['target_matching_groups'], species['unknown_group_count']) == (1, 2)",
 'runs': 'python',
 'seen_in': (('grading/sequence_homology_evidence_blast_database_grader.py',
              "the copy the library's Episodes run, through grading/blast_graders.grade_blast_result on the "
              'go that fetched the search; _build_database_sheet makes the sheet, _sequence_groups and '
              '_explicit_sequence_groups count each sequence once, _database_profile sets the census against '
              "the search; its mode error is 'blast_database_mode_required'"),
             ('grading/evolutionary_history_evidence_blast_database_grader.py',
              'the same code; it imports grading/evolutionary_history_evidence_blast_pairwise_grader.py and '
              "its own kind's record-identity module; reached through "
              'calculations/evolutionary_history_evidence_blast_sequence_database.py; its mode error is '
              "'database_blast_mode_required'"),
             ('grading/gene_context_evidence_blast_database_grader.py',
              'the same code; it imports the shared grading/similarity_search_blast_pairwise_grader.py '
              "(which writes the program table into itself instead of importing it) and its own kind's "
              'record-identity module; reached through '
              'calculations/gene_context_evidence_blast_sequence_database.py; its mode error is '
              "'database_blast_mode_required'"),
             ('grading/blast_database_grading_inputs.py',
              'the shapes the caller builds from records it holds (database_identity, calculation_context, '
              'database_profile, target_context) and metadata_accounting, the coverage of the hit accessions '
              'by the fetched rows'),
             ('tools/bvbrc_blast_search.py',
              'fetch_and_grade_search: the search graded in the go that fetched it, with metadata alone, and '
              "metadata_accounting put into the search's outcome"),
             ('tools/bvbrc_hit_metadata.py',
              'reference_metadata: one row per hit accession (taxid, functions, origin; no lineage), the '
              'accession way'),
             ('calculations/sequence_homology_evidence_blast_sequence_database.py',
              'calculate_blast_sequence_database_components: the explicit way, with a calculation context '
              "and a qualification per hit, through the private _build_database_sheet (the other two kinds' "
              'files are the same code)'),
             ('grading/blast_database_features.py',
              'grading_features: what of the sheet goes up in the finding (duplicate_hit_count, '
              'sequence_identity_unresolved, search_limit_reached when known)'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/messages/final_to_parent.py',
              'metadata_hit_count and metadata_covered_count go up: a hit without a description is missing, '
              'not a hit with no function')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/fetched_graded_and_kept_in_the_one_extract_go.py',
               'The go in which an Episode runs this grader: the finished search fetched, graded once to '
               'order the hits, its hits named, graded again with those names and kept, all by code with no '
               'model choosing.'),
              ('grading/lessons/blast_graders/grade_blast_result/one_entry_grades_every_report_of_a_tool.py',
               "The entry that calls this grader by the report's format and mode, passes no calculation "
               'context, and so matches a census against the report and its request.'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/calculate_database_probabilities/function_weights_summed_over_sequences_from_a_kept_sheet_not_the_value_of_a_claim.py',
               'The function weights worked out again from this kept sheet, what the census correction '
               'needs, and why the weights are a spread of the matches and not the value of a claim.'),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               'How the hits this sheet keeps in separate sequence groups are valued as one claim: the top '
               'hit, the run of agreeing hits below it, and whether their taxa sit together.'),
              ('grading/lessons/blast_database_features/context_features/the_context_of_a_hit_list_kept_as_counts_with_no_weight_or_verdict.py',
               "How this sheet's whole hit list is summed up as data: support counted in sequence groups "
               'with the repeats apart, the taxa, kinds of source and assembly measurements kept per '
               'measuring method, and no weight or verdict made of them.'))}
