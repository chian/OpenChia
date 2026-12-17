LESSON = {'topic': 'A bundle of declarations that name one another by key is checked as a linked graph by code that '
          'reads no data: keys unique, links resolve, owners agree, chains end; four adjustments for '
          'declaring ahead, for declarations written apart, for a partial view kept after the run, and for '
          'one small request',
 'use_when': 'an Episode fills, or is handed, a bundle of records that point at one another by key (sources, '
             'samples, measurement sets, channels, populations, gates, controls, planned derived steps, '
             'report fields; or the inputs, members and sample links that travel with a database request), '
             'and whoever relies on the bundle must be able to trust every pointer in it, before any file is '
             'read or any long run is started',
 'files': ('task.py', 'messages/read_from_child.py'),
 'says': 'The point. A bundle of records that refer to each other by key is checked as a graph, in two '
         'layers: each record for its own closed shape, then the joins between records: every key is unique '
         'in its kind, every pointer finds its record, two records that have an owner agree on it (a gate '
         'and its parent belong to the same sample; a channel belongs to the domain that names it), and '
         'every chain of parents ends without a loop. The check opens, decodes and calculates nothing. Every '
         'module of this family says so in its docstring: the declarations do not authenticate the bytes '
         'they point at, and whether a file holds what was declared is checked by the code that reads it. A '
         "file is only a reference: its hash, and 'artifact_' plus that hash as its name, so a reference "
         "cannot name one file and carry another's hash. A broken link raises a ValueError carrying a code, "
         'and nothing is repaired or renamed. Because the job is checked before its command is made, a wrong '
         'key is refused before the program starts. validate_fluorescence_job, '
         'validate_fluorescence_context, validate_report_input and validate_preparation_request give back a '
         'deep copy of what they checked; validate_event_input_request, validate_csv_request and '
         'validate_vdb_context_relationships give back nothing; add_preparation_declarations changes the '
         'maps it is handed in place; validate_report_declarations gives back the set of report field keys. '
         'Later steps that take the job call the same check again: requested_job_from_fluorescence and '
         'fluorescence_output_files call validate_fluorescence_job, and the result selector calls it when it '
         'is given the job.\n'
         'The whole form, before the run (validate_fluorescence_job). A job declares inputs (each a file, a '
         'parser, and the source, sample, channels and measurement domain it declares), preparations, report '
         'inputs, definitions (populations, gates, control pairs) and parameters (which fractions, '
         'intensities and controls to work out). Each input first passes the check of one request to read '
         "events (below). It must also claim nothing about the data: its source says extent 'unavailable' "
         'and native_event_count null (fluorescence_source_placeholder_required). _definitions then builds '
         'one map per kind. A source or a sample may be declared by several inputs only if every declaration '
         'is identical (fluorescence_conflicting_input_alias). A domain key or a channel key may be declared '
         'once. The preparations are added to the same maps (below). Then the joins, each refused with its '
         "own code, so the refusal says which link broke. Every sample's primary domain is its own and has "
         "no parent. Every domain's chain of parents stays inside its sample, has no loop, and ends at that "
         "sample's primary domain. A population belongs to a declared sample. A gate's parent (a population "
         "or another gate) is in the gate's sample, and the chain of gates has no loop. A threshold gate "
         'names a domain of its own sample and a channel of that domain. A control pair names two declared '
         'gates. Each requested fraction names a declared gate. Each requested intensity names a gate, a '
         'domain and a channel that agree on sample and domain. Each requested control names a declared '
         'pair, once. The files are closed too: support_inputs must be exactly the files the declarations '
         "refer to (sample associations, channel analytes, a domain's preparation parameter files, "
         'comparison-basis evidence, recipe and matrix files, report association files), leaving out the '
         'event and report files themselves, no more and no fewer (fluorescence_support_input_mismatch). Two '
         'FCS inputs may not read the same dataset of the same file. Reports are declared as report inputs, '
         "and the definitions' native_reports list must be empty.\n"
         'Adjustment 1: declaring what does not exist yet (add_preparation_declarations with '
         'validate_preparation_request). Preparations are listed in order, and each names its parent by kind '
         "and index: 'event_input' picks among the original domains, and 'preparation' picks among the "
         'outputs of the requests listed before it. The caller keeps the two lists and hands the right one '
         'to validate_preparation_request. That function checks one step against the list it is given: the '
         "keys in the list are distinct, the index lies inside the list, the output is in the parent's "
         "sample, and the output's key and source key are new in the list. Because the list holds only what "
         'was declared earlier, a request cannot name a later one and a chain cannot loop. The caller then '
         "adds what that function cannot see. Every new key (the output's key, its source key, each output "
         "channel's key, and the request's own key) must be unused among the sources, samples, domains and "
         'channels declared so far, and the new keys must differ from each other. The one exception is that '
         "the request's own key may equal its output's key (fluorescence_preparation_key_collision). The "
         "output's sample must be declared. The output has as many channels as its parent, and each keeps "
         "the parent's ordinal, native name, label, analyte and unit. The only exception: under the scaling "
         "method, a channel whose native name is 'time' (in any case) may change its unit. So a step cannot "
         'rename, reorder or drop channels; it changes the numbers on the channels that are there. The graph '
         'is extended, not executed. The prepared domain is written into the same maps with its parent, its '
         'channels and its source, and the source is left as None because nothing has been read (the '
         'docstring: extend a declaration graph, never manufacture a prepared Domain). The joins above run '
         'on these maps, so a gate or a request may stand on prepared data that will exist only after the '
         'run. A designer wants this where an Episode plans a chain of derived steps and later parts of the '
         'plan must name what the steps will produce. It is not right where the declared thing cannot be '
         'known to be consistent without reading it; there the reading has to check it.\n'
         'Adjustment 2: declarations written apart that share one set of keys (validate_report_declarations '
         'with validate_report_input). Each report input is valid or not on its own, but the keys of all of '
         'them must agree. That can be checked only where every report is seen, and '
         "validate_report_declarations is that place. It builds the set of keys in use: every input's "
         "source, sample, domain and channel keys, and every preparation's own key and its output's source, "
         "domain and channel keys. It checks each report, requires that the report's source key and field "
         'keys touch none of the keys in use (fluorescence_report_key_collision), adds them, and returns the '
         "field keys. The job's comparison list may name only those (fluorescence_parameter_report_missing), "
         'so a comparison names a number of a printout by the key its report gave it. validate_report_input '
         "sees one report, and it rebuilds the whole context itself (_context, a near-copy of the job's "
         'joins that walks the preparation chain again with the same validate_preparation_request), so a '
         'field may be tied only to a gate, domain, channel or control that was declared, prepared domains '
         'included. The copy differs in two ways. Its own refusals all carry one code, '
         'invalid_native_report, while a malformed record keeps its own code. Its key rule for preparations '
         "is narrower: an output's domain, source and channel keys must be new within their own kind, and "
         "the requests' keys must differ from each other. Inside one report, the source key and the field "
         'keys are unique, no source key of the context is reused, and no two fields have the same locator, '
         'so one cell of a printout cannot be claimed twice. A designer wants this wherever several '
         'declarations of one job are written apart and must agree on one set of keys before anything refers '
         'to them.\n'
         'Adjustment 3: after the run, a view that carries only part of the bundle '
         '(validate_fluorescence_context). The view holds eight lists (sources, samples, channels, domains, '
         'populations, gates, control_pairs, native_reports). context_fields names which of them are '
         'carried, each at most once (validate_context_fields), and a list that is not named must be empty, '
         'so nothing is present that was not asked for. Each record passes the same check of one record, '
         'with the parts the view leaves out filled in for that check (an empty metadata list for a source, '
         'an empty event list for a subset population, an empty correspondence for a domain with a parent). '
         'Keys are unique in each list. Links are then followed only into lists that are carried: a pointer '
         'into a list that was not asked for is not followed, and a pointer into a carried list must find '
         'its record. Owners must agree as in the job, and chains of domains and of gates may not loop. One '
         "check of the job is absent here: a domain's chain is not required to end at its sample's primary "
         "domain. Every cell request of the page being served (the selection's slice from offset, of length "
         "limit) and every native report's component request must find the records it names. The refusals "
         'carry projection_contract_invalid, while a malformed record keeps its own code. The parent that '
         'reads a returned context checks each one with this function (readers/fluorescence_return_views). A '
         'designer wants this where a receiver is handed only the definitions its page of results needs and '
         'must rely on every link it is given without the rest.\n'
         'Adjustment 4: the smallest bundle, one request to read events (validate_event_input_request; '
         'validate_snapshot_request is the same check under another name). It has four pieces: source, '
         'sample, channels and domain. The domain names that source and that sample. The domain is the '
         "sample's primary one exactly when it has no parent. Channel keys are unique, and the ordinals run "
         '0, 1, 2 ... with no gap or repeat. A domain made from a parent carries a correspondence of source '
         "rows to event rows in which neither side repeats. A preparation in state 'applied' names its "
         'method and its parameters file. A request names a file to read, so its source must carry one (the '
         "check of one source allows no file only when its extent is 'unavailable'). Where a way of reading "
         'depends on settings the file does not carry (a delimited text table), validate_csv_request runs '
         'this general check unchanged and then checks one more closed piece, the format_spec. Its encoding '
         "is 'utf-8' or 'utf-8-sig'. The delimiter and the quote character are one character each and are "
         'not the same. The escape character is one character or None. doublequote and header are booleans. '
         "missing_tokens is a list of texts. A fault in it is refused with 'invalid_parameters'. The job "
         'calls it only for the text-table parser and requires format_spec to be None for the others. An FCS '
         "input instead has a fixed profile and an encoded scale, and its domain is the sample's primary "
         'one.\n'
         'The same idea for a different kind of evidence (validate_vdb_context_relationships, the same code '
         'in its three copies). A database context travels with a request. Its source inputs are numbered 0, '
         '1, 2 ... with no gap, and each is bound to an absolute path. Each pointer it carries is well '
         'formed, and member binding keys are unique. Every sample link and every member names a dataset '
         'that some source input declares, and a source with no dataset key declares none, so nothing can '
         'refer to it. A member that names a sample must find at least one link of its dataset for that '
         'sample, and all of those links must give the same sample identifier and the same biosample '
         'identifier, so one sample is never tied to two identities. Every member also passes '
         'validate_vdb_member_relationships. Here the record shapes are checked by a schema before this '
         'function runs, and each link has its own ContractError code (blast_utility_...). The check is the '
         'first of two steps: the context alone, needing no database binding, no file and no request; then '
         'validate_vdb_utility_context, the context against the exact request. Because the first step needs '
         "nothing from outside the context, the same function is the registry's check of a stored context "
         "record and the reader's check of a context row. Split the check so wherever a supplied context is "
         'later bound to a request.\n'
         'Fixed values: the eight list names, and the operation, mode, parser, profile, method and encoding '
         'names, are closed vocabularies of what the code can read or run. A 64-digit lowercase hash, '
         "ordinals from 0 and line numbers from 1 are the form's own way of writing a reference. None of "
         'them takes a decision from an Episode that knows its situation.',
 'shows': 'from function_library.forms.fluorescence_event_contracts import validate_event_input_request, '
          'validate_csv_request, FluorescenceContractError\n'
          'from function_library.forms import fluorescence_result_contracts as result\n'
          '\n'
          "sha = 'a' * 64\n"
          "source = {'key': 's1', 'file': {'artifact_ref': 'artifact_' + sha, 'sha256': sha, 'size_bytes': "
          "10, 'format': 'csv'}, 'dataset_position': 0, 'format_profile': 'plain_csv', 'extent': "
          "'unavailable', 'native_event_count': None, 'metadata': []}\n"
          "sample = {'key': 'smp', 'primary_domain_key': 'd1', 'label': None, 'condition': None, "
          "'biological_replicate': None, 'technical_replicate': None, 'associations': []}\n"
          "channel = {'key': 'c0', 'ordinal': 0, 'native_name': 'FSC', 'label': None, 'unit': 'a.u.', "
          "'analyte': None, 'measurement_origin': 'observed'}\n"
          "none = {'state': 'not_applied', 'method': None, 'parameters_file': None}\n"
          "domain = {'key': 'd1', 'sample_key': 'smp', 'source_key': 's1', 'parent_domain_key': None, "
          "'state': 'available', 'scale_kind': 'as_supplied', 'compensation': none, 'transformation': none, "
          "'correspondence': None, 'comparison_basis': None}\n"
          '# Before any data is read: four declarations that must name one another.\n'
          'validate_event_input_request(source=source, sample=sample, channels=[channel], domain=domain)\n'
          "for wrong in (dict(domain=dict(domain, source_key='s2')), dict(channels=[dict(channel, "
          'ordinal=1)])):\n'
          '    try:\n'
          "        validate_event_input_request(**{'source': source, 'sample': sample, 'channels': "
          "[channel], 'domain': domain, **wrong})\n"
          '    except FluorescenceContractError as error:\n'
          "        print('refused:', error.code)\n"
          '# A text table: the same check, then a closed description of how the text is written.\n'
          'spec = {\'encoding\': \'utf-8\', \'delimiter\': \',\', \'quotechar\': \'"\', \'escapechar\': '
          "None, 'doublequote': True, 'header': True, 'missing_tokens': ['NA']}\n"
          'try:\n'
          '    validate_csv_request(source=source, sample=sample, channels=[channel], domain=domain, '
          'format_spec=dict(spec, delimiter=\'"\'))\n'
          'except FluorescenceContractError as error:\n'
          "    print('refused:', error.code)\n"
          '# After the run, a view carries only the lists asked for: a link into a list not carried is not '
          'followed.\n'
          "gate = {'key': 'g1', 'sample_key': 'smp', 'parent': {'kind': 'population', 'key': 'all'}, 'kind': "
          "'pass_all', 'domain_key': None, 'channel_key': None, 'lower': None, 'upper': None}\n"
          "view = {'schema': result.CONTEXT_SCHEMA, 'selection': {'requests': [], 'offset': 0, 'limit': 5}, "
          "'context_fields': ['gates'], **{name: [] for name in result.CONTEXT_FIELDS}, 'gates': [gate]}\n"
          'result.validate_fluorescence_context(view)\n'
          'try:\n'
          "    result.validate_fluorescence_context(dict(view, context_fields=['gates', 'populations']))\n"
          'except ValueError as error:\n'
          "    print('refused:', error)\n",
 'runs': 'python',
 'seen_in': (('forms/native_fluorescence_contracts.py',
              'validate_fluorescence_job, _input and _definitions: the whole graph before the run, the '
              'placeholder source, one code for each broken join, and support_inputs closed to exactly the '
              'files the declarations refer to; requested_job_from_fluorescence and '
              'fluorescence_output_files call the same check again'),
             ('forms/fluorescence_event_contracts.py',
              'validate_event_input_request (_parse_context), validate_snapshot_request and '
              'validate_csv_request: the smallest bundle and the text-table addition; _source, _sample, '
              '_channel, _domain, _population, _gate, _control, _native_report and _collection are the '
              'checks of one record that the fluorescence members use before their joins; _location also '
              "keeps a place in a file inside the file's declared size (start not after end, byte offsets "
              'not past size_bytes) without opening it'),
             ('forms/native_fluorescence_prepared_contracts.py',
              'add_preparation_declarations: the chain kept as two lists, the new-key and channel-keeping '
              'rules, the prepared domain written with a None source; when there are preparations it also '
              'refuses an original input whose parent domain is not declared '
              '(fluorescence_domain_parent_mismatch); validate_report_declarations: one set of keys across '
              'all reports, and the field keys a comparison may name'),
             ('forms/fluorescence_preparation_contracts.py',
              'validate_preparation_request: one step checked against the ordered list of what was declared '
              'before it, so no forward reference and no loop'),
             ('forms/fluorescence_native_report_contracts.py',
              "_context: the job's joins rebuilt for one report, with one refusal code and a narrower key "
              'rule; validate_report_input: a field may name only declared records, and no locator twice'),
             ('forms/fluorescence_result_contracts.py',
              'validate_fluorescence_context and validate_context_fields: the partial view after the run, '
              'links followed only into carried lists, no requirement that a domain chain end at the primary '
              'domain; validate_fluorescence_selector checks the job again when it is given one'),
             ('readers/fluorescence_return_views.py',
              'validate_fluorescence_fact_values: each returned context is checked with '
              'validate_fluorescence_context where the parent reads it'),
             ('forms/*_evidence_blast_vdb_utility_contracts.py',
              'validate_vdb_context_relationships: the same idea for a database context (ordinals without '
              'gaps, links to declared datasets, one identity per sample), the same in the three copies; '
              'validate_vdb_utility_context is the second step, against the request'),
             ('forms/*_evidence_blast_utility_contracts.py',
              'the registry binds VDBUtilityContext to validate_vdb_context_relationships, run after the '
              'schema check'),
             ('readers/*_evidence_blast_utility_result_views.py',
              'a vdb_context row is checked with validate_vdb_context_relationships before its '
              'qualifications are compared'),
             ('jobs/native_blast_utility_*context.py',
              'the context of a finished job is checked with validate_vdb_utility_context, whose first step '
              'is this check')),
 'leads_to': (('forms/lessons/fluorescence_preparation_contracts/validate_preparation_request/a_derived_measurement_set_is_requested_by_its_parent_position_and_a_closed_recipe_and_checked_for_lineage_never_for_its_result.py',
               'the closed form of one derived step and its recipe, which the chain is made of'),
              ('forms/lessons/fluorescence_native_report_contracts/validate_report_input/a_number_of_an_outside_printout_is_declared_by_its_place_and_tied_to_the_one_meaning_its_format_gives_that_place.py',
               'what one report declaration holds and how its fields are tied to the declared records'),
              ('forms/lessons/sequence_homology_evidence_blast_vdb_utility_contracts/validate_vdb_utility_context/a_run_of_an_outside_program_is_checked_as_a_chain_from_request_to_supplied_context_to_result.py',
               'the second step: a context already consistent in itself, checked against the request'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'the check of one member that the context check makes for each'),
              ('forms/lessons/fluorescence_event_contracts/validate_event_input_request/one_module_holds_the_check_of_every_record_a_family_of_forms_passes_and_each_form_adds_only_its_own.py',
               'why a malformed declaration is refused with a code, apart from the problems found later in '
               'the data'),
              ('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               'the closed form that describes the same kept bundle to whoever fills or reads it'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               'the other half of a job checked ahead: the files it will leave, derived from the job by '
               'fluorescence_output_files and named before it runs'),
              ('forms/lessons/protein_conservation_result_contracts/validate_conservation_arguments/one_request_with_modes_each_closed_over_its_own_fields.py',
               'the request for a page of results, checked against the job whose declarations it names'))}
