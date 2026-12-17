LESSON = {'topic': 'What one test of a candidate table is: one graded sheet of one sequence, named sheet@source, read '
          'in the order the sources were received so that recomputing and resuming give the same credit, '
          'with one value per candidate, and paid only for candidates it can speak of',
 'use_when': 'turning the graded results an Episode holds into the tests a credit counts; deciding what is '
             'one test and what are replicates within it; keeping the results of different jobs from being '
             'pooled and the same result held twice from earning twice; a credit counted test by test whose '
             'value depends on the order the results arrived and must come out the same after a restart; '
             'paying a test only for telling apart candidates it could speak of; reading a ranked hit list '
             'into one value per candidate',
 'files': ('credit.py',),
 'says': 'A test is one graded source: one job or tool run, made under the same conditions for every '
         "candidate it measured, named '<sheet>@<source reference>'. The sheet (the part before '@', "
         'sheet_of) is the kind of test and carries what makes two tests different: the provider, program '
         'and database of a search, the genetic code and mode of a gene finding, the index of a classifier. '
         'So two jobs of one method on different inputs are two tests, never pooled as replicates, and in '
         "the name and taxa tables a later test never changes an earlier test's differentials (the feature "
         'table settles its slots again from everything held, so there it can). Replicates are the '
         'measurements of one candidate within one test.\n'
         '\n'
         'ORDER. held_sources(reader), the same two lines in all three modules, gives the references the '
         "reader lists that start with 'source_', in reader.refs() order: the receipt order of custody, the "
         "records the parent passed in, in the order given, then those the Episode's own units produced or "
         'its children returned, in the order of the units. It is the same on every recomputation and on '
         "resume, because the receipts are recorded once, in the journal's row order. The credit pays a test "
         "for separating candidates listed BEFORE it, so this order is what makes 'who found it first' mean "
         'arrival. Nothing else is filtered there: a source whose sheet has no reader is passed over by the '
         'reading that follows. A caller may pass its own list: the root of the gene annotation example '
         "gives taxon_table the organism Episode's sources followed by the claim sources of the Episodes "
         'that searched.\n'
         '\n'
         'READING. Each source is read by the schema of its kept sheet, not by who made it, and only when '
         "its first operand is a target of the scope (a pairwise comparison's compared record is its second "
         'operand: the order the source records its operands in, not a choice); anything else is passed '
         'over. Every test belongs to one target, and measurements of different targets are never compared. '
         'Nothing is graded again: only the held sources and the gradings kept beside them are read, through '
         'the reader. The three readings differ in what a repeat is:\n'
         "- Names of functions (candidate_measurements): a database search with names gives one 'product' "
         "candidate per function its hits name; a profile scan one 'profile_family' per matched family (its "
         "accession the identifier); a pairwise comparison the compared record as a 'reference_sequence'; "
         'alignments, clusterings and site reports are read as the lesson on re-analyses says. A candidate '
         'is its vocabulary and its identifier, or its name when it has none: nothing merges a family with a '
         "product or a sequence. The function a search's hit names is the one the sheet's reference metadata "
         'gives (for BV-BRC the product of the feature, never its annotation field), and a hit named by '
         "several functions measures each of them at the hit's one value. Every source is a new test, and a "
         'source that found nothing adds no measurement and so is no test at all here: the tests are taken '
         'from the measurements.\n'
         '- Taxa (taxon_tests): a classification is named sheet@SEQUENCE, so a second source of the same '
         'tool and database on the same sequence is the same test, held once; a claim test is named '
         'sheet@source, since each search makes its own claims. A test that found nothing has no row and is '
         'still a test.\n'
         '- Feature calls (feature_tests): named sheet@source, but the same sheet of the same sequence from '
         'a later source is left out as the same test made again, so a tool that gives the same result when '
         'run again has nothing to earn by running again; a gene finding under another genetic code, or a '
         'search of another database, is another sheet and so another test. A test that found nothing is '
         'still a test.\n'
         '\n'
         "ONE VALUE PER CANDIDATE PER TEST. For the names, test_value: where a candidate's rows are "
         'replicates with no order its value is the largest, never the mean or the sum. Where they are a '
         "ranked hit list (rows with 'rank' and 'taxon_id': a database search), the value is the claim the "
         "list makes for it: its top hit's value x run / (run + 1) x (0.5 + 0.5 x the share of the run's "
         "hits in the top hit's family), the run being its ranks from the top down to the first later hit "
         'that names another candidate. The order and agreement down the list carry evidence: ten hits in a '
         'row of one function, the first other function at rank 11, say more than another function at ranks '
         '1 and 2 with stronger bit scores. Hits that name no candidate are not among the measurements, so '
         "they neither end a run nor count in it; the constants are settings of hit_list_claim. Each hit's "
         "value is made by search_hits (the subscore of its alignments over the scope's regions of the "
         'target), the same value the search tool orders hits by for naming and the alignment planner '
         'chooses sequences by, so tools and credit read one value; kept_search_hits keeps those rows once '
         'made (HITS_KEPT = 256 entries, the first made dropped when full, a module-level dict), because a '
         'stored grading never changes and the hits are read several times in one decision: a cache size, '
         "which no decision turns on. In the taxa and feature sheets a test's rows are already bits at taxa "
         "or statements at places, and a candidate's move is the weight times the bits that fall on it.\n"
         '\n'
         "WHAT A TEST CAN SPEAK OF. Taxa: measurable(candidate, covers) is true when a taxon of 'covers' "
         '(the top taxa its database holds: a Kraken 2 index the taxa its manifest names, geNomad viruses '
         "and cellular organisms, VITAP viruses) is on the candidate's lineage, so a virus database says "
         "nothing for or against a bacterium. Feature calls: when the slot's kind is a kind the test covers, "
         'or above or under one in the type hierarchy, so a protein search earns no differential between two '
         'tRNAs. lead_rivals keeps only those candidates, so a test is paid only for a pair it could tell '
         'apart; covers bears on the pair alone, and a test still adds its bits to every candidate they fall '
         'on. The name credit has no covers: a test measures a candidate by giving it a measurement.\n'
         '\n'
         'WHICH TARGETS. For the names, targets(reader, scope) is each subject of the scope, or the proteins '
         'of the feature records held for it (leaving out a record joined into another), so an Episode '
         'commissioned on a genome finds answers for the proteins called inside it; candidate_measurements '
         'reads only sources whose target is one of these.\n'
         '\n'
         'In the library nothing calls candidate_measurements itself: candidate_table, candidate_standing '
         'and dataset_bests read the same measurements.',
 'shows': 'from function_library.grading.differential_credit import test_value\n'
          'from function_library.grading.feature_candidates import measurable as speaks_of_kind\n'
          'from function_library.grading.taxon_candidates import measurable as speaks_of_taxon\n'
          '\n'
          '# Replicates of one candidate in one test count as its best, never their sum or mean.\n'
          "replicates = [{'test': 'profile_scan:pfam@x', 'candidate': 'F', 'value': value} for value in "
          '(0.4, 0.7, 0.5)]\n'
          "assert test_value(replicates, 'F') == 0.7\n"
          '# A ranked hit list is valued as the claim it makes: top hit x run / (run + 1) x (0.5 + 0.5 x '
          'taxa share).\n'
          "test = 'database_search:bvbrc:blastp:bacteria@s1'\n"
          "hits = [{'test': test, 'candidate': name, 'value': value, 'rank': rank, 'taxon_id': None}\n"
          "        for rank, name, value in ((1, 'A', 0.9), (2, 'A', 0.85), (3, 'A', 0.8), (4, 'B', 0.7), "
          "(5, 'A', 0.6))]\n"
          "assert abs(test_value(hits, 'A') - 0.9 * 3 / 4 * 0.5) < 1e-12\n"
          '# A test is paid for separating only candidates it can speak of: a virus database says nothing of '
          'a bacterium,\n'
          '# a protein search nothing of a tRNA.\n'
          "assert not speaks_of_taxon({'lineage_taxon_ids': [131567, 2, 1224]}, [10239])\n"
          "assert speaks_of_kind({'kind': 'mature_peptide'}, ['CDS']) and not speaks_of_kind({'kind': "
          "'tRNA'}, ['CDS'])\n",
 'runs': 'python',
 'seen_in': (('grading/candidate_measurements.py',
              "candidate_measurements and _read: one test per graded source, read by its sheet's schema, "
              'named kind@source; held_sources; targets; search_hits and kept_search_hits, the value of each '
              'hit that tools and credit share'),
             ('grading/differential_credit.py',
              'test_value: the largest replicate, or the claim of a ranked hit list; the tests ordered by '
              'their first measurement'),
             ('grading/taxon_candidates.py',
              'held_sources, taxon_tests (a classification named sheet@sequence and held once, a claim test '
              "sheet@source), sheet_of and measurable by the database's covers"),
             ('grading/feature_candidates.py',
              'held_sources, feature_tests (the same sheet of one sequence from a later source left out), '
              'sheet_of and measurable by kind'),
             ('grading/hit_list_claim.py', 'claim_value and taxa_share, the value of a ranked block of hits'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'passes held_sources(records) to the table, the standing and the dataset bests'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'passes held_sources(records) to taxon_table'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'passes held_sources(records) to feature_table'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              "the root passes its own list of sources to taxon_table: the organism Episode's, then the "
              'claim sources of the searches')),
 'leads_to': (('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'the credit these tests are counted into, in this order: entries once, and one differential '
               'of the two leaders a test'),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'how alignments, clusterings and site reports made from data already held are read and '
               'credited so that only what is new earns'),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               'why a ranked hit list is valued by its top hit, the run below it and its taxa, and how the '
               'run is cut'),
              ('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               "how each test's values are put on one scale, by the weight of its sheet, before they enter a "
               'score'),
              ('grading/lessons/candidate_measurements/candidate_table/facts_beside_the_scores_that_enter_no_credit.py',
               'what the same hits give beside the scores: families, organisms and feature types, and the '
               'hits that named nothing in three kinds'),
              ('episodes/lessons/gene_annotation/rivals_kept_and_the_two_leaders_told_apart.py',
               'the path these tests serve in the three Episodes: which candidates a test measures in each, '
               'the tests gone through in the order they came, and what the deciding model is shown of the '
               'rivals'))}
