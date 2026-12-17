LESSON = {'topic': 'A saved database search is worked out again from its sheet alone, in stages: the files are read '
          'only when every record names them alike, the sheet is admitted before any number, and a stage '
          'that cannot go on leaves a coded issue and a status word, never a guess',
 'use_when': 'numbers are to be worked out, later and again, from the kept output of a similarity search '
             'against a database (a database of reference sequences, or an archive of reads, references or '
             'genomes), by code that runs no program and fetches nothing, and a later step must tell a '
             'search that found nothing from one that could not be read and from one whose record '
             'contradicts itself',
 'files': ('task.py',),
 'says': 'The point: the calculation is a pure function of one saved sheet. It copies the sheet, checks it '
         'again in the closed form it was made under, opens no file, runs nothing, never changes the sheet, '
         'and gives the same document for the same sheet. Before it measures anything it establishes, in '
         'order, that what it is about to measure is what every record says it is. Each check that fails '
         'adds an issue whose code names the fault and whose address is the search, or the native row, it is '
         "about; it does not raise. Only a defect of the caller's own arguments (a sheet not in its closed "
         'form, a model of the wrong shape) raises ValueError. The whole result carries one status word: '
         "'incompatible' (what was saved contradicts itself or is not this kind of search), 'unavailable' (a "
         "fact needed could not be established), 'no_reported_hits' (the search ran and said it found "
         "nothing), 'partial' or 'complete'.\n"
         '\n'
         'The path, from the kept files to the numbers.\n'
         '(1) Choosing what to read (bind_native_blast_database_convergence, for the kept files of a '
         'finished iterative search, psiblast or deltablast; a collection whose program, mode, query kind, '
         "request or return code differs from the job's raises as the caller's defect). The report and the "
         "query file are taken from what the original job declared, found through the sealed record's "
         'manifest, and each is given a state by comparing every account of it: the capture in the sealed '
         'record, its catalog entry, the bytes handed in, and, for the query, the digest and size the job '
         "declared. 'missing_capture', 'identity_conflict', 'bytes_unavailable' or 'available'. The "
         "collection's query operands are classed 'zero', 'unique', 'multiple' or 'conflicting' (a candidate "
         'with no artifact key or record ordinal, one naming another file than the captured query, or two '
         "describing one place differently); 'conflicting' is decided before the count, so a single "
         "candidate that contradicts the file is not taken as unique. The program's output is read, by its "
         'extractor and once, only when both files are available and the operand is unique; otherwise the '
         "result says 'not_invoked', holds no extraction and lists its coded issues, in the same closed "
         'shape as a read. Before anything is chosen the sealed record is qualified against the job and an '
         "identity given from outside it, by the producer's own validator.\n"
         '(2) The sheet of one search (populate_blast_sequence_database_sheet; the lesson on what is kept).\n'
         '(3) Admission (_admit): every disagreement is collected, not the first. The search binding and the '
         "report source must name this search; for a report read from a member of an archive, the member's "
         "ordinal must match and its digest must be recorded and equal the report source's (not recorded is "
         "'member_digest_unverifiable', different is 'member_digest_mismatch'); the stage must be the "
         "sequence database, with its provenance (a stage not resolved is 'stage_unresolved', a domain "
         "database is 'stage_incompatible'); the database must not be a profile or domain kind and the "
         'program must be one this calculation covers, with a sequence reference '
         "('target_population_incompatible'); the saved program context is resolved again from its own facts "
         'and must equal itself with a geometry program; the normalized search and the native report must '
         "name the same program and version; a JSON report's search target must be one database, the one the "
         'normalized search holds.\n'
         '(4) The query axis (the lesson on fractions). (5) The rows are read again from the kept native '
         'bytes and each row is given its address (the lesson on what is kept). (6) Description and sequence '
         "bindings are kept only if they name this search. (7) Each reference's length is qualified (the "
         "lesson on fractions). (8) The kind's database grader builds the sheet of the search from the "
         'qualified rows. (9) Every issue of an HSP, of the grader and of the coordinates is carried with '
         "the address of its native row. (10) function_weights (the grader's reference kernel, unchanged; no "
         'source category becomes a confidence) and the coverage of the selected query interval are worked '
         "out. (11) The run's reporting facts are compared with what was read (whether a hit array was "
         "present and how many hits it held; a difference is 'reporting_native_conflict'), and a return code "
         "other than 0 or a producer not complete is 'execution_completion_unqualified'.\n"
         'A failed admission, or rows that cannot be read again or do not match the saved ones, ends the '
         'calculation there with no database sheet and no weights; a failure at a later stage adds its issue '
         'and the stages after it run.\n'
         '\n'
         "What the status says. 'incompatible' is the starting word; admission leaves it so when it fails by "
         'one of six faults (stage incompatible, target population incompatible, member digest mismatch, '
         'search binding naming another search, program context incompatible or unresolved), and so does a '
         "reading of the rows again that finds a conflict or an unsupported format. 'unavailable' is any "
         'other failure of admission, a table with no layout, or a row check that could not be made. '
         "'no_reported_hits' only when the run finished (return code 0, producer complete), the report and "
         'the normalized search both say a hit array is present and empty, and the query is named in the '
         "report; no hits otherwise is 'unavailable'. With hits, 'partial' if there is any issue at all and "
         "'complete' if none. Because every issue counts, thin metadata (no query digest, no database "
         "release) is enough for 'partial': a later step that needs a stricter reading looks at the issue "
         'codes, not at the word.\n'
         '\n'
         'The variation for archives: calculate_blast_vdb_components measures a search of an archive of '
         'sequencing reads, reference sequences or whole-genome sequences (blastn_vdb, tblastn_vdb) on the '
         "same path, with these adjustments. Its sheet's closed check admits only those programs and archive "
         "reference kinds, so a search of the wrong kind is refused as the caller's defect, and there is no "
         'stage to admit. It runs its own admission (_source_rows) and then the same reading of rows again '
         "(it imports _rows from its kind's sequence-database copy, and runs none of that file's admission, "
         'metadata kernel or probability calculation). A program context whose reported or geometry program '
         "is unknown is 'unavailable' there. The sequence-database calculation calls an unknown geometry "
         "program 'incompatible' ('program_context_unresolved'), and an unknown reported program is a fault "
         "there only when the native report names a program ('unavailable'). An unsupported format is "
         "'unavailable' there and 'incompatible' in the sequence-database calculation. The other way round, "
         'a report source naming another file or member, a normalized search or native report whose program '
         'or version disagrees with the saved context, or a JSON search target that is not the one database '
         "is 'incompatible' there and 'unavailable' in the sequence-database calculation, where only the six "
         "faults named above make a failed admission 'incompatible'. For a JSON report it also compares the "
         'saved hit array, hit count, statistics and parameters with the raw document '
         "('native_reporting_conflict', incompatible); a run whose recorded hit count or hit array differs "
         'from what was read keeps the same code without being made incompatible: it clears the '
         "'complete_for_...' flags and rules out 'no_reported_hits'. A failure does not stop it: every "
         'section is returned, and every headline count (subjects, alignments, members of each kind, groups, '
         "samples) is empty with the reason 'incompatible_input' or 'missing_input', never a zero; a search "
         "read but cut short, or whose program did not finish, keeps its counts and clears each section's "
         "'complete_for_...' flag, so a count is read as a floor. Its 'no_reported_hits' asks, in place of a "
         "named query, that the query's length be known from a bound, consistent query; any other empty "
         "search is 'unavailable' with the issue 'native_zero_hit_unqualified'. Its 'complete' is stricter: "
         "no issue anywhere, and every subject's geometry complete with its member and selected-query "
         'coverages known, membership, sequence groups and origin samples complete, one taxon per subject, '
         "at least one feature and one population record, every population record available. The code's "
         'comment: optional inputs do not invent applicability, so an unknown feature, taxon or population '
         "scope stays 'partial'. And it has no function-probability model: 'function_weight_model' is "
         "unavailable with the reason 'vdb_function_weight_model_not_defined', and no threshold, weight or "
         'grade appears in the document. A designer takes the sequence-database form where a weight model '
         "exists for the database's annotated references, and the archive form where what is wanted are "
         'measures of membership, samples, features and populations with no weight defined; in both, '
         "'complete' says that every part was available and consistent, not how good the evidence is.\n"
         '\n'
         'The copies for kinds of evidence. Each of the three kinds of evidence (sequence homology, gene '
         'context, evolutionary history) has its own copy of each of the three files. The sequence-database '
         "copies differ only in two import lines: the kind's database grader and the kind's alignment grader "
         '(gene context takes the shared similarity-search one); nothing they define names a kind, so a '
         'sheet saved by one copy is checked and calculated by another the same way. The archive copies '
         "differ only in their two imports (the kind's alignment grader and _rows from the kind's own "
         'sequence-database copy). The binding copies differ in the extractor they import and in the same '
         'module name written as a constant in the closed shape of a record, so a binding made with one '
         "kind's extractor fails another kind's check. To make the calculation for another kind, copy the "
         'file and change those lines.\n'
         '\n'
         "Who uses them: each kind's reader of native database results makes a sequence-database sheet for a "
         'search whose stage is the sequence database (a domain-database search goes to the profile sheet, '
         'an archive search to the archive sheet), checks a supplied convergence binding again and compares '
         'its catalog with its own; the standard-database reader makes a sheet for every search, with an '
         "unresolved binding when none could be tied, and that sheet is then calculated as 'unavailable'; "
         "each kind's archive function-sheet reader calls calculate_blast_vdb_components for its base "
         'components.\n'
         '\n'
         'Fixed numbers: none that an Episode decides on. The status words, issue codes and program lists '
         'are vocabulary; identifiers of at most 512 characters and non-negative counts are guards of the '
         "closed shape; the model's default temperature_bits of 1 belongs to the grader's formula and is "
         'only checked here.',
 'shows': 'import json\n'
          'from function_library.tools.blast_report_collection import parse_blast_report_collection\n'
          'from function_library.calculations.sequence_homology_evidence_blast_sequence_database import (\n'
          '    populate_blast_sequence_database_sheet, calculate_blast_sequence_database_components)\n'
          '\n'
          'HIT = {"num": 1, "len": 20, "description": [{"id": "gnl|x|1", "accession": "P1", "title": "t", '
          '"taxid": 9606}],\n'
          '       "hsps": [{"num": 1, "bit_score": 30.0, "score": 60, "evalue": 1e-5, "identity": 5, '
          '"positive": 5, "gaps": 0,\n'
          '                 "align_len": 6, "query_from": 1, "query_to": 6, "hit_from": 3, "hit_to": 8,\n'
          '                 "qseq": "MKTAYI", "hseq": "MKTAYL", "midline": "MKTAY"}]}\n'
          '\n'
          'def sheet_of(hits, stage="sequence_database", binding_key=None):\n'
          '    report = {"program": "blastp", "version": "BLASTP 2.15.0+", "search_target": {"db": "nr"}, '
          '"params": {},\n'
          '              "results": {"search": {"query_id": "Query_1", "query_title": "q", "query_len": 8, '
          '"hits": hits, "stat": {}}}}\n'
          '    operand = {"role": "query", "artifact_key": None, "record_ordinal": None, "native_id": '
          '"Query_1", "native_title": "q",\n'
          '               "subject_ref": None, "molecule": "protein", "length": 8, "selected_interval": [0, '
          '8], "identity": None}\n'
          '    invocation = {"execution_program": "blastp", "scientific_mode": "database", "resource_kind": '
          '"local",\n'
          '                  "query_kind": "sequence", "reference_kind": "sequence", "request": {},\n'
          '                  "effective_options": {"requested_hit_limit": 10, "requested_hsp_limit": None},\n'
          '                  "operands": [operand], "completion": {"native_returncode": 0, '
          '"producer_complete": True}}\n'
          '    collection = parse_blast_report_collection(\n'
          '        {"r": json.dumps({"BlastOutput2": [{"report": report}]}).encode()},\n'
          '        artifacts=[{"artifact_key": "r", "role": "primary_report", "format": "json2", "fields": '
          'None, "delimiter": None}],\n'
          '        invocation=invocation)\n'
          '    search = collection["searches"][0]\n'
          '    binding = {"search_key": binding_key or search["search_key"], "stage": stage, '
          '"biological_round": None,\n'
          '               "database_identity": None, "input_pssm_key": None,\n'
          '               "provenance": {"source_ref": "s", "pointer": ""} if stage else None}\n'
          '    return populate_blast_sequence_database_sheet(\n'
          '        search, report_source={"artifact_key": "r", "artifact_ref": "ref-r", "member_ordinal": '
          'None, "member_sha256": None},\n'
          '        search_binding=binding,\n'
          '        query_binding={"operand": operand, "axis_kind": "sequence", "full_length": 8, '
          '"coordinate_unit": "aa",\n'
          '                       "sequence_sha256": None, "pssm_key": None, "master_mapping_ref": None},\n'
          '        reference_metadata=[], description_bindings=[], sequence_identity_bindings=[])\n'
          '\n'
          'assert calculate_blast_sequence_database_components(sheet_of([]))["status"] == '
          '"no_reported_hits"   # ran, found nothing\n'
          '\n'
          'found = calculate_blast_sequence_database_components(sheet_of([HIT]))\n'
          'assert found["status"] == "partial"                    # hits read, but the query digest and the '
          'database release are missing\n'
          'assert "blast_sequence_database_query_sequence_digest_unavailable" in [issue["code"] for issue in '
          'found["issues"]]\n'
          '\n'
          'unresolved = calculate_blast_sequence_database_components(sheet_of([HIT], stage=None))\n'
          'assert unresolved["status"] == "unavailable"           # nothing contradicts; the stage could not '
          'be established\n'
          'assert unresolved["components"]["database_sheet"] is None\n'
          '\n'
          'assert calculate_blast_sequence_database_components(sheet_of([HIT], '
          'stage="domain_database"))["status"] == "incompatible"\n'
          '\n'
          'other = dict(sheet_of([])["search"]["search_key"], report_index=1)\n'
          'refused = calculate_blast_sequence_database_components(sheet_of([HIT], binding_key=other))\n'
          'assert refused["status"] == "incompatible"              # the binding names another search than '
          'the one it is bound to\n'
          'assert refused["components"]["function_weights"] is None\n',
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_blast_sequence_database.py',
              'calculate_blast_sequence_database_components: _admit, then _rows, _links, '
              "_qualify_references, the grader's _build_database_sheet and _selected_coverage, and the "
              'status at the end; the copy whose lessons these are'),
             ('calculations/gene_context_evidence_blast_sequence_database.py',
              'the same calculation; imports grading/gene_context_evidence_blast_database_grader.py and the '
              'shared grading/similarity_search_blast_pairwise_grader.py'),
             ('calculations/evolutionary_history_evidence_blast_sequence_database.py',
              'the same calculation; imports grading/evolutionary_history_evidence_blast_database_grader.py '
              'and grading/evolutionary_history_evidence_blast_pairwise_grader.py'),
             ('calculations/sequence_homology_evidence_blast_vdb_calculators.py',
              'the archive variant: _source_rows is its own admission (unknown context and unsupported '
              "format 'unavailable'; JSON statistics and parameters compared with the raw document); "
              'calculate_blast_vdb_components runs every section even after a failure, empties the headline '
              "counts with a reason, and asks more of 'complete'"),
             ('calculations/gene_context_evidence_blast_vdb_calculators.py',
              'the archive variant for gene context; only its two imports differ'),
             ('calculations/evolutionary_history_evidence_blast_vdb_calculators.py',
              'the archive variant for evolutionary history; only its two imports differ'),
             ('calculations/sequence_homology_evidence_native_blast_database_convergence.py',
              'bind_native_blast_database_convergence: _selections takes the files from the job and the '
              'manifest, _state compares every account of each file, _classify classes the query operands; '
              'the extractor is called only on the unique, available route'),
             ('calculations/gene_context_evidence_native_blast_database_convergence.py',
              'the same binding; its extractor import and the module name fixed in its record shape are the '
              'gene context ones'),
             ('calculations/evolutionary_history_evidence_native_blast_database_convergence.py',
              'the same binding; its extractor import and the module name fixed in its record shape are the '
              'evolutionary history ones'),
             ('forms/blast_program_context.py',
              'resolve_blast_program_context, run again on the saved context at admission'),
             ('tools/blast_report_collection.py',
              '_program_context makes the context the first time, with a null geometry program when it '
              'cannot be resolved; that null is what admission later finds unresolved'),
             ('forms/native_blast_database_contracts.py',
              'validate_native_blast_database_bundle qualifies the sealed record before any file is chosen'),
             ('grading/sequence_homology_evidence_blast_database_grader.py',
              '_build_database_sheet makes the sheet of the search (step 8) and '
              'calculate_database_probabilities makes function_weights (step 10)'),
             ('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              'populate_native_blast_database_sheets sends a search by its stage and program to the '
              'sequence-database, profile or archive sheet, and checks a supplied convergence binding again'),
             ('readers/sequence_homology_evidence_native_blast_standard_database_metadata.py',
              'makes a sheet for every search, with an unresolved binding when none could be tied'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              'calls calculate_blast_vdb_components for its base components')),
 'leads_to': (('calculations/lessons/sequence_homology_evidence_blast_sequence_database/populate_blast_sequence_database_sheet/what_is_kept_of_a_search_lets_it_be_checked_again_the_rows_are_read_again_from_the_kept_bytes_and_a_saved_binding_is_checked_from_its_own_parts.py',
               'what the sheet of one search keeps, how its rows are read again from the kept bytes and '
               'addressed, and how a saved binding is checked from its own parts'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/every_fraction_of_a_search_says_what_it_is_over_and_a_count_from_alignments_not_all_read_is_kept_as_a_floor_with_no_fraction.py',
               "the measuring stages: the query axis, each reference's length, the coverage of the selected "
               "stretch, and the archive's fractions over features and populations"),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/a_hit_is_tied_to_a_member_a_sample_a_feature_a_sequence_or_an_organism_only_through_a_stated_link_and_a_tie_that_would_need_a_guess_is_reported_unavailable.py',
               'the archive stages that tie hits to members, samples, sequences, features and organisms only '
               'through stated links'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/calculate_database_probabilities/function_weights_summed_over_sequences_from_a_kept_sheet_not_the_value_of_a_claim.py',
               'what the function_weights of the tenth stage are: a spread of the matches over the candidate '
               'functions under a stated model, not the value of a claim'),
              ('forms/lessons/blast_analysis_kind/derived_analysis_kind/a_kind_that_decides_how_a_result_is_read_is_declared_and_read_again_and_a_saved_context_is_resolved_again.py',
               'how the saved program context is resolved again at admission, and how each reader tells a '
               'context missing a fact from one that contradicts itself'))}
