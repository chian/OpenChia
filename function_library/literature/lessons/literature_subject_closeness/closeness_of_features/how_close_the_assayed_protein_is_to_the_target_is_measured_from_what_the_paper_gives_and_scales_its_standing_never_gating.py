LESSON = {'topic': "How close the protein a paper measured is to the claim's protein is measured by code, never "
          'judged and never a gate: what the paper gives is walked to records by the most exact route first '
          'with every distinct sequence kept, each is aligned with the target once, one smooth number '
          '(identity term x both coverages) is read from the graded alignment, and a standing of a floor '
          "plus that closeness scales the result's weight and its row's resolution",
 'use_when': 'evidence about one thing should count for another thing in proportion to how near the two are, '
             'and some evidence cannot be tied to the thing at all; a source names what it measured only by '
             'a name or an accession, which must be walked to a stored object (a sequence) before it can be '
             'compared; a lookup can be exact, ambiguous or empty; turning an alignment into one number; '
             'scaling a weight or a credit smoothly instead of keeping results in or out',
 'files': ('task.py', 'credit.py'),
 'with': ('identity_term', 'subject_closeness'),
 'says': 'A paper almost never gives a sequence: it gives a name, or a database identifier with its '
         "database, and often an organism. Four steps turn that into how far the result is about the claim's "
         'protein, all run by code where the result is graded, for every result that could score; nothing in '
         'them needs judgment, so nothing is offered to a model as a choice, and the whole is a tool: '
         'records in, one record out.\n'
         '1. Walk to records, the most exact route first (resolve_subject). A stated identifier with its '
         'database is fetched directly: a UniProt accession by accession, a GenBank or RefSeq protein '
         'accession through the NCBI protein fetch, a BV-BRC feature by its patric id, a locus tag in BV-BRC '
         "by the RefSeq locus tag and then the alternate one, within the organism's genomes when the "
         "organism is stated. An identifier not of the stated database's shape, one the database does not "
         'hold (a 404 or 400 answer), or a database with no route gives no candidate, and the walk goes on '
         'to the name: a UniProt search of gene and protein name (with the organism), and, when the '
         "organism's BV-BRC lineage says bacterium or archaeon, BV-BRC by gene and by product within its "
         'genomes (an organism with no genome there gives no rows). The name it is handed has fused tags '
         'removed, since the lookup wants the protein. Every record found is kept as it came, with its '
         'request, transport, answer and time, as a reference record whose sequence is a text artifact, so '
         'it can be inspected and the lookup repeated; a BV-BRC sequence is accepted only when it hashes to '
         'the md5 its feature names.\n'
         '2. Count by distinct sequence and keep every candidate. Two database entries of one protein are '
         'one candidate, not two doubts (the first found stands, UniProt first; for BV-BRC the feature with '
         'the least patric id). The outcome is a closed word with the count and every candidate: database_id '
         'or name_unique for one, name_ambiguous for several (a locus tag with no organism can match several '
         'too), unresolved for none. The lookup does not choose: the code that knows what the match is for '
         'measures each candidate against the target and the closest carries the result (an earlier one '
         'keeps a tie); the count is kept as a recorded fact and lowers nothing.\n'
         '3. Align once per pair (subject_closeness). One awaited call runs one pairwise BLAST comparison, '
         "the program chosen by the two records' molecules, with the paper's protein as query and the "
         "target's input record as reference; the comparison is graded into the pairwise sheet and kept, and "
         'nothing is graded twice here. The unit that calls it declares the service job_access and holds the '
         'settings blast_executable_directory and blast_resource_id; each pair runs under its own job key, '
         'and the page asks each distinct pair, and each distinct lookup, once.\n'
         '4. One smooth number, then a standing. closeness_of_features reads the graded features: closeness '
         "= identity_term(paired identity) x the fraction of the paper's protein the alignment pairs x the "
         'fraction of the target it pairs. The identity term is a logistic rescaled to be exactly 0 at '
         'identity 0 and exactly 1 at identity 1, so the closeness is exactly 1.0 only for the identical '
         'full-length sequence, 0.0 when nothing aligns, and has no step. A coverage counts because an '
         'alignment over half the target means the experiment used part of it, or the target holds more than '
         "the experiment's protein: it halves the closeness. identified_closeness turns it into the result's "
         'standing, SUBJECT_UNIDENTIFIED_STANDING + (1 - SUBJECT_UNIDENTIFIED_STANDING) x closeness; a '
         'subject not identified, or with no sequence to compare (closeness None), stands at the floor, the '
         'same value as a resolved protein of closeness 0, so the scale has no step between them. The '
         "standing multiplies each result's weight, so the score scales with it, and a row's resolution by "
         'the greatest standing of its members, so an added result never lowers it. Above the page, what has '
         "been learned is the sum over independent groups of each group's strongest result, and a result's "
         'strength carries this weight, so the closest evidence says the most and the furthest adds some, '
         'weakly.\n'
         'The circumstance and the reason. The exact sequence counts in full, a close relative for less, a '
         'distant one a little, and evidence that cannot be tied to a sequence counts for very little: only '
         'evidence on an identifiable sequence should count for much, and nothing is a gate. A threshold of '
         "'same or not' would throw away near relatives and make the score jump; dividing by the number of "
         'matches would treat two entries of one protein as two doubts. Use the same shape wherever a lookup '
         'can be exact, ambiguous or empty: a closed word, the count, and every candidate, with the choice '
         'left to the code that knows what the match is for.\n'
         'What it raises. Finding nothing is the word unresolved, and two proteins that do not align are a '
         'completed comparison of closeness 0.0: both are outcomes. A failure of a transport or a provider '
         'raises, a BV-BRC sequence that does not match its md5 raises, and a comparison that did not '
         'complete raises RuntimeError with its code, which the page does not repair: a broken lookup or '
         'program is never mistaken for a protein that does not exist or is far.\n'
         'Fixed numbers. IDENTITY_MIDPOINT = 0.40, where the identity term is one half, set where enzyme '
         'function is usually kept above about 40% identity and becomes unreliable below it, and below '
         'roughly 25-30% over a long alignment a shared fold no longer implies a shared function; '
         'IDENTITY_WIDTH = 0.12, giving about 0.13 at 20% identity, 0.49 at 40%, 0.84 at 60% and 0.99 at '
         '90%, so no range is flat (a narrower width approaches a gate). These two trade how fast evidence '
         'is discounted as sequences diverge. SUBJECT_UNIDENTIFIED_STANDING = 0.05, near zero so that only '
         'evidence on an identifiable sequence counts for much, above zero so that no step appears. All '
         'three are settings of automatic scoring. The read limits of the lookup are its own limits: '
         'UNIPROT_NAME_RESULTS = 25 (the largest page the UniProt search allows; a name matching more '
         'distinct proteins than a handful is already strongly ambiguous), BVBRC_FEATURE_ROWS = 100 for '
         'feature rows and for the genomes of one organism (the batch size of the BV-BRC reader; the rows of '
         'one name are mostly one protein in many genomes, collapsed by sequence), BVBRC_TAXON_ROWS = 25 for '
         'one organism name, and the sequence request asks four rows for each md5 and never fewer than 25. '
         'None takes a decision from an Episode.',
 'shows': 'from function_library.literature.literature_subject_closeness import closeness_of_features, '
          'identity_term\n'
          'from function_library.literature.literature_target import identified_closeness\n'
          '\n'
          'print([round(identity_term(x), 2) for x in (0.0, 0.2, 0.4, 0.6, 0.9, 1.0)])   # [0.0, 0.13, 0.49, '
          '0.84, 0.99, 1.0]\n'
          "half = closeness_of_features({'paired_identity': 0.5, 'query_paired_coverage': 1.0,\n"
          "                              'reference_paired_coverage': 0.5, 'sheet_refs': ['comparison_1']})\n"
          "print(round(half['closeness'], 3))   # 0.346: half the target covered halves it\n"
          "nothing = closeness_of_features({'query_paired_coverage': 0.0, 'reference_paired_coverage': 0.0,\n"
          "                                 'sheet_refs': ['comparison_1']})\n"
          "assert nothing['closeness'] == 0.0   # nothing aligned: an outcome, not an error\n"
          "assert identified_closeness({'subject_resolution': 'name_unique', 'subject_closeness': 1.0}) == "
          '1.0\n'
          "floor = identified_closeness({'subject_resolution': 'unresolved', 'subject_closeness': None})\n"
          "assert floor == identified_closeness({'subject_resolution': 'name_ambiguous', "
          "'subject_closeness': 0.0}) == 0.05\n",
 'runs': 'python',
 'seen_in': (('literature/literature_subject_closeness.py',
              'closeness_of_features and identity_term: the smooth product and its two settings; '
              'subject_closeness: the one comparison per pair, the program chosen by molecule, a failure '
              'that raises'),
             ('literature/literature_subject_resolution.py',
              'resolve_subject: the routes in order of exactness, the count by distinct sequence, the four '
              'words, every candidate kept, each record kept as it came; its read limits'),
             ('literature/literature_target.py',
              'identified_closeness and SUBJECT_UNIDENTIFIED_STANDING: the floor plus the closeness; the '
              'match count is not read'),
             ('literature/literature_page_update.py',
              '_identifier and _identified_subject: each lookup and each pair asked once, the name looked up '
              'without fused tags, every candidate measured and the closest kept, identification only where '
              'a result could score'),
             ('literature/literature_pairwise_grading.py',
              'grading_features: the paired identity and the two paired coverages the closeness is read '
              'from'),
             ('tools/literature_pairwise_blast.py',
              'pairwise_blast_comparison and PROGRAM_MOLECULES: the comparison that is run and graded'),
             ('literature/literature_resolution.py',
              'row_weight and row_resolution: where the standing multiplies the weight and the resolution'),
             ('literature/literature_row.py',
              'the row keeps the standing of its best identified member, ties by the least result reference'),
             ('literature/literature_strongest_evidence.py',
              "a result's strength is log_ratio x weight x effect_support, so the standing in the weight "
              'reaches what is learned above the page: each independent group adds its strongest result'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'update_sheet and SERVICES: the page binds resolve_subject to its store and subject_closeness '
              "to its context, declares job_access, and names the annotation's first subject record as the "
              'target to compare with'),
             ('acquisition/api_bvbrc.py', 'BVBRCDataClient: the client the BV-BRC routes use'),
             ('tools/literature_bvbrc_query.py', 'encode_native_query: how each BV-BRC request is built')),
 'leads_to': (('literature/lessons/literature_target/target_match/whether_a_result_bears_on_a_claim_is_two_questions_who_was_measured_and_what_was_asked_and_a_missing_link_is_graded_not_dropped.py',
               'who was measured: the closeness decides same or related, and without it the names decide'),
              ('literature/lessons/literature_row/merge_row_state/a_row_is_rebuilt_from_all_it_holds_and_named_by_its_content_so_its_credit_is_the_change_of_its_resolution.py',
               "how the standing multiplies a row's resolution, taken as the greatest among its members so "
               'that an added result never lowers it, and so scales the credit'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the page's side of the identification: when it is spent and how its answers are shared"),
              ('literature/lessons/literature_identity_extraction/validate_identity_answer/which_experiment_a_passage_describes_is_asked_as_written_and_quoted_and_code_assigns_identity.py',
               'the form that records the name, identifier, database and organism the walk starts from'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               'the graded features the closeness is read from'),
              ('literature/lessons/literature_pairwise_grading/graded_report/one_report_is_graded_at_once_kept_whole_beside_its_native_report_and_labelled_as_a_product.py',
               "how the comparison's report is graded into the sheet"),
              ('episodes/lessons/answer_question/find/never_code_that_looks_for_words_to_decide_what_counts.py',
               'the principle this measure is a case of: whether the protein measured is the one asked about '
               'is measured on the thing itself, and a name that differs no longer excludes it, never code '
               'matching words'))}
