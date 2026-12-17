LESSON = {'topic': 'Checking what an outside program did from its saved sheet alone: the sheet is tested for its own '
          'shape and keys, the files and the program are bound by recorded digests, each thing the program '
          'made is worked out again, and every agreement with what the program printed or wrote is a check '
          'of its own that may pass, fail, be unknown or not apply',
 'use_when': 'an outside program was run once and what it read, wrote and printed is saved as one sheet, and '
             'a later step needs numbers about that run (counts, fractions, which columns were masked, how '
             'positions map) together with proof that the saved parts belong together and agree with the '
             "program's own printed summary, without running the program again and without a model's reading",
 'files': ('task.py',),
 'says': "The point: the program's printed summary and written files are evidence to be recalculated "
         'against, never the source of the numbers. calculate_hmmer_alignment_preparation_components(sheet, '
         'parameters=None) takes the saved sheet of one run of a model builder or of a masking and mapping '
         "program and gives back a document of one schema: 'rows' (one for each thing the run made), "
         "'checks' and 'issues', with the 'parameters' used. It opens no file, runs nothing and scores "
         'nothing; the same sheet and parameters always give the same document. A number the program printed '
         'and the number worked out again are two components, never one, and each agreement between them is '
         'a separate check, so one fault does not hide the others.\n'
         '\n'
         "A check is 'unknown' when a part it compares is missing or could not be read, 'not_applicable' "
         "when the comparison means nothing for this run, and 'pass' or 'fail' when the comparison was made. "
         'So a fault and a part that was not shown are not the same entry, and an Episode that reads the '
         'document can tell what was shown wrong from what was not shown. A few checks count a part that is '
         "there but unreadable as a fault of the run and fail: 'summary_counts' when the printed summary "
         "line was not read as valid, 'model_map' when the model says it has a map and the map could not be "
         "read, 'output_geometry' when the output alignment is not valid, and the model calculation's "
         "'match_population_complete' when the model record is not whole. Checks, issues and component "
         'states come from closed lists (CHECK_CODES, ISSUE_CODES, COMPONENT_STATES) that the code asserts '
         'on: a code outside them is an error of the code, not a value a sheet can bring. The model '
         'calculation it calls is built the same way (its own closed lists and the same four check states).\n'
         '\n'
         'The path, in order.\n'
         '(1) Parameters first. A parameter that is not one of the known ones, or a tolerance that is '
         "negative or not finite, fails 'parameter_valid' with the issue 'parameter_invalid', and the "
         "calculation goes on: each comparison that needed it comes out 'unknown'.\n"
         "(2) The sheet's shape (_saved_sheet_shape). It reads only the saved sheet, opens no file and "
         'follows no reference. It requires the schema and the six list fields; an operation of exactly four '
         'fields whose program is known and whose mode belongs to that program; file occurrences valid and '
         "never repeated; every record key unique and made of what it names ('<occurrence "
         "id>#<kind>/<ordinal>'), its locator naming its own file, its direction agreeing with the file's "
         "unless the reader recorded a role mismatch; alignment rows keyed '<record key>/sequence/<index>' "
         'and as wide as stated when they claim valid geometry; a saved map context only on the first input '
         "alignment of a run of the masking and mapping program; the model extraction's file one of the "
         "sheet's own; every native row with exactly the fields of its kind; and every association naming "
         "records of the right kind. The last test is the reader's own saved_alignment_decoding_valid. After "
         'it, _build and _mask index records by key and follow associations by the keys they name without '
         "testing them again, and a sheet that fails is refused whole: the one issue 'sheet_invalid', no "
         'rows, and which fault it was is not kept. The model calculation inside works the other way: each '
         'model record is calculated on its own, so a record that is not what it says is passed over with '
         "'record_invalid' and the others are still calculated.\n"
         "(3) Binding by recorded digests. One 'artifact_binding' check for each saved file fails, with "
         "'source_binding_invalid' naming the file, when the reader recorded that its size, digest or role "
         'did not match. For the masking program the build of the executable is bound too, by '
         "resolve_alimask_map_context: the binding is 'retained_executable_profile' only when the actual, "
         'the expected and the retained digests are all equal. When they are not, the binding is '
         "'unavailable', the profile and the sampler's configuration are None, and the context is still "
         'returned and valid: a run of another build is a recorded fact, and the step that needs the '
         "program's own configuration then says 'map_context_unavailable' instead of guessing. The function "
         "looks only at the bundle's records, never at the installed executable, and never puts the expected "
         "digest where the actual one is unknown. It refuses with ValueError('map_context_invalid') an "
         'operation that is not this program at version 3.4, a software record whose declared engine version '
         "is not the operation's, a malformed software record, source occurrence or option list, a '--seed' "
         "given twice, without a value or not one plain whole number, and a context the readers' validity "
         'check refuses (among its tests: a seed typed on the command line must equal the one the program '
         "ran with). Three seeds are kept apart: 'requested_cli_seed' as typed on the command line (None "
         "when absent), 'resolved_cli_seed' the setting the program ran with (42 when absent), and the "
         "sampler's own seed inside the configuration. A saved context is checked again on the masking path "
         'against the file and the operation, and a context that fails empties the reconstruction as '
         "'map_context_invalid'.\n"
         '(4) The program picks the path: the model builder goes to _build, the masking program to _mask.\n'
         '\n'
         "The model builder (_build), one row for each association of relation 'build' (source alignment, "
         "model, printed summary line and, if saved, the re-saved alignment). Components: the input's "
         'sequence and column counts and RF consensus count; the same counts of the re-saved alignment; from '
         'the model calculation, the declared length, the effective sequence count and the mean match '
         'entropy and relative entropy; the model length over the input width and the effective over the '
         "input sequences; and the program's printed relative entropy per position when its summary line was "
         "read as valid. Checks: 'association' (pass when the reader validated the join, fail when it "
         "conflicts); 'source_geometry'; 'alphabet' (when the input carries its decoding facts, the alphabet "
         "is taken from them and must agree with the model's; otherwise it is taken from the model, or from "
         "the alphabet flag when there is no model); 'sequence_membership' and 'sequence_content' between "
         "source and re-saved alignment; 'model_map' (pass when the model's map of match states to source "
         'columns could be read, one column for each match state, strictly increasing and inside the width; '
         'fail when the model is flagged as having one and it could not, not applicable with no flag); '
         "'rf_model_length' (with '--hand', except for a single-sequence matrix build, the model's map must "
         "be exactly the columns the RF line marks; unknown, with 'rf_missing', when the source has no RF "
         "line); 'source_checksum' (the checksum of the source rows, recomputed in the alphabet that "
         'applies, equals the one stored in the model; not applicable for a single-sequence matrix build '
         'when no comparison is made); and, made only when the summary, the model and the source are all '
         'there (with any of them absent these three checks are not made at all, not reported unknown), '
         "'summary_counts' (the printed sequence count, alignment length and model length equal the source's "
         "and the model's), 'summary_eff_nseq' and 'summary_relative_entropy' (the recalculated value is "
         'within the tolerance of the printed one, because the program prints rounded numbers; the '
         'difference and the tolerance are kept). With the default parameters no background is supplied, so '
         "the mean relative entropy is 'missing' and 'summary_relative_entropy' is 'unknown': to check that "
         'printed number a caller supplies the background the program used. A run that asked for a re-saved '
         "alignment ('-O') and lacks the source or the re-saved record gets the issue 'resaved_unavailable', "
         'except for a single-sequence matrix build. Every source column also gets its symbol counts with '
         "the denominator and the population ('all_source_sequence_rows'), and coordinates are kept as data, "
         'one-based and inclusive: model to source columns, model to re-saved columns (the non-gap columns '
         'of the re-saved RF line), and the residue correspondence below.\n'
         '\n'
         'The masking and mapping program (_mask). The program processes only the first alignment of its '
         "input, so the row is of that one; 'input_population_processed' passes only when the input held "
         'exactly one alignment, and is unknown when the count or the output is not there. The mode makes '
         "the row a 'mask' or a 'mapping' row. The map from model positions to columns is rebuilt by "
         'reconstruct_alimask_model_map for every mode but masking by columns, which needs none. Each '
         "requested range is checked against its bound (the map's length for ranges in model positions, the "
         "width for ranges in columns): one that did not parse is 'range_invalid', one beyond the bound "
         "'range_out_of_bounds', and either, or no request at all, fails 'requested_ranges'; more than 100 "
         "ranges fails 'range_capacity', which keeps the capacity and the actual number, and fails "
         "'requested_ranges' too. Masking: the expected mask is the union of the requested spans in columns, "
         "plus the input's own mask when the run appends ('--appendmask'), compared as a set with the "
         "output's MM line ('mask_annotation'). An input without an MM line is an empty mask, an output "
         "without one is unknown, and an MM line of other symbols than 'm' and '.' or of the wrong width is "
         'incompatible. The input, actual, newly masked, removed and retained counts are kept, and the '
         "masked fraction is over the input's real width. The output alignment is compared with the input "
         "for width, membership, content, geometry, whether any symbol changed ('output_symbol_changes', so "
         "the program's case and gap changes stay visible) and whether the rebuilt fragment-marked rows "
         "equal the output's rows ('fragment_marking'). Mapping: _verify_mapping works out what the program "
         'should have printed for each request from the rebuilt map and compares it with each printed line '
         'as (returned start, returned end, target start, target end, state): for a request in model '
         "positions, (start, end, the map's column at start, the map's column at end, 'mapped'); for a "
         'request in columns, (the first and the last matched column inside it, their model positions, '
         "'mapped'), or (start, end, nothing, nothing, 'no_map') when no matched column falls inside it. The "
         'check is unknown when the map could not be rebuilt. A request in columns that starts after the '
         "last matched column gets the issue 'unsafe_native_range' and fails the check whatever was printed, "
         'because there the native code overruns memory and its output has no validated result; the same '
         'rebuilt map is used before a run to refuse such a request.\n'
         '\n'
         'Following residues (_coordinate_correspondence), used by both paths. Both alignments must be valid '
         'and, when the source carries its decoding facts, the output must record the same source (id, '
         'digest, alphabet and the basis of the alphabet), else everything is unknown. Membership passes '
         'only when the (name, occurrence) lists are identical and in order; if not, '
         "'sequence_membership_mismatch' and nothing more is compared. Each sequence's residues are put in "
         "one form (_digitize: capitals; for DNA and RNA X to N, I to A, and T or U to the alphabet's "
         "letter; '-', '.', '_' to '-') and compared. When equal, the n-th residue of the source is paired "
         'with the n-th of the output, as (residue ordinal, source column, output column); when not, the '
         "content fails with 'sequence_content_mismatch'. Pairing by residue ordinal and not by column is "
         'the point: the program may move residues to other columns and the pairing still holds, so a source '
         "column may go to several output columns ('unique', 'multiple', 'no_residue_correspondence').\n"
         '\n'
         "The model's own numbers come from calculate_hmmer_model_components, called with the background and "
         "the probability tolerance of the parameters: its issues become 'model_components_issue' with the "
         "issue kept as the cause, its checks are forwarded as 'model_components', and each record's row is "
         'kept whole.\n'
         '\n'
         "Fixed numbers. 'eff_nseq' within 0.005001 and 're_per_position' within 0.0006 are the tolerances "
         'of the comparison with the printed summary line, which holds rounded values; '
         "'probability_tolerance' 1e-4 is passed to the model calculation; 'background' is None unless "
         "supplied; at most 100 requested ranges are accepted, the program's own number of range slots; 42 "
         "is the command-line seed taken when '--seed' is absent. All are settings of automatic checking "
         'code, and no decision of an Episode turns on them.',
 'shows': 'from function_library.calculations.hmmer_alignment_preparation_calculations import (\n'
          '    calculate_hmmer_alignment_preparation_components as calculate, resolve_alimask_map_context, '
          'SCHEMA, CHECK_CODES)\n'
          'from function_library.readers.hmmer_alignment_preparation_data import '
          'ALIMASK_PROFILE_EXECUTABLE_SHA256 as RETAINED\n'
          '\n'
          'done = calculate({})\n'
          'assert done["schema"] == SCHEMA and done["rows"] == []\n'
          'assert [item["code"] for item in done["issues"]] == ["sheet_invalid"]\n'
          'bad = calculate({}, parameters={"probability_tolerance": -1})\n'
          'assert {item["code"] for item in bad["issues"]} == {"parameter_invalid", "sheet_invalid"}\n'
          'assert all(check["code"] in CHECK_CODES for check in bad["checks"])\n'
          '\n'
          'occurrence = {"occurrence_id": "in0", "direction": "input", "role": "alignment", "ordinal": 0, '
          '"artifact_ref": "a",\n'
          '              "sha256": "a" * 64, "size_bytes": 10, "completeness": "complete"}\n'
          'operation = {"program": "alimask", "engine_version": "3.4", "settings": {}}\n'
          '\n'
          'def software(actual):\n'
          '    return {"executable": "alimask", "expected_sha256": RETAINED, "actual_sha256": actual, '
          '"declared_engine_version": "3.4"}\n'
          '\n'
          'bound = resolve_alimask_map_context(operation=operation, software=software(RETAINED), '
          'source_occurrence=occurrence, requested_options=[])\n'
          'assert bound["binding"] == "retained_executable_profile" and bound["resolved_cli_seed"] == 42 and '
          'bound["requested_cli_seed"] is None\n'
          'other = resolve_alimask_map_context(operation=operation, software=software("b" * 64), '
          'source_occurrence=occurrence, requested_options=[])\n'
          'assert other["binding"] == "unavailable" and other["profile"] is None and '
          'other["effective_pb_config"] is None\n'
          'try:\n'
          '    resolve_alimask_map_context(operation=operation, software=software(RETAINED), '
          'source_occurrence=occurrence, requested_options=["--seed", "x"])\n'
          'except ValueError as error:\n'
          '    assert str(error) == "map_context_invalid"\n',
 'runs': 'python',
 'seen_in': (('calculations/hmmer_alignment_preparation_calculations.py',
              'calculate_hmmer_alignment_preparation_components walks the path: parameters, '
              "_saved_sheet_shape, 'artifact_binding', then _build or _mask; resolve_alimask_map_context "
              'binds the executable by its digests; _verify_mapping and _coordinate_correspondence are the '
              'comparisons of the mapping and of the residues'),
             ('calculations/hmmer_model_calculations.py',
              "calculate_hmmer_model_components gives the model's lengths, effective sequences and entropies "
              "to the builder's path, with the background and tolerance of the parameters; it refuses one "
              'record at a time where the sheet is refused whole'),
             ('calculations/hmmer_alignment_tree_weights.py',
              "reached through the rebuilt map of the masking path, when the run's weighting is the tree or "
              'the cluster setting'),
             ('calculations/hmmer_alignment_pb_sampling.py',
              'reached through the rebuilt map of the masking path, only above 50000 rows and only with a '
              'context bound to the retained executable'),
             ('readers/hmmer_alignment_preparation_data.py',
              'populate_hmmer_alignment_preparation_sheet makes the sheet; SCHEMA, MODES, ROW_FIELDS, '
              '_model_map, ALIMASK_PROFILE_EXECUTABLE_SHA256, _PB_CONFIG and alimask_map_context_valid are '
              'what the shape test, the binding and the context check rely on'),
             ('readers/hmmer_alignment_input_validation.py',
              "saved_alignment_decoding_valid, the last test of the sheet's shape, and the decoding facts "
              'the residue correspondence requires the output to repeat'),
             ('readers/hmmalign_inputs.py',
              "stockholm_digital_checksum recomputes the program's own checksum of the source rows for "
              "'source_checksum'"),
             ('readers/hmmer_model_data.py',
              'extract_hmmer_models makes the model extraction the sheet carries'),
             ('tools/native_hmmer_preparation_driver.py',
              '_alimask_preflight_shared resolves the context from the bundle and rebuilds the map before '
              'the program runs, to refuse a request it would handle unsafely')),
 'leads_to': (('readers/lessons/hmmer_alignment_preparation_data/populate_hmmer_alignment_preparation_sheet/one_run_of_a_program_is_read_into_one_sheet_where_every_fault_is_a_coded_issue_and_every_join_says_how_sure_it_is.py',
               "how the one sheet this recalculates is read from the run's bytes, every fault a coded issue "
               'and every join saying how sure it is'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/reconstruct_alimask_model_map/a_program_s_choice_at_a_threshold_is_rebuilt_in_its_own_steps_order_and_width_and_its_random_sample_from_its_own_generator_and_seed.py',
               "how the map of model positions the masking path compares against is rebuilt in the program's "
               'own steps, arithmetic and random sample'),
              ('calculations/lessons/hmmer_model_calculations/calculate_hmmer_model_components/a_model_s_numbers_are_worked_out_from_saved_cells_a_number_made_of_others_takes_the_worst_state_of_its_parts_and_a_reference_the_data_lacks_is_supplied_never_assumed.py',
               "how the model's lengths, effective sequences and entropies are worked out, and why a mean or "
               'a relative entropy may come back empty'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/a_fraction_is_over_the_real_width_or_count_and_says_why_it_is_empty_in_six_states.py',
               'the components and ratios every row is made of, with their six states and what each fraction '
               'is over'))}
