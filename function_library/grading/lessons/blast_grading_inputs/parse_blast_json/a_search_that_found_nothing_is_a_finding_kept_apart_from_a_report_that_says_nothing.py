LESSON = {'topic': 'A search that ran and found nothing is a graded finding of zero, kept apart from a report that '
          'says nothing about its hits, which is named as such and never read as zero',
 'use_when': 'a search or comparison can come back empty, and whatever reads its result later (a sheet, a '
             "score, a parent's decision) must tell 'looked and found nothing' from 'the report does not "
             "say', so that neither is taken for the other or for a failure",
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'with': ('parse_blast_tabular',),
 'says': 'Point. The reader records two facts, not one: whether the report gave its hit list at all '
         '(hit_array_present) and how many hits it gave (reported_hit_count). An empty list that the report '
         'gave is a result, count 0, with no issue; a list the report left out is hit_array_present False, '
         'count null, and an issue that names it. Every later step carries the two apart: a comparison that '
         'found nothing is graded as nothing paired, and one whose report said nothing gives no number at '
         'all.\n'
         '\n'
         'How each reader tells them apart.\n'
         "- parse_blast_json: 'hits': [] is present with count 0; no 'hits' key is "
         "'blast_hit_array_not_reported'; a 'hits' that is not a list is 'blast_hit_array_invalid'. The "
         "reason is the format's: NCBI's native search schema declares hits optional, so a report that omits "
         'them leaves the count unknown, and reading it as zero would make up a conclusion.\n'
         '- parse_blast_tabular: a table has no hit list to be present or absent, so it is told by what the '
         "table says of itself. Rows read, or a comment line '# 0 hits found', make it present; an empty "
         'text, or one with neither rows nor that line, is not present, with '
         '\'blast_tabular_empty_without_zero_hit_report\' ("A bare empty file is not evidence of a completed '
         'zero-hit run"). A designer who wants zero-hit searches counted from tables keeps the outfmt 7 '
         'comment lines. Its count is the number of distinct subjects read, and null when any row could not '
         'be read.\n'
         '- The HMMER readers make the same distinction by their own markers. A web service page whose '
         "'hits' is an empty list gives a query row with acquired_hit_row_count 0 and no issue; a page with "
         "no hit list gives no query row and the issue 'hmmer_api_result_hits_missing_or_invalid'. A native "
         "HMMER text is told complete by the program's own '[ok]' end marker, and a text without it gets "
         "'hmmer_native_termination_missing', so an empty finished search is told from one cut short; the "
         "nucleotide and alignment readers give each file a status that does the same ('completed_empty' "
         "beside 'missing' and 'truncated' for an alignment).\n"
         '\n'
         'How it is carried on.\n'
         "- The pairwise sheet's status: 'no_reported_alignment' when the hit list was present and empty, "
         "'alignment_report_unavailable' when it was not reported (or a hit came without HSPs). The pairwise "
         'comparison tool says of the first: "that is a graded result, not an error."\n'
         "- The pairwise finding (blast_pairwise_features.grading_features) makes 'no_reported_alignment' a "
         'finding of zero: identical pairs 0 and both paired coverages 0.0, because nothing is paired. A '
         'sheet whose report was unavailable is not made zero: its counts are unavailable and the finding is '
         'refused. These zeros are the definition of nothing paired, not a tuned number.\n'
         '- The database sheet keeps hit_array_present and reported_hit_count under search_limits, with the '
         'meaning "hitting a limit can censor evidence, fewer hits do not establish database completeness"; '
         'its calculation context refuses a result whose presence is not a plain True or False, and the '
         'metadata accounting reports no hit list (rather than zero hits) when the array was absent.\n'
         '- The scoring of BLAST comparisons reads no comparison from a sheet with no reference: a search '
         'that found nothing adds no alignment to measure. The sequence homology evidence tools still enter '
         'a BLAST search that ran on the target into the searches it holds even when it reported no hit, so '
         'the search counts as made and cannot be dropped as though the tool was never used.\n'
         '\n'
         'When this matters to a designer. Wherever an Episode searches for something that may not be there, '
         'an empty answer is information: it tells the Episode, its credit and its parent that this was '
         "looked for here and not found. Keep it as a result with a count of zero, and keep 'the report did "
         "not say' as its own named state, so that a missing or broken report is never counted as a negative "
         'and an honest negative is never discarded as a failure. An empty answer goes only so far: it says '
         'no hit was reported for this query under the recorded search and database, and proves nothing '
         'about other databases, settings or the organism as a whole.\n'
         '\n'
         'Fixed numbers: none decides anything here; each state is a plain test of what the report holds, '
         "and the zeros of a finding of nothing are what 'nothing paired' means.",
 'shows': 'import json\n'
          'from function_library.grading.blast_grading_inputs import parse_blast_json, parse_blast_tabular\n'
          'from function_library.grading.blast_graders import grade_blast_result\n'
          'from function_library.grading.hmmer_graders import grade_hmmer_api_result\n'
          '\n'
          'def report(search, target={"db": "core_nt"}, results="search"):\n'
          '    body = {"query_id": "Q", "query_len": 30, **search}\n'
          '    return json.dumps({"BlastOutput2": [{"report": {"program": "blastn", "search_target": '
          'target,\n'
          '        "results": {results: [body] if results == "bl2seq" else body}}}]}).encode()\n'
          '\n'
          'empty = parse_blast_json(report({"hits": []}), mode="database", resource="api")\n'
          'assert (empty["search"]["hit_array_present"], empty["search"]["reported_hit_count"], '
          'empty["issues"]) == (True, 0, [])\n'
          'silent = parse_blast_json(report({}), mode="database", resource="api")\n'
          'assert (silent["search"]["hit_array_present"], silent["search"]["reported_hit_count"]) == (False, '
          'None)\n'
          'assert silent["issues"] == [{"code": "blast_hit_array_not_reported"}]\n'
          '\n'
          'said = parse_blast_tabular("# BLASTN 2.17.0+\\n# Query: q1\\n# Database: nt\\n# 0 hits found\\n", '
          'mode="database", resource="hpc")\n'
          'assert (said["search"]["hit_array_present"], said["search"]["reported_hit_count"]) == (True, 0)\n'
          'bare = parse_blast_tabular("", mode="database", resource="hpc", fields=["std"], '
          'request={"program": "blastn"})\n'
          'assert bare["search"]["hit_array_present"] is False\n'
          'assert bare["issues"] == [{"code": "blast_tabular_empty_without_zero_hit_report"}]\n'
          '\n'
          'def pairwise(search):\n'
          '    return grade_blast_result(report(search, {"subjects": ["s"]}, "bl2seq"), mode="pairwise", '
          'resource="local",\n'
          '                              output_format="json2")["sheet"]["status"]\n'
          'assert pairwise({"hits": []}) == "no_reported_alignment"\n'
          'assert pairwise({}) == "alignment_report_unavailable"\n'
          '\n'
          'inputs = {"query": {"name": "q", "kind": "protein_sequence", "alphabet": "amino", "length": 10, '
          '"sequence": "ACDEFGHIKL"},\n'
          '          "database": {"name": "pfam", "version": None, "population": None}, "native_parameters": '
          '{}}\n'
          'none_found = grade_hmmer_api_result({"status": "SUCCESS", "results": {"hits": []}}, '
          'algorithm="hmmscan",\n'
          '                                    artifact_ref="artifact_1", inputs=inputs)\n'
          'assert none_found["sheet"]["issues"] == [] and '
          'none_found["scores"]["queries"][0]["acquired_hit_row_count"] == 0\n'
          'not_said = grade_hmmer_api_result({"status": "SUCCESS", "results": {}}, algorithm="hmmscan",\n'
          '                                  artifact_ref="artifact_1", inputs=inputs)\n'
          'assert not_said["sheet"]["issues"] == [{"code": "hmmer_api_result_hits_missing_or_invalid"}]\n'
          'assert not_said["scores"]["queries"] == []\n',
 'runs': 'python',
 'seen_in': (('grading/blast_grading_inputs.py',
              'parse_blast_json sets hit_array_present and reported_hit_count from the hit list; '
              "parse_blast_tabular from rows or a '# 0 hits found' line, and names a bare empty table"),
             ('grading/*_blast_pairwise_grader.py',
              "build_pairwise_artifacts: status 'no_reported_alignment' when the hit list was present and "
              "empty, 'alignment_report_unavailable' when it was not"),
             ('grading/blast_pairwise_features.py',
              "grading_features: 'no_reported_alignment' becomes a finding of zero; an unavailable report is "
              'refused, never made zero'),
             ('grading/*_blast_database_grader.py',
              'search_limits keeps hit_array_present and reported_hit_count with the meaning that fewer hits '
              'do not establish completeness'),
             ('grading/blast_database_grading_inputs.py',
              'calculation_context requires a plain True or False presence; metadata_accounting reports no '
              'hit list rather than zero hits'),
             ('grading/scoring.py',
              'blast_comparisons: a sheet of no reported alignment has no reference and no HSPs, so no '
              'comparison is read from it'),
             ('tools/pairwise_blast_comparison.py',
              '_graded: a report of no alignment is a graded result, not an error'),
             ('tools/sequence_homology_evidence_tools.py',
              'a BLAST search that ran on the target is entered into the searches held even when it reported '
              'no hit'),
             ('literature/literature_pairwise_grading.py',
              "graded_report: a report with no alignment gives the graded 'no reported alignment' result"),
             ('grading/hmmer_graders.py',
              'grade_hmmer_api_result: an empty hit list on a page is graded as a query with no hit rows'),
             ('readers/hmmer_search_inputs.py',
              'parse_hmmer_api_result names a page with no hit list; the text reader tells a finished search '
              "by its '[ok]' marker"),
             ('readers/nhmmer_inputs.py', "each file's status tells a finished file from one cut short"),
             ('readers/hmmalign_inputs.py',
              "parse_hmmalign_stockholm's status: 'completed_empty' beside 'missing' and 'truncated'")),
 'leads_to': (('grading/lessons/blast_database_features/grading_features/a_finding_read_by_code_from_a_kept_grading_and_checked_by_the_table_its_form_is_built_from.py',
               "how the pairwise finding turns 'no reported alignment' into zeros field by field, and "
               'refuses a report that did not say'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/build_database_sheet/one_database_search_graded_into_a_sheet_each_reference_once_and_what_the_list_cannot_show.py',
               "the same distinction in a database search's sheet: what the hit limit and the metadata "
               'coverage can and cannot show'),
              ('readers/lessons/hmmalign_inputs/parse_hmmalign_stockholm/a_program_s_printed_output_is_read_in_layers_with_every_place_kept_and_a_status_that_says_whether_it_is_whole.py',
               "the same distinction made from a program's printed output: a finished file told from one cut "
               "short by the program's own end marker"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/a_failure_is_never_read_as_an_empty_result.py',
               'the other side, in an Episode: a run that did not do its job is a failure with a code, never '
               'an empty finding'))}
