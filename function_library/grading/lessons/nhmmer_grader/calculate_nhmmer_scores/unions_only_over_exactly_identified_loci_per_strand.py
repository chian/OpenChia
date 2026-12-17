LESSON = {'topic': 'How much several nucleotide hits cover together: unions only over loci of one exactly identified '
          'query, target, strand and round',
 'use_when': 'adding up how much of a model or of a sequence several hits cover together, so that '
             'overlapping hits count once and hits are never merged because their operands only share a name '
             'or because they lie on opposite strands',
 'files': ('task.py',),
 'says': "Each query of the scores carries 'unions': for every group of loci with one exact query, one exact "
         'target, one strand and one round, the merged intervals and their length on five axes (model span, '
         'sequence span, sequence envelope, paired model positions, paired sequence positions), with '
         'coverage of the full length. A locus joins a group only when the sheet gave it a union identity, '
         'which build_nhmmer_sheet does only when both operands are identified exactly (the native query '
         'occurrence or the one supplied query, and a single matching supplied target), never by equal '
         'display names alone, and only when a supplied sequence, if there is one, matches the shown '
         'alignment. Loci on the plus and the minus strand are never merged, and overlapping loci of one '
         'group add their positions once. Within a group, a locus whose interval on an axis is unavailable '
         "is named in 'omitted_record_keys' and the union says whether all supplied loci were measured; its "
         "population is 'observed identified loci only' and 'hit_population_complete' stays null. The "
         'coverage is null when the loci disagree on the full length or the merged length exceeds it. Groups '
         'whose query is no native query of the sheet (a table with no report, joined to the supplied query) '
         "are kept under a query entry 'inputs/query'. Use it when the question is how much of a site model "
         'or a stretch of sequence several hits cover together; a locus whose operands could not be '
         'identified stays measured on its own row and adds nothing to a union.',
 'shows': 'from function_library.readers.nhmmer_inputs import parse_nhmmer_artifacts, build_nhmmer_sheet\n'
          'from function_library.grading.nhmmer_grader import calculate_nhmmer_scores\n'
          '\n'
          'tblout = ("# target name accession query name accession hmmfrom hmm to alifrom ali to envfrom env '
          'to sq len strand E-value score bias description\\n"\n'
          '          "contig1 - site1 - 1 20 101 120 99 122 500 + 1e-05 30.5 0.1 -\\n"\n'
          '          "contig1 - site1 - 10 20 110 125 108 127 500 + 1e-03 22.0 0.0 -\\n"\n'
          '          "contig1 - site1 - 5 20 130 115 132 113 500 - 2e-03 21.0 0.0 -\\n"\n'
          '          "# [ok]\\n")\n'
          'native = parse_nhmmer_artifacts(program="nhmmer", artifacts={"tblout": tblout}, '
          'artifact_refs={"tblout": "artifact_1"},\n'
          '                                engine_version="3.4")\n'
          'inputs = {"query": {"name": "site1", "kind": "profile", "length": 20},\n'
          '          "targets": [{"name": "contig1", "kind": "nucleotide_sequence", "length": 500}],\n'
          '          "native_parameters": {"query_construction_mode": "hmm"}}\n'
          'query = calculate_nhmmer_scores(build_nhmmer_sheet(native, inputs=inputs))["queries"][0]\n'
          'assert query["record_key"] == "inputs/query"\n'
          'groups = {group["strand"]: group["union_components"] for group in query["unions"]}\n'
          'assert groups["+"]["sequence_span"]["intervals"] == [[100, 125]] and '
          'groups["+"]["sequence_span"]["positions"] == 25\n'
          'assert groups["+"]["model_span"]["positions"] == 20 and groups["+"]["model_span"]["coverage"] == '
          '1.0\n'
          'assert groups["-"]["sequence_span"]["intervals"] == [[114, 130]]\n'
          'unidentified = dict(inputs, targets=[])\n'
          'assert calculate_nhmmer_scores(build_nhmmer_sheet(native, inputs=unidentified))["queries"] == '
          '[]\n',
 'runs': 'python',
 'leads_to': (('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               'where a locus gets its union identity: only when both operands are identified exactly and a '
               'supplied sequence matches the shown alignment'),
              ('grading/lessons/evolutionary_history_evidence_blast_pairwise_grader/project_blast_union/several_alignments_of_one_pair_measured_alone_and_joined_by_position.py',
               'the same rule for several alignments of one pair from BLAST: positions united once, '
               'alternative mappings kept as conflicts'),
              ('grading/lessons/hmmer_search_grader/calculate_hmmer_search_scores/actual_sequence_identity_only_on_proven_operands_and_no_double_counting.py',
               'the protein search counterpart: unions per hit occurrence and round, and dependent rounds '
               'never counted as independent evidence'))}
