LESSON = {'topic': 'A value read or worked out from a source carries whether it is there, why it is not, its unit and '
          'where it came from, and the form holds those parts to agree; the members differ in where the '
          'reason lives, how a unit is established and how far the origin is traced',
 'use_when': 'designing the record of numbers or fields read from an outside program, file or service, '
             'worked out from them, or supplied by an Episode, where a later decision must tell a real zero '
             'from a number that could not be made, a reported number from a parsed, derived or supplied '
             'one, and a number whose unit or meaning is established from one whose meaning is only assumed; '
             'keeping a value beside the source text it was read from; accepting a supplied number only with '
             'the evidence it came from',
 'files': ('task.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'with': ('VectorCell', 'MatrixCell'),
 'says': 'The point. A number kept from a source, or worked out from one, is never a bare value. Beside it '
         'the record says whether it is there (a state), why it is not when it is not (a reason), what it is '
         'measured in and on what ground that unit is known, and where it came from (a kind of origin, and '
         'the place in the bytes or records it was read from). The form refuses a record whose parts '
         'disagree: the value is null exactly when the state says it is not there, and then the reason is '
         'given. NumberCell shows it plainest: value, state (present, missing, not_applicable, invalid, '
         'unavailable), reason (null, or a word of a closed list such as not_requested, not_supplied, '
         'zero_denominator, mode_not_applicable, no_coordinate_residue, calculation_not_performed, or an '
         'issue code), unit (count, residue, pair, fraction, angstrom, angstrom_squared, dimensionless, '
         'native_alignment_score, native_b_column, score_0_100, unknown) and origin (observed, '
         'native_predicted, fitted, derived, supplied); a cell is present exactly when its value is not null '
         'and exactly when its reason is null, and a present count, residue or pair is an integer of at '
         'least 0. VectorCell and MatrixCell are the same cell for a 3-vector and a 3 by 3 matrix.\n'
         '\n'
         "When to use it. Where the receiver of the values acts on them and a value's absence or "
         'approximation has more than one cause that its decision must tell apart: a count that is only what '
         'a provider reported is not an exact count, a value with an unknown unit cannot be compared with '
         "one that has a unit, and 'nothing was masked' (a count of 0) is not 'this could not be measured'. "
         'Because the shapes are closed and every part is required, the producer has to say each of these '
         'things each time, and the decider sees what kind of absence or approximation a value stands on. It '
         'is more to carry than a table of values; when the source is certain, small and unit-free, a plain '
         'closed record is enough, and where absence has only one cause a null alone says it (see the '
         'supplied numbers below).\n'
         '\n'
         'What holds across the members, wherever it applies. A zero is a value, never the stand-in for a '
         "missing one, and a zero kept must be the source's zero: the tree record refuses a nonzero number "
         'text that underflows to zero (1e-999) as a value, and the reader of fetched values marks such a '
         'number unrepresentable. A value worked out from inputs is null with its reason when an input is '
         "missing or a denominator is zero (the masked fraction; NumberCell's zero_denominator and "
         "not_supplied; a fetched fraction's fraction_unavailable_reason; the reader of supplied MinHash "
         'numbers requires a recomputed distance to be null whenever the k-mer length was not supplied). A '
         "unit or meaning that is not established is written as not known ('unknown', 'native_unknown', "
         "'unspecified', or no unit) and is never filled with the usual one (where the measure itself fixes "
         'the unit, as in masking and fluorescence, the form checks it instead; see 4). And no form here '
         'fetches, reruns or authenticates anything: references, digests and pointers are checked for their '
         'shape and for agreeing with each other; the MinHash module leaves custody to the host, and the '
         'phylogeny results module leaves programs, files and sources to their native owner to '
         'authenticate.\n'
         '\n'
         'The variations, and when a designer wants each.\n'
         '1. Where the reason lives. A closed list, where code or a model will act on the cause: '
         "NumberCell's Reason; the fetched NumericCell's UnavailableReason (native_field_absent, "
         'native_null, not_selected, unrepresentable_numeric_value, unknown_units, unknown_denominator, '
         "inexact_population and others); a program's report of one setting (effect unknown needs no value "
         'and one of native_field_absent, native_field_invalid, ambiguous_population; an ignored setting has '
         'no value, an effective one has one); the facts of an evidence axis (a metric whose binding is not '
         'a recorded measurement is unavailable as native_extractor_unbound, one bound but not found as '
         'native_measurement_not_present). An open machine word: the masking Count and Fraction check '
         'missing_reason only as a lowercase machine word. No reason field and the source text kept instead: '
         "a tree's null branch length keeps its token, so the reader sees exactly what could not be read. "
         'Reasons as issue rows: a fluorescence result cell is present, qualified or unavailable; a '
         "qualified cell holds a value as a present one does and makes the projection it is in 'partial'; "
         'what explains a qualified or unavailable cell stands in its issues list, which the form does not '
         'require to be filled. A null alone: a number an Episode supplied or did not, whose absence has one '
         'cause.\n'
         "2. Where the agreement is checked. In the form for most, and NumberCell's rule runs over every "
         'nested object with the five keys, wherever the cell sits, and again in the reader of selected '
         'fragments, since a fragment need not carry the record that holds it. The fetched-value schema '
         "checks shape only (a 'reported' cell with a null value passes it): its module puts relationship "
         'validation with the reader, join or projection that owns that meaning, and the reader that builds '
         'each cell sets value, status, reason and origin together. Take that split when one generic schema '
         'serves many shapes and what their parts mean together belongs to the one reader, join or '
         'projection that builds each of them.\n'
         '3. The source text beside the number, where the parse itself can be wrong or lossy and later steps '
         'read the saved record without reopening the file. The tree record keeps branch_length beside '
         'branch_length_token, recomputes the number from the token and refuses a disagreement, a number '
         'with no token, and a readable token with a null number, each with its own code. The fetched cell '
         "keeps the number's original text (number_lexeme) beside the parsed value. The protein structure "
         "NativeNumber keeps a token with its lexeme, syntax, lexical state and byte span, so an mmCIF '?' "
         "(unknown), an mmCIF '.' (not applicable) and a blank PDB field stay apart; the number is missing "
         'exactly when the token holds no value, and an embedded standard uncertainty sits only on a present '
         "number and is never negative. A known setting of a program's report must name the occurrence, the "
         'line number and the native lexeme it was read from.\n'
         '4. How a unit or meaning is established. Fixed by the measure and checked against the record, '
         "where the measure has only one: masking positions are counted in the record's nt or aa and "
         "interval counts in intervals; a fluorescence count is in 'events', a fraction 'dimensionless' in 0 "
         "to 1 or 'percent' in 0 to 100, a control difference 'dimensionless' or 'percentage_points', and, "
         "when the sheet's indexes are given, an intensity is in its channel's unit and a native comparison "
         "in its report's. From the field's definition, or supplied, or unknown: the fetched cell's "
         'unit_basis, beside a unit_code that may be null. By a declaration with its evidence, where the '
         "same column means different things depending on who made it: a structure's B column is atomic "
         'displacement or a declared predicted-confidence score only by a semantics declaration that names '
         'the file, block, model and chain, the producer (with its version when known) and the evidence '
         'artifact (with the byte span when known); a selection whose B column is declared must point to '
         "that declaration, and an undeclared one is 'unspecified'; a metric declared a predicted-confidence "
         "score must be in score_0_100 and a pairwise error in angstrom. By the program's own report: a "
         'branch support number is an ultrafast bootstrap percent only when the support trace is resolved, '
         'which needs a complete report naming that model, that analysis and that support line, a completed '
         'run and both output trees captured and parsed complete; otherwise method and scale are '
         'native_unknown with at least one reason code, and the sheet refuses a support observation under '
         'it. By a single declared unit: an evidence axis fact carries the declared unit only when the entry '
         'declares exactly one, and none otherwise, since the code will not choose.\n'
         '5. How exact it is and over what. A fetched count says exact, provider_reported, inexact or '
         'unknown, whether it is available and why not, and a page says whether it is complete and covers '
         "the whole population, a subset or an unknown share. A fluorescence cell repeats its request's "
         'gate, domain and channel, with the denominator its kind calls for, and says whether it covers the '
         'whole, a confirmed part, an incomplete part or nothing. A phylogeny quantity names its method and '
         'the population it is over (population_ref), and the result form holds it to the population of the '
         'record it sits in. Use it where a count may be an estimate or cover only part of what was asked.\n'
         "6. How far the origin is traced. An origin word (NumberCell's five; the fetched cell's "
         'native_reported, derived_from_native_text, unavailable, with its native path). A place: a tree '
         "node's byte, line or XML location, nested inside its tree's; a fluorescence cell's operands, "
         "pointers written root:path that must resolve when the roots are given; an evidence axis fact's "
         'observation, measurement index, native field, source record, subjects, dependencies and method '
         '(provider, recorded source version, request record), read only from observations among the records '
         'the Episode received, refusing any other. A supplied number traced to its evidence: each MinHash '
         'input record (k-mer length, query length, reference length, alphabet size, each a positive integer '
         'or null) has exactly one evidence entry (field, source reference, artifact reference, JSON '
         "pointer) for each non-null number and none for a null, and must name the request's query mode and "
         'operand; the publication envelope repeats each supplied number as a binding that is checked '
         "against its record. Use this where a calculation needs inputs that the source's own result does "
         'not carry.\n'
         "7. What a number does not establish is said beside it: the structure record's Qualification list "
         '(a native zero B is not proof of a measured uncertainty, B-column meaning unspecified, confidence '
         'not supplied, uncertainty not used as a weight, a predicted score is not the probability of a '
         'function, a threshold is descriptive, a declared correspondence is not proof of homology); MinHash '
         "provenance's native_parameter_equivalence, which must be 'unestablished'; a fluorescence cell's "
         "'qualified' state with the issues that explain it; an axis fact's source metadata, which keeps its "
         'recorded meaning and claims no database or software release.\n'
         '8. How a refusal is named. The tree record and the masking forms give each broken rule its own '
         'code; a NumberCell that disagrees is refused as invalid_schema; the MinHash envelope raises '
         'minhash_publication_inputs_conflict whatever disagreed, except a record tied to another query, '
         'which raises minhash_metadata_query_conflict; a fluorescence cell is refused with the one code its '
         'caller passes, whatever part was wrong. Where an Episode is to correct a record from the refusal, '
         'give each rule its own code.\n'
         '\n'
         "Fixed numbers. The vocabularies (states, reasons, units, origins, qualifications) are the forms' "
         'own words. The ranges 0 to 1 and 0 to 100, the integer and at-least-0 rules for counts and the '
         'at-least-1 rule for a supplied MinHash number are what the measures mean. The hex lengths of '
         'references and digests are the shapes of identifiers. The model, replicate count and texts a '
         'resolved support trace must show are those of the one analysis the record is for. No decision of '
         'an Episode turns on any of them.',
 'shows': 'from function_library.forms.sequence_homology_evidence_sequence_masking_contracts import '
          'validate_sequence_masking_record\n'
          'from function_library.forms.sequence_homology_evidence_blast_preparation_contracts import '
          'validate_parameter_observation\n'
          'from function_library.forms.bvbrc_data_schema import validate\n'
          '\n'
          '# A count has its number or says why it has none; a zero is a number.\n'
          "validate_sequence_masking_record('Count', {'value': 0, 'unit': 'nt', 'missing_reason': None})\n"
          "validate_sequence_masking_record('Count', {'value': None, 'unit': 'nt', 'missing_reason': "
          "'input_length_unavailable'})\n"
          'try:\n'
          "    validate_sequence_masking_record('Count', {'value': None, 'unit': 'nt', 'missing_reason': "
          'None})\n'
          'except Exception as error:\n'
          '    print(error)\n'
          '\n'
          '# A setting the program reported ignored carries where it was read and no value.\n'
          "seen = {'parameter': 'nmer', 'scope_key': 'doc1', 'value': None, 'effect': 'ignored', "
          "'occurrence_id': 'doc1',\n"
          "        'line_number': 3, 'native_lexeme': 'ignored', 'missing_reason': None}\n"
          'validate_parameter_observation(seen)\n'
          "seen['value'] = 12\n"
          'try:\n'
          '    validate_parameter_observation(seen)\n'
          'except Exception as error:\n'
          '    print(error)\n'
          '\n'
          '# The fetched-value schema checks shape only: the reader that builds cells keeps value and status '
          'in agreement.\n'
          "cell = {'cell_key': 'c0', 'field': 'genome_length', 'native_path': '/0/genome_length', 'value': "
          'None,\n'
          "        'status': 'reported', 'reason': None, 'quantity_kind': 'length', 'unit_code': None,\n"
          "        'unit_basis': 'unknown', 'unit_cell_keys': [], 'denominator_value': None, "
          "'denominator_basis': 'unknown',\n"
          "        'origin': 'native_reported', 'uncertainty_cell_keys': [], 'issue_codes': []}\n"
          "print(validate('NumericCell', cell) == cell)\n",
 'runs': 'python',
 'seen_in': (('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'the plainest member: NumberCell, VectorCell and MatrixCell, and _relations, whose branch for '
              'the five keys holds state, value and reason together and counts to integers; CountComponents, '
              'CoverageComponents and FitResult are built of these cells; NativeToken and NativeNumber keep '
              "the source token beside the number; MetadataDocument's SemanticsDeclaration and "
              'MetricUnitDeclaration declare what a B column or a quality metric means with the evidence '
              "artifact and byte span, and validate_structure_metadata keeps each atom's occupancy, native "
              'B, B in square angstroms, confidence and uncertainties as separate cells and keeps rows it '
              'could not join in unjoined_rows with their reason; Qualification says what the numbers do not '
              'mean'),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              'the same code for structural homology evidence'),
             ('readers/protein_structure_result_views.py',
              '_shared_relations repeats the cell rule on selected fragments, since a fragment need not '
              'carry the record that holds it'),
             ('forms/bvbrc_data_schema.py',
              'NativeCell (presence, shape, status, schema match, atoms with number_lexeme), NumericCell '
              '(status, reason, unit_code and unit_basis, denominator and its basis, origin, uncertainty '
              'cells), Count (exactness, availability, reason), and the join statuses and Issue rows with '
              'their phase and native path; the schema checks shape only and its module leaves relationships '
              'to the reader'),
             ('readers/bvbrc_data_readers.py',
              '_numeric_cell sets value, status, reason and origin together, and marks a nonzero text that '
              'would read as zero unrepresentable'),
             ('readers/bvbrc_data_molecular.py',
              '_atom_check rechecks each kept number against its number_lexeme, and allows a null number '
              'only for a lexeme that is not finite or underflows from a nonzero; a metadata value that '
              'differs between sources is kept with the status conflict and the reason conflicting_metadata'),
             ('readers/bvbrc_data_feature_sequences.py',
              'a join is a status with a reason, and whether the md5 and the length agree is left null when '
              'it cannot be decided'),
             ('calculations/bvbrc_data_calculators.py',
              '_denominator_reason: a share of a category gets a value only over an exact count of the same '
              'population, else it names why not (inexact_population, empty_population, unknown_denominator, '
              'population_conflict and others)'),
             ('forms/bvbrc_minhash_contracts.py',
              '_pair_metadata: each non-null supplied number has exactly one evidence entry and a null none, '
              "and provenance says native_parameter_equivalence 'unestablished'; _query_associations ties "
              "records to the request's query. validate_minhash_publication_inputs checks the envelope "
              "without reading any source: the selector is not empty; the envelope's selector and records "
              "equal those given, type for type; one binding per supplied number, keyed by the record's "
              'position in the list (not its row_index), repeating its value, source reference, artifact '
              "reference and record path, the artifact reference being 'artifact_' and its own sha256; a "
              'native_result selector has no saved result, a saved_sheet one a saved result whose sheet '
              "request is rebuilt from the request's mode and operands, whose search metadata is all null "
              'and whose row lists are as long as each other; order and duplicate records are kept; one '
              'error code for every failure but a record tied to another query '
              '(minhash_metadata_query_conflict)'),
             ('readers/gene_context_evidence_bvbrc_minhash_views.py',
              '_validate_grading checks the envelope only when a grading record carries publication_inputs, '
              'and without them the selector must be {} and the rows get no supplied numbers; '
              '_metadata_associations joins supplied records to native rows and keeps the unmatched as '
              'diagnostics; _validate_calculation_availability holds a recomputed distance present exactly '
              'when the hash counts are there, the k-mer length was supplied and the numeric range did not '
              'fail'),
             ('readers/sequence_homology_evidence_bvbrc_minhash_views.py',
              'the same reader for sequence homology evidence'),
             ('forms/fluorescence_event_contracts.py',
              '_cell: a result cell holds the request it answers (one of five kinds, each naming only its '
              "own identities; given the sheet's indexes, every key it names must be in the sheet, and an "
              "intensity's gate and domain must be of one sample and its channel of that domain), value, "
              "state (present, qualified, unavailable), unit held to the request's metric or, given the "
              "sheet's indexes, to the channel's or the report's unit, population, operands as root:path "
              'pointers resolved by _resolve_operand when roots are given, and issues; _expected_requests '
              'expands the requests a sheet should hold from its gates, control pairs and parameters by '
              'identity alone, so a selection is checked before any number is computed'),
             ('forms/fluorescence_result_contracts.py',
              'validate_fluorescence_projection checks each row as a cell and accepts operands rooted only '
              "in sheet, parameters or components; the projection status follows the cells' states and "
              'issues'),
             ('forms/fluorescence_native_report_contracts.py',
              'a field of a native report may carry a component request, checked by the same request check '
              'against the indexes built from the definitions, event inputs and preparations it is given'),
             ('forms/phylogeny_format_contracts.py',
              '_native_number reads a token as null when it is not finite or underflows from a nonzero '
              'mantissa; _number_pair refuses a number with no token, a number unlike its token, and a '
              'readable token with a null number; validate_tree_record runs it for every node, with each '
              "node's location inside its tree's"),
             ('forms/protein_phylogeny_result_contracts.py',
              "validate_phylogeny_context: the support trace is resolved only when the program's own report, "
              'the run and both trees say so, else method and scale are native_unknown with reason codes; '
              'the other checks of the context hold each execution state to its return code and each capture '
              'to its sizes. In validate_phylogeny_sheet a support observation needs a resolved trace, and '
              "_quantities holds every quantity's value present exactly when its state is available"),
             ('calculations/phylogeny_calculation_contracts.py',
              'the vocabularies the phylogeny records use: STATES, BRANCH_UNITS and NATIVE_UNITS with '
              'native_unknown, the support methods and scales, and REQUIREMENT_REASONS, which name the input '
              'that would fill a missing quantity'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'validate_parameter_observation: effect unknown, ignored or effective; unknown has no value '
              'and a reason from three; a known effect names the occurrence, line number and native lexeme; '
              'PARAMETER_OBSERVATION_SCHEMA types each parameter, and a setting not reported is never given '
              'the default'),
             ('forms/gene_context_evidence_blast_preparation_contracts.py',
              'the same code for gene context evidence'),
             ('forms/evolutionary_history_evidence_blast_preparation_contracts.py',
              'the same code for evolutionary history evidence'),
             ('forms/sequence_homology_evidence_evidence_axis_contracts.py',
              'native_metric_facts copies received numbers into facts with their origin and lists each '
              'declared metric it cannot read as unavailable with its reason; its docstring says it never '
              'manufactures or ranks values, guesses a JSON path or relabels another metric; it refuses '
              'observations not among the received records, a source that is not a source record, and an '
              'observation carrying a native database field; the declared unit is given only when the entry '
              'declares exactly one'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              '_count and _fraction: value null exactly when missing_reason is given; a fraction with a '
              "value has a numerator not above a nonzero denominator; _record_components holds each count's "
              'unit to the record (nt or aa, intervals for interval counts) and the masked fraction to the '
              'masked positions over the input length of the same record; the form checks the saved numbers '
              'against each other and recounts nothing (the module leaves the counting to the calculator)'),
             ('forms/gene_context_evidence_sequence_masking_contracts.py',
              'the same code for gene context evidence'),
             ('forms/evolutionary_history_evidence_sequence_masking_contracts.py',
              'the same code for evolutionary history evidence'),
             ('readers/sequence_homology_evidence_sequence_masking_result_views.py',
              'COUNT_SCHEMA and FRACTION_SCHEMA state the same rule for the quantities a selector hands on')),
 'leads_to': (('readers/lessons/bvbrc_data_readers/parse_data_snapshot/a_reply_becomes_controlled_data_through_one_frozen_field_table_after_it_is_shown_to_answer_the_saved_request.py',
               'the reader that builds fetched cells and keeps their parts in agreement, which the '
               'shape-only schema leaves to it'),
              ('calculations/lessons/phylogeny_calculation_contracts/native_observation/a_number_read_from_a_programs_report_keeps_its_raw_text_unit_state_and_a_pointer_to_retained_bytes_checked_for_form_never_for_truth.py',
               "the same discipline for a number read from a program's report, with its raw text and "
               'uncertainty'),
              ('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               'a calculated number that keeps its numerator, denominator, population and method'),
              ('calculations/lessons/phylogeny_calculation_contracts/validate_literal_site_conservation_components/a_result_is_checked_against_its_one_convention_and_its_input_without_recounting_and_a_gap_is_named_from_a_closed_list.py',
               "a missing number's reason given as the input that would fill it"),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_wrong_form_is_refused_and_a_fault_in_the_data_is_kept_as_a_coded_issue.py',
               "the codes that fill a cell's reason and a record's issues"),
              ('forms/lessons/phylogeny_format_contracts/validate_tree_record/keep_the_source_token_beside_the_number_and_check_they_agree.py',
               'the whole stored form of a parsed tree, of which the token beside the number is one part'),
              ('forms/lessons/bvbrc_data_schema/schema/the_shapes_of_a_fetched_result_layered_from_request_to_what_a_receiver_is_handed.py',
               'where fetched cells sit in the path from request to receiver'),
              ('forms/lessons/bvbrc_minhash_contracts/minhash_result_selector_schema/a_model_fills_a_closed_selector_and_code_fills_the_rest.py',
               'the form an Episode fills to choose which numbers it supplies'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'stored records checked against each other: the stored trees, whose support observations are '
               "allowed only under a resolved trace, and a program's observed settings checked within their "
               'document'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/nothing_is_joined_chosen_or_written_without_stated_proof.py',
               'how a meaning with no proof, such as a B column whose meaning is not declared, is held as '
               'the weaker word with its reason instead of the usual meaning'),
              ('forms/lessons/fluorescence_event_contracts/validate_event_input_request/one_module_holds_the_check_of_every_record_a_family_of_forms_passes_and_each_form_adds_only_its_own.py',
               'the issue rows an unavailable or qualified cell cites'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/the_forms_of_one_masking_run_each_record_tied_to_what_it_rests_on.py',
               "a zero accepted for a record missing from a program's output only with the evidence kind "
               'that proves it'))}
