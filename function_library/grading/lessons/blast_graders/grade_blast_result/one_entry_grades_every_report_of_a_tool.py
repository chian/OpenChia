LESSON = {'topic': 'One grading entry for each tool: it picks the reader, the sheet and the calculator from what the '
          'report is (its format and mode for BLAST, its program for HMMER), and readers turn each native '
          'format into one normalized result with the native document kept whole',
 'use_when': 'a search or comparison tool has fetched its report, possibly in one of several native formats '
             'or from a web service instead of a local run, and the report must be graded by code in the '
             'same step into the one sheet later scoring reads, with no caller and no model naming the route',
 'files': ('task.py', 'episode.py'),
 'with': ('main',),
 'says': 'Point. Every report of one tool is graded through one entry: grade_blast_result for BLAST, '
         'grade_hmmer_native_artifacts and grade_hmmer_api_result for HMMER. The entry reads the report with '
         "the reader for its native format, builds the tool's sheet, and runs the tool's calculator, and "
         'returns the result in one shape. It only parses and measures: it fetches nothing, submits no job, '
         'looks nothing up, calls no model and assigns no credit; everything it needs is handed in by the '
         'caller. The tool that fetched the report calls it in code right after the fetch, so grading is '
         'never a choice of the model, and the route is fixed by what the report is, never by an argument a '
         'model fills.\n'
         '\n'
         'How it works, and what varies.\n'
         "- BLAST is routed by output_format and mode. 'json2' is read by parse_blast_json, 'tabular' by "
         "parse_blast_tabular and its declared fields; any other format raises. Mode 'pairwise' gives "
         "{'sheet': the 'blast_pairwise_sheet', 'probabilities': None}; mode 'database' gives the database "
         "sheet and 'probabilities' from calculate_database_probabilities(sheet, model=model). resource "
         '(\'api\', \'hpc\', \'local\') is recorded on the result and never chooses a reader ("Resource is '
         'provenance, not parser selection: API/HPC JSON use the same native format parser"), so the same '
         'report graded from a web service, a cluster or the local machine gives the same sheet. Database '
         'inputs given to a pairwise grading are refused '
         "('database_grading_inputs_not_used_by_pairwise_comparison') rather than ignored. With "
         "_retain_correspondence True the result also carries 'correspondence', the per-alignment "
         'calculation a keeper stores beside the sheet and checks against it; every tool of the library that '
         'calls the entry asks for it.\n'
         '- The database mode takes the inputs that make a database search mean something for a function: '
         'reference_metadata (rows keyed by accession with taxid, lineage and functions), target_context '
         "(the target's own taxon) and database_profile (how often each function occurs in the searched "
         "database), built with grading/blast_database_grading_inputs, and model ({'temperature_bits', "
         "'function_priors'}, temperature 1.0 bits and equal priors when absent). The entry passes no "
         'calculation_context, so the profile is matched against the report and its request: the database '
         "name against the report's, the release against request['database_release'], the scope against "
         "request['database_scope'] (taken as 'searched_database' when the request does not say). A profile "
         'the request does not match leaves the representation adjustment unavailable, with its reasons on '
         "the sheet; without a profile the sheet says 'database_profile_not_supplied' and the probabilities "
         "carry only the unadjusted values. A caller that holds the database identity and the request's "
         'limits calls build_database_sheet with calculation_context itself.\n'
         '- HMMER native outputs are routed by program. The protein searches (phmmer, hmmscan, hmmsearch, '
         "jackhmmer, with jackhmmer's per-round checkpoints) go to the search reader, sheet and calculator; "
         'the nucleotide searches (nhmmer, nhmmscan) to theirs; hmmalign takes only the Stockholm text under '
         "the role 'stockholm', since a log or an HTML page is not an alignment. Checkpoints given to a "
         'nucleotide search or to hmmalign, and a program outside the family '
         "('hmmer_grading_program_unsupported'), raise. The result is {'sheet', 'scores'}. Every family's "
         'calculator refuses any setting passed in parameters, so the grading has no knobs. For outputs too '
         "large to hand in whole, the entry's docstring points to the families' streaming parsers, with the "
         'same sheet builders and calculators on rows the caller has associated itself.\n'
         '- A HMMER web service result is the variation where the same tool comes back in another form. '
         "grade_hmmer_api_result reads the provider's JSON (bytes, text or parsed; text that is not JSON "
         "raises 'hmmer_api_payload_invalid_json') for 'phmmer' or 'hmmscan' and grades it into the same "
         "'hmmer_search_sheet' and scores a local run's texts give, so whatever reads a HMMER sheet reads "
         "both alike. Each hit and domain keeps its position in the provider's original arrays, and "
         "api_domain_scores finds one domain's graded row again by exactly that hit index and domain index, "
         "never by a position after filtering or by HMMER's own domain numbering. It returns {} when the "
         'grading failed or no row is there, so the caller simply has no graded numbers for that domain, and '
         'raises when two rows match or the row belongs to another artifact: attaching numbers to the wrong '
         'row is worse than attaching none. HMMER_DOMAIN_METRICS names the measures of a domain row a caller '
         'copies as numbers. A designer wants this variation whenever one tool can be reached both by '
         'running it and through a service: grade both into one sheet so nothing downstream branches on '
         'where the result came from.\n'
         '\n'
         "The readers. parse_blast_json and parse_blast_tabular return the same 'blast_normalized_result' "
         "(with format 'json2' or 'tabular'), so one set of sheet builders takes either. Both keep the "
         "native document whole in 'native' (the parsed document, or the text with every row and its line, "
         'with the sha256 of what was read), so nothing graded is ever the only copy. Both refuse loudly '
         'what cannot be read without guessing: more than one query (multiple queries and iterative searches '
         'need their own explicit way of choosing, and the many-query report collection reads them with '
         "these readers' own field and row rules), an iterative search, a report whose kind conflicts with "
         "the mode asked ('blast_pairwise_database_mode_conflict'), a program the request contradicts, a "
         "query length that differs from request['query_length'], and NaN or infinity in the request or "
         'anywhere in a JSON report. A fault inside one hit, HSP or row does not refuse the report: the bad '
         'field or row is left out and named in issues with its place, and the rest is read (in a table a '
         "NaN or out-of-range number is such a fault, 'blast_tabular_number_invalid'). The request's "
         "'program' and 'query_length' are checked against the report, and its query_length fills a length "
         'the report leaves out, so a caller that knows its query passes them. The JSON reader takes JSON2 '
         "and JSON15 (both NCBI's BlastOutput2) bare or inside their ZIP (a manifest naming one member picks "
         'it; without one, exactly one member must hold a BlastOutput2), and gives each kept HSP its place '
         'in the report (hsp_source_map). The tabular reader takes its columns only from what is declared: '
         "the -outfmt field list ('std' for the twelve standard columns) or the outfmt 7 '# Fields:' line, "
         "mapped by NCBI's own label table, never an inferred order; rows before any declared columns raise "
         "'blast_tabular_fields_required', so a caller passes its exact -outfmt list or keeps the header. "
         'Rows of one subject become the HSPs of one hit. It never pairs one list with another by position: '
         'the taxids, names and accessions a merged subject lists stay as separate sets in '
         'unpaired_metadata, a taxid goes on the description only when there is exactly one and no other '
         'alias (and a name with it only when there is exactly one name), and whenever there are several '
         "taxids, several names or other aliases the issue 'blast_tabular_reference_metadata_unpaired' says "
         "so. A '# N hits found' line that differs from the rows read is named "
         "('blast_tabular_reported_row_count_mismatch'), and the count is taken from the rows. Every tool of "
         'the library that calls the entry hands it JSON; the tables read by these rules are those of the '
         'many-query report collection. A table holds no search parameters or statistics, and often no '
         'alignment strings: those stay empty or unavailable, and a sheet graded from a table without '
         "alignment strings is 'partial', with its paired counts null rather than made up. The tabular "
         "pairwise mode accepts the 'User specified sequence set (Input: ...)' database line that BLAST+ "
         '2.17.0 prints for -subject, and the database mode refuses it.\n'
         '\n'
         'What the caller does with a refusal. Every entry raises ValueError with a code for what it cannot '
         'take. Each tool that calls one turns that into a reported outcome, never a silent skip: the '
         "pairwise comparison and the profile scan tools return a failed outcome of category 'grading' with "
         "the code, the BV-BRC search returns a failure with the code (or 'grading_refused'), and the "
         'sequence homology evidence tools record the code as a grading failure and still publish the native '
         'report and its rows, so a report the grader cannot take loses its graded numbers but not its '
         'evidence.\n'
         '\n'
         "main is the BLAST file's command line (python -m function_library.grading.blast_graders): the "
         "entry's inputs as flags and JSON files, its result written as indented JSON. It never asks to "
         'retain the correspondence and no Episode tool calls it; it is for checking by hand what the grader '
         'makes of one saved report.\n'
         '\n'
         "Fixed numbers. The entries hold none. The readers' numbers are the formats' own (one-based "
         'endpoints of at least 1, frames from -3 to 3, percentages from 0 to 100, a non-negative e-value, '
         "the twelve standard columns, one query) and the model's default temperature of 1.0 bits is a "
         'setting of the probability model: none of them takes a decision from an Episode.',
 'shows': 'import json\n'
          'from function_library.grading.blast_graders import grade_blast_result\n'
          'from function_library.grading.hmmer_graders import grade_hmmer_native_artifacts\n'
          '\n'
          'hsp = {"num": 1, "bit_score": 20.0, "score": 40, "evalue": 1e-5, "identity": 9, "positive": 9, '
          '"gaps": 1,\n'
          '       "query_from": 1, "query_to": 10, "hit_from": 3, "hit_to": 11, "align_len": 10,\n'
          '       "qseq": "MKTAYIAKQR", "hseq": "MKTAY-AKQR", "midline": "MKTAY AKQR"}\n'
          'report = json.dumps({"BlastOutput2": [{"report": {"program": "blastp", "search_target": '
          '{"subjects": ["s"]},\n'
          '    "results": {"bl2seq": [{"query_id": "Q", "query_len": 12,\n'
          '        "hits": [{"num": 1, "len": 15, "description": [{"id": "S"}], "hsps": '
          '[hsp]}]}]}}}]}).encode()\n'
          'table = "Q\\tS\\t90.0\\t10\\t0\\t1\\t1\\t10\\t3\\t11\\t1e-5\\t20.0\\n"\n'
          'from_json = grade_blast_result(report, mode="pairwise", resource="api", output_format="json2")\n'
          'from_table = grade_blast_result(table, mode="pairwise", resource="hpc", output_format="tabular",\n'
          '                                fields=["std"], request={"program": "blastp", "query_length": '
          '12})\n'
          'assert from_json["sheet"]["schema"] == from_table["sheet"]["schema"] == "blast_pairwise_sheet"\n'
          'assert from_json["sheet"]["status"] == "complete" and from_table["sheet"]["status"] == "partial"\n'
          'assert from_table["sheet"]["hsps"][0]["components"]["fractions"]["query_paired_coverage"] is '
          'None\n'
          'kept = grade_blast_result(report, mode="pairwise", resource="local", output_format="json2", '
          '_retain_correspondence=True)\n'
          'assert set(kept) == {"sheet", "probabilities", "correspondence"}\n'
          'try:\n'
          '    grade_blast_result(report, mode="pairwise", resource="local", output_format="json2", '
          'model={})\n'
          '    raise AssertionError("a database input was taken by a pairwise grading")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "database_grading_inputs_not_used_by_pairwise_comparison"\n'
          '\n'
          'stockholm = ("# STOCKHOLM 1.0\\n\\nseq1         ACDEF-GHik\\n#=GR seq1 PP 99*87.65*9\\n"\n'
          '             "#=GC PP_cons 99*87.65..\\n#=GC RF      xxxxxxxx..\\n//\\n")\n'
          'inputs = {"profile": {"length": 8, "alphabet": "amino"}, "trim": False,\n'
          '          "sequences": [{"name": "seq1", "sequence": "ACDEFGHIK", "length": 9}]}\n'
          'aligned = grade_hmmer_native_artifacts(program="hmmalign", artifacts={"stockholm": stockholm},\n'
          '    artifact_refs={"stockholm": "artifact_1"}, engine_version="3.4", inputs=inputs)\n'
          'assert aligned["sheet"]["schema"] == "hmmalign_sheet" and set(aligned) == {"sheet", "scores"}\n'
          'try:\n'
          '    grade_hmmer_native_artifacts(program="blastp", artifacts={}, artifact_refs={}, '
          'engine_version="3.4", inputs=inputs)\n'
          '    raise AssertionError("a program outside the family was graded")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "hmmer_grading_program_unsupported"\n',
 'runs': 'python',
 'seen_in': (('grading/blast_graders.py',
              'grade_blast_result: the route by output_format and mode, the refusal of database inputs in a '
              'pairwise grading, the correspondence returned when asked; main, the command line for checking '
              'one saved report by hand'),
             ('grading/blast_grading_inputs.py',
              'parse_blast_json (JSON2/JSON15, bare or zipped, hsp_source_map) and parse_blast_tabular '
              '(columns only as declared, sets never paired by position, statistics left empty): one '
              'normalized result, the native document kept whole, whole-report refusals and per-field '
              'issues'),
             ('grading/hmmer_graders.py',
              'grade_hmmer_native_artifacts routes by program; grade_hmmer_api_result grades a web service '
              'page into the same search sheet; api_domain_scores joins one domain by its original array '
              'positions and refuses an ambiguous join'),
             ('grading/sequence_homology_evidence_blast_pairwise_grader.py',
              'the pairwise sheet builders the BLAST entry calls (build_pairwise_sheet, '
              'build_pairwise_artifacts)'),
             ('grading/sequence_homology_evidence_blast_database_grader.py',
              'the database sheet and calculate_database_probabilities the BLAST entry calls in database '
              'mode'),
             ('grading/blast_database_grading_inputs.py',
              "target_context, database_identity and database_profile: the database mode's inputs, built by "
              'the caller'),
             ('readers/hmmer_search_inputs.py',
              'the protein search reader and sheet the HMMER entries call for text outputs and for a web '
              'service page alike'),
             ('readers/nhmmer_inputs.py',
              'the nucleotide search reader and sheet the HMMER entry routes nhmmer and nhmmscan to'),
             ('readers/hmmalign_inputs.py',
              'the Stockholm reader and sheet the HMMER entry routes hmmalign to'),
             ('grading/hmmer_search_grader.py', 'the protein search calculator; it refuses every setting'),
             ('grading/nhmmer_grader.py', 'the nucleotide search calculator; it refuses every setting'),
             ('grading/hmmalign_grader.py', 'the alignment calculator; it refuses every setting'),
             ('tools/pairwise_blast_comparison.py',
              "_graded: the entry called in code right after the fetch, 'pairwise'/'local', correspondence "
              "retained; a refusal becomes a failed outcome of category 'grading'"),
             ('tools/bvbrc_blast_search.py',
              "_grading: 'database'/'api', graded once without metadata to order the hits and again with the "
              'fetched metadata rows; a refusal becomes a reported failure'),
             ('tools/sequence_homology_evidence_tools.py',
              '_grade_supplied_result wraps the BLAST entry and _hmmer_grading (which states the page and '
              'whether the hit list is whole); a refusal is recorded as a grading failure while the native '
              'rows are still published; _publish_hmmer_domain joins each domain with api_domain_scores and '
              'adds the metrics of HMMER_DOMAIN_METRICS that are numbers; one the grading left unavailable '
              'is absent from the observation'),
             ('tools/hmmer_profile_scan.py',
              "grade_hmmer_native_artifacts on the scan's three texts in the unit that ran the scan; a "
              "refusal is a failed outcome of category 'grading'"),
             ('jobs/native_hmmer_result_*.py',
              'the native HMMER result job grades its captured outputs through the same entry'),
             ('literature/literature_pairwise_grading.py',
              'graded_report reads one local pairwise report with parse_blast_json and builds the same '
              'pairwise grading and correspondence the entry returns, inline'),
             ('tools/blast_report_collection.py',
              'the reading of many-query report collections, which the single-query readers refuse, done '
              "with the readers' own field and row rules"),
             ('grading/scoring.py',
              'route_native_grading: the reading side of the same idea, the scoring reader chosen by the '
              "sheet's schema")),
 'leads_to': (('grading/lessons/blast_grading_inputs/parse_blast_json/a_search_that_found_nothing_is_a_finding_kept_apart_from_a_report_that_says_nothing.py',
               'what these readers and sheets do with a search that came back empty, and with a report that '
               'did not say'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/build_database_sheet/one_database_search_graded_into_a_sheet_each_reference_once_and_what_the_list_cannot_show.py',
               'what the database mode builds from the report and the inputs only the caller knows, and what '
               'the database profile must match to be used'),
              ('readers/lessons/hmmer_search_inputs/build_hmmer_search_sheet/from_the_program_s_text_to_scores_each_stage_does_one_kind_of_work.py',
               "the three stages behind the HMMER entry, from the program's text to a sheet to scores, and "
               'what each stage does and does not do'),
              ('grading/lessons/gene_context_evidence_tool_grading_artifacts/retain_tool_grading/a_tools_whole_grading_kept_beside_its_output_and_read_back_by_source.py',
               "how the grading this entry returns is kept beside the tool's native output, and why an "
               "alignment's grading must come with its correspondence"),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the pathway this entry is one step of: why grading runs by code on the go that brought the '
               'result, never by a choice of the model'))}
