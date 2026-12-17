LESSON = {'topic': 'Adding a new kind of request or result to a closed family of forms: new branches beside the old '
          'ones, the old ones kept exact and never widened, each record naming its own branch, and one table '
          'saying which result answers which request',
 'use_when': 'extending a set of closed record forms that other code and saved records already rely on (a '
             'second family of programs, a new mode, a second way of running the same step) so that every '
             'record valid before stays valid and means what it did, a new record is valid only by its own '
             'branch, and whoever makes a request, whoever makes its result and whoever reads that result '
             'cannot disagree about which form applies',
 'files': ('task.py',),
 'with': ('blast_utility_record_name_for_version',
          'blast_utility_result_version_for_operation',
          'validate_blast_utility_result'),
 'says': 'A new kind of record joins a closed family as new branches put beside the old ones. The old '
         'branches stay the exact objects they were, with no value added to any list they hold; every whole '
         'record carries a field that names its branch; and one table says which kind of result answers '
         'which kind of request. So a record that was valid before is valid by the same branch and means the '
         'same thing, a record of the new kind can only be valid by its own branch, and a maker and a reader '
         'of the same record find the same form.\n'
         '\n'
         'How it is built in the contracts for the programs that build, read and check sequence databases. '
         'The first family (five pairs of program and mode) is written as plain closed records and put in a '
         'registry by record name (SCHEMAS). Each later family lives in a module of its own whose builder is '
         'handed the registry and gives back only new branches: build_preparation_schemas for the programs '
         'that prepare lists, aliases, indexes and profile databases, build_vdb_utility_schemas for the '
         'program that reads another kind of database. The registry module then joins them: for each record '
         'name that gained a shape it holds an either-or of the old branch and the new one (Operation, '
         'DatabaseInspection and DatabaseArtifactSet for the preparation family; Operation, '
         'SequenceExtraction and DatabaseInspection for the other), and a record name only the new family '
         'has is added whole (PreparationDocument, ParameterObservation, MaterializationReceipt; '
         'VDBUtilityContext, VDBMember). One part without a version, the projection of a prepared database, '
         'is put in the registry as a new form whose manifest may be either kind of prepared manifest, and '
         "its validator picks the manifest's checks by the manifest's own version; the old form object is "
         'not changed. Its comments state the rule: keep the exact legacy branch objects, because a registry '
         'that looks inside a form for its one set of properties cannot do so in an either-or, and never '
         'widen an old nested list of allowed values. Two consequences a designer copies. First, order: a '
         'builder that reads the properties of an old form must be handed the plain old branch, not the '
         'either-or; the second builder is handed the original extraction and inspection although the '
         'registry already holds an either-or for the inspection. Second, a shared part that needs new '
         'values is copied before it is changed: the second builder deep-copies the artifact occurrence and '
         "adds one role and three formats to the copy, and the registry's stand-alone occurrence becomes "
         'that copy, while the old result branches still hold the old occurrence inside them, so an old '
         'extraction cannot carry an occurrence of the new role. The preparation builder changes nothing it '
         'is handed and uses the shared parts as they are; the values it needs in them (its roles, formats '
         "and field names) are written in the shared lists themselves, which widens the old branches' lists "
         "against the rule; the second builder's copy is the way to follow.\n"
         '\n'
         'Each branch is reached by the version it declares. Every whole record carries a version constant, '
         'and one registry maps each version to its record name and its exact branch: '
         'blast_utility_schema_for_version gives back a detached copy of that branch (an either-or where the '
         'version has several, as the four kinds of prepared artifact set do), and '
         'blast_utility_record_name_for_version gives the record name, refusing an unknown version. Parts '
         'that never travel alone (an occurrence, an outcome, a failure, an observation, a binding, a native '
         'field, a parameter observation, a receipt, a member, a database projection) carry no version and '
         'are checked by name. The validator of a record name reads the version first and hands the record '
         'to the validator of its own family; every record name of every family is registered in one entry '
         'point (validate_blast_utility_record), and every family refuses with one prefix (blast_utility_) '
         'and fills its failures from one list of codes, so old and new records keep one failure policy. The '
         'results that validate_blast_utility_result accepts are worked out from the same registry (every '
         'version whose record name is an extraction, an inspection, an integrity check or an artifact set), '
         'so a result branch registered under one of those names is accepted with no other change, and a '
         'request, a document or a context handed in as a result is refused. Readers take their own field '
         'lists from these branches by version rather than copying them, so a field added to a form is one '
         'the reader can offer, and none it offers is missing from the form.\n'
         '\n'
         'One table pairs request and result. blast_utility_result_version_for_operation validates the '
         "request and returns the version of the result that answers it, reading only the request's version, "
         'program and mode: each pair of the first family has its own result (two modes, info and metadata, '
         'share the inspection); a request of the second family is answered by its extraction when it '
         'extracts and by its inspection otherwise; of the preparation family, the two modes that only read '
         'are answered by the prepared inspection and every other mode by the prepared artifact set, so a '
         'new preparation mode that only reads must be named in the table. The reader holds both ends to it: '
         "the result's version must equal what the table gives for the request, and the result's own copy of "
         'the request and its outcome must equal the ones supplied. The request names the kind of result; '
         'the result does not choose it.\n'
         '\n'
         'What the new branches tighten. The request is one exact branch for each pair of program and mode '
         'in every family, and the second family goes further: seven variants, four of them for the one mode '
         'that extracts, one for each way of asking, each fixing what it does not allow (the variant that '
         'asks for all references fixes include_filtered_reads to false, the three that only report fix the '
         'selection to null), so a combination no variant allows is refused by the form and not left to '
         'code. Its native fields fix one unit and meaning for each field name, where the first family '
         'allows several units for some names (a residue count in nt, aa or symbols), so a count is read for '
         'what it counts and is never taken for a denominator or a confidence, and a reported average stays '
         'the number the program reported and is never worked out.\n'
         '\n'
         "Two adjustments among the families, and when to want each. The second family's public validators "
         '(of the request, the context, the extraction and the inspection) check the shape against their own '
         'exact branch before anything else, so each can be called alone (the result validators call the '
         "context validator directly); the preparation family's validators assume the shared shape check has "
         'run and are reached only through the shared entry point, which validate_blast_preparation_document '
         "only hands the record to. Check the shape in the family's own validator when its pieces are called "
         'from more than one place; leave it to the entry point when they are not. In both, the registry '
         "module imports the builders when it loads and the builders' modules import the registry's checks "
         "only inside the functions that need them, when called, as the preparation module's docstring says, "
         'so there is no second failure policy and no circular start-up; copy that wherever two modules each '
         'need the other.\n'
         '\n'
         'The same point built without versions: the masking contracts. There the two kinds (masking a '
         "sequence, and converting lowercase masking to a program's mask format) share one version string "
         'for each record, and the second kind is named by a field the record itself carries: an operation '
         'is a conversion when its program is convert2blastmask, a mask record when it holds '
         'native_record_ref, a parsed output when it holds native_maskinfo. Each record name has one '
         "validator that tests the variant once, at the top, then requires exactly that variant's keys and "
         'its own allowed values, so a record of one kind cannot carry a field of the other. The conversion '
         'adds input_mask_basis and a declared molecule, requires every requested parameter to be a present '
         'string (the ordinary kind lets one be null for not given), allows the native mask formats and only '
         'interval masking; its mask records add native_record_ref, may leave coordinates null and have '
         'their own two associations; its parsed output adds the native parse and known_zero_records, input '
         'records the conversion left out, each with its evidence and naming this output and an input in the '
         "custody order. Where a shared part took the conversion's new values (the order bases of the "
         'custody record), the ordinary kind is held to its old ones by an explicit check '
         '(legacy_custody_variant): the same rule as keeping the old nested objects, done in code. The sheet '
         "plays the table's part: the parsed output holds native_maskinfo exactly when the operation's mode "
         "is convert_mask (parsed_output_variant), and the parsed output's own check requires every mask "
         "record's kind to agree with it (mask_record_variant). Use a variant named by a field inside one "
         'family when the two kinds share most fields and one sheet, one set of views and one calculator '
         'serve both; use versioned branches and a registry when records of different families travel alone, '
         'are stored, and are read back by code that must find their form from the record.\n'
         '\n'
         'Use this path when older records are in use and must not change. If nothing depends on an earlier '
         'family, one set of branches is simpler and there is no either-or to keep. The validators raise on '
         'the first broken relationship; they do not repair a record or fill a missing value. The fixed '
         'numbers here are limits of the forms (counts and ordinals from 0, line numbers and lengths from 1, '
         'a word size of 8 to 15, a database format version of 4 or 5, a digest of 64 lowercase hexadecimal '
         'characters): they say what the programs accept and what a record means, and take no decision from '
         'an Episode. The copies of these four files for the other two kinds of evidence hold the same code '
         "and differ only in their import lines, each naming its own kind's modules, so an Episode binds the "
         'copy of its kind.',
 'shows': 'from function_library.forms.sequence_homology_evidence_blast_utility_contracts import (\n'
          '    SCHEMAS, blast_utility_result_version_for_operation, blast_utility_schema_for_version)\n'
          'from function_library.forms.sequence_homology_evidence_sequence_masking_contracts import '
          'validate_sequence_masking_record\n'
          '\n'
          "old = blast_utility_schema_for_version('blast_sequence_extraction')\n"
          "assert 'entry_batch' not in old['properties']['output_occurrence']['properties']['role']['enum']\n"
          "assert 'entry_batch' in SCHEMAS['ArtifactOccurrence']['properties']['role']['enum']\n"
          '\n'
          "request = {'version': 'blast_preparation_operation', 'program': 'blastdb_aliastool', 'mode': "
          "'inspect_seqid_list',\n"
          "           'input_occurrence_ids': ['list1'], 'database_key': None, 'molecule': 'unknown',\n"
          "           'parameters': {'input_occurrence_id': 'list1'}}\n"
          'assert blast_utility_result_version_for_operation(request) == '
          "'blast_prepared_database_inspection'\n"
          '\n'
          "ordinary = {'version': 'sequence_masking_operation', 'program': 'dustmasker', 'mode': 'mask', "
          "'engine_version': None,\n"
          "            'input_format': 'fasta', 'output_format': 'interval', 'masking_style': 'interval', "
          "'parse_seqids': False,\n"
          "            'requested_parameters': {'window': None, 'level': None, 'linker': None}}\n"
          "assert validate_sequence_masking_record('Operation', ordinary) == ordinary\n"
          'try:\n'
          "    validate_sequence_masking_record('Operation', {**ordinary, 'molecule': 'dna'})\n"
          'except Exception as error:\n'
          "    assert str(error) == 'sequence_masking_object_fields'\n"
          'else:\n'
          "    raise AssertionError('a field of the other variant was taken')",
 'runs': 'python',
 'seen_in': (('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'the first family as plain closed records; below it the joins (either-or of old and new for '
              'each record name that gained a shape, new names added whole, the occurrence and native fields '
              'taken from the second family), the version registry _VERSION_SCHEMAS, the results set worked '
              'out from it, the validators that read the version first and hand on, and the table '
              'blast_utility_result_version_for_operation'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'build_preparation_schemas builds only new branches from the shared parts it is handed and '
              'changes none; validate_blast_preparation_document and blast_preparation_document_schema hand '
              'the record to the shared entry point and import it only when called; its relationship '
              'validators assume the shape was checked'),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'build_vdb_utility_schemas deep-copies the old forms before adding a role, formats and fields; '
              'its new extraction and inspection are copies of the old ones with a new version constant and '
              'the request, the input, output and error-stream occurrences and the context added, and in '
              'each extracted row what this kind of database cannot have (a native object id, the requested '
              'and effective ranges) is fixed to null; its operation is seven exact variants; its native '
              "fields fix one unit each; its public validators check their own branch's shape first so each "
              'can be called alone'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              'the variant named by a field inside one version: _operation, _mask_record and _parsed test '
              "the variant once at the top and then require that variant's exact keys; _parsed holds the "
              "ordinary kind to its old order bases; _sheet requires the output's variant to match the "
              "operation's mode; the reader functions it calls are imported inside the functions that call "
              'them, since the reader imports this module when it loads'),
             ('forms/*_evidence_blast_utility_contracts.py',
              'the same registry for each kind of evidence; only the import lines differ'),
             ('forms/*_evidence_blast_preparation_contracts.py',
              'the same preparation branches for each kind of evidence; only the import lines differ'),
             ('forms/*_evidence_blast_vdb_utility_contracts.py',
              'the same second-family branches for each kind of evidence; only the import lines differ'),
             ('forms/*_evidence_sequence_masking_contracts.py',
              'the same masking variant for each kind of evidence; only the import lines differ'),
             ('readers/sequence_homology_evidence_blast_utility_result_views.py',
              'the reader of results: field lists read from blast_utility_schema_for_version at import; '
              "_result_context requires the result's version to equal the table's answer for the request and "
              'its request and outcome to equal the ones supplied; its standard view forms are a copy taken '
              "before the second family's facts are added (_LEGACY_FACT_SCHEMAS)"),
             ('tools/sequence_homology_evidence_blast_preparation_population.py',
              'fills the prepared artifact set; _KINDS fixes which of the four kinds of artifact set each '
              'preparation mode makes, and _validate_preparation_record is the second stage the registry '
              'hands that version to; its docstring says which part of a new record owns which fact (the '
              "request owns the dependencies, the parsed documents the located facts read from the program's "
              'text, the receipts what was to be copied and what was made), none supplying a default for '
              'another, and the saved check holds the same relationships'),
             ('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
              'builds the conversion variant of the masking records: the native parse, the known-zero '
              'records and the association of each record to its input')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_record_is_closed_in_shape_first_then_checked_for_how_its_own_parts_agree.py',
               'the two stages every record of the family goes through once its branch is found'),
              ('forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py',
               'the checks of a request of the second family after its exact variant is found'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               "the second stage for a document read from a program's text, one of the new record names"),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/blast_utility_result_version_for_operation/the_request_decides_the_result_and_every_result_is_held_to_its_request.py',
               'the whole path of the table, from the request checked before it runs to every reader that '
               'holds a result to its request, including what may be asked of a kept result'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/the_forms_of_one_masking_run_each_record_tied_to_what_it_rests_on.py',
               'how the masking sheet checks the variant it holds against what the reader derived'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_contract_kept_as_one_copy_for_each_kind_of_evidence_is_the_same_code_bound_to_that_kinds_own_modules.py',
               'what each of these copied contracts imports of its own kind, what a copy for a new kind must '
               'rename (most imports sit inside functions), and why copies are kept rather than one shared '
               'function'),
              ('forms/lessons/sequence_homology_evidence_blast_vdb_utility_contracts/validate_vdb_utility_context/a_run_of_an_outside_program_is_checked_as_a_chain_from_request_to_supplied_context_to_result.py',
               'the second family walked whole: its seven exact request variants, the supplied context bound '
               'to the request, and each result checked against both'))}
