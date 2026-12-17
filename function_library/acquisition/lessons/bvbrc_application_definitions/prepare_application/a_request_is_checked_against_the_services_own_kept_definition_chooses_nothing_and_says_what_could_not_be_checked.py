LESSON = {'topic': "Checking a request for an outside application against the service's own definition of it, kept as "
          'the exact document that was read: the check chooses nothing for the caller, keeps every '
          'declaration even when the definition contradicts itself, and says what it could not check',
 'use_when': "an Episode's tool starts a job of an application on an outside service (a search, an "
             'alignment) from parameters someone assembled, and a request the service would refuse, or would '
             'take to mean something else, should be found before it is sent; deciding where the definition '
             'checked against comes from, what the preparer may fill in, what ok promises, and how a '
             'definition that names a parameter twice is read',
 'files': ('task.py',),
 'says': 'The point: prepare_application(required_id, parameters, start_parameters) checks an explicit '
         'request against the definition the service itself publishes for the application and returns '
         '{status, value, diagnostics}. Each diagnostic has a code, a JSON path ($.parameters.input_source) '
         'and a severity: an error is a request the definition refuses, a qualification is something the '
         'check could not establish. Any error makes the status invalid and the value None, so nothing '
         'half-checked can be sent on; with only qualifications the status is ok, and the qualifications say '
         'what ok leaves open: a caller reads them where its decision turns on that, as when its request may '
         'carry a parameter the definition does not declare (unknown_parameter_unvalidated) or it supplies a '
         'definition of its own (definition_custody_requires_caller_verification, '
         'producer_binding_unverified_for_definition). ok means the supplied values passed these checks and '
         'nothing more: on every ok request checked against the kept definition, the deployed application '
         '(deployment_not_verified), whether each workspace reference resolves, with its permissions and '
         'type (workspace_reference_unverified, on output_path and output_file at least, both required), and '
         "the input's contents and the reference release (input_contents_and_reference_release_unverified) "
         'are each said as a qualification. The value is {required_id, native_application_id, '
         "native_params}, and native_params is [the application's own id, the parameters exactly as given, "
         "the start parameters exactly as given]: the operands of the service's start call, copied and not "
         'changed.\n'
         '\n'
         'The preparer chooses nothing for the caller. No default is applied, not even one the definition '
         'lists (a null default is only recognised: an explicit null is kept and said as '
         'explicit_null_preserved); no path, mode or resource is selected; an output folder is never '
         'inferred and an output name never rewritten (output_file must be a base name, or '
         'output_basename_required). Nothing is converted: a declared integer takes an int and not a bool or '
         'a string, a declared float a finite number, a declared boolean true, false, 0 or 1. A required '
         'parameter given as empty text, an empty list, an empty object or null counts as missing '
         '(required_parameter_missing). Whoever assembles the request owns every value in it; the preparer '
         'says only whether it passes.\n'
         '\n'
         'The definition is kept as the exact document that was read, with its source. get_application_spec '
         'reads the original under forms/application_service_specs/original/ and the MANIFEST.json that '
         "names its source url, sha256 and git ids, the file derived from it and that file's hash; every "
         "read checks the whole chain (the original's bytes against the manifest, the derivation made now "
         "against the derived file, the corrections against the manifest's, the definition's own id against "
         'native_id) and raises on any difference. The only change ever made to a kept document is the '
         'removal of a trailing comma at byte offsets recorded for two exact documents by their sha256 '
         "(_COMMA_REMOVALS: the code's comment says these are offsets in two documents, not a JSON repair "
         'rule), a removal refused when the byte there is not a comma before a closing bracket, each removal '
         'recorded in parse_corrections; NaN and infinite constants are refused.A definition the caller '
         'supplies in the same envelope is checked the same way: its text must hash to the sha256 it came '
         'with and parse to the definition given. Of kind official_repository_source it must name the kept '
         "original's url, hash and git ids, with the qualification deployment_not_verified; of kind "
         'retained_service_definition it gets the qualification '
         'definition_custody_requires_caller_verification, because a hash that matches its own text is not '
         "custody. A supplied definition whose hash is not the kept original's is checked only for what its "
         'own text states (producer_binding_unverified_for_definition).\n'
         '\n'
         'A definition that contradicts itself is kept as written and no declaration wins. The document is '
         'parsed with every object read as its list of pairs first, so a member given twice is recorded in '
         'duplicate_object_keys with its path and all its values, where a plain parse would have kept the '
         'last and lost the first. The parameter list is never flattened into a mapping by id: every '
         'supplied value is checked against every declaration of its name, every required declaration stays '
         'in force, and duplicate_parameter_declaration carries all the copies as a qualification. A '
         'duplicated member of a definition, kept or supplied, is a qualification when its values are '
         "identical or when it is the one pair written into the code by its document's sha256, path and "
         'values; otherwise an error. A declaration that is only a comment is skipped.\n'
         '\n'
         'The definition lists parameters one by one and does not say which go together; '
         "_check_application_inputs does, from the definition and the job's kept producer. For Homology the "
         'value of input_source names the one input field that must be present and not empty, and db_source '
         'the same for its database field (selected_input_missing otherwise). These relations were written '
         'against the kept definition, so they run only for it. A group parameter is checked inside against '
         'its own members; a parameter the definition does not declare is kept unchanged as '
         'unknown_parameter_unvalidated; a type the check does not know is native_type_unvalidated.\n'
         '\n'
         'The start parameters, common to every job of the service, are checked by '
         'validate_start_parameters, which prepare_application and the generic request check '
         '(prepare_rpc_request on start_app2) share: a closed set of names (nine text fields, '
         'disable_preflight an integer, preflight_data an object whose contents are kept as they are), '
         'anything else unknown_start_parameter, and the whole plain finite JSON. It returns a list of '
         'findings and changes nothing; prepare_application makes each an error. Its docstring gives the '
         "set: the declared fields and two the service's scheduler also reads (user_override and "
         'constraint); a preflight override is carried through, because whether the login may use it is the '
         "service's to decide, not a bypass in the preparer. A field of one application is judged by that "
         "application's preparation, not here.\n"
         '\n'
         'The variation: the route that submits jobs uses this full check for Homology only, the one '
         'application its table of kept definitions (REQUIRED_APPLICATION_IDS) holds, and a lighter one, '
         'native_params, for its other applications (MSA, MetaCATS). The lighter check reads '
         'original/<id>.json with a plain JSON parse (a repeated key keeps its last value) and no hash chain '
         '(the manifest names Homology alone), indexes the declarations by id (a later declaration replaces '
         'an earlier), and refuses only an undeclared parameter, a missing required one and a value outside '
         'a declared enum, naming the parameters; it has no qualifications, no type checks and no relations '
         'between fields. So the full check is the one that holds the definition to the exact document, '
         'keeps its repeats, checks types and the fields that select one another, and says what it could not '
         'check; the lighter one checks names, required parameters and enums against whatever file lies at '
         'the path, and stands only for an application that table does not yet hold: the full check is the '
         'one to copy.\n'
         '\n'
         'Fixed numbers: none takes a decision from an Episode. REQUIRED_APPLICATION_IDS is the table of '
         'kept definitions (Homology alone; another identity is unknown_required_application); the comma '
         'offsets and the one tolerated duplicate pair are facts of particular documents, held by their '
         "hashes; the two selector maps are the kept definition's enums and its producer's input rules. The "
         'code also holds rules for applications the table does not hold (the InfluenzaHASubtypeConversion '
         'alias, the GenomeAnnotation duplicate pair and output-destination qualification, the comma offsets '
         'of two other documents): they take effect only for those identities or documents.',
 'with': ('get_application_spec',),
 'shows': 'from function_library.acquisition.bvbrc_application_definitions import get_application_spec, '
          'prepare_application\n'
          '\n'
          "spec = get_application_spec('Homology')\n"
          "assert spec['source']['kind'] == 'official_repository_source' and spec['native_id'] == "
          "'Homology'\n"
          "request = {'input_type': 'aa', 'input_source': 'fasta_data', 'input_fasta_data': '>q\\nMKV\\n', "
          "'db_type': 'faa',\n"
          "           'db_source': 'precomputed_database', 'db_precomputed_database': 'bacteria-archaea',\n"
          "           'blast_program': 'blastp', 'output_path': '/u/home/x', 'output_file': 'blast'}\n"
          "done = prepare_application('Homology', request, {})\n"
          "assert done['status'] == 'ok' and done['value']['native_params'] == ['Homology', request, {}]\n"
          "assert 'blast_evalue_cutoff' not in done['value']['native_params'][1]\n"
          "said = {item['code']: item['severity'] for item in done['diagnostics']}\n"
          "assert said['workspace_reference_unverified'] == 'qualification' and 'error' not in "
          'said.values()\n'
          "bad = prepare_application('Homology', dict(request, input_fasta_data='', output_file='a/b'), "
          "{'disable_preflight': True})\n"
          "assert bad['status'] == 'invalid' and bad['value'] is None\n"
          "errors = {item['code'] for item in bad['diagnostics'] if item['severity'] == 'error'}\n"
          "assert errors == {'selected_input_missing', 'output_basename_required', 'expected_integer'}",
 'runs': 'python',
 'seen_in': (('acquisition/bvbrc_application_definitions.py',
              'prepare_application (the severities, the value as the exact operands, the output-name check), '
              '_validate_parameters (every declaration of a name kept and checked, nothing defaulted), '
              '_check_application_inputs (the relations the definition leaves apart, run for the kept '
              'definition only), _parse_source (pairs first, duplicates recorded, the comma removals by '
              'recorded offsets), get_application_spec (the hash chain checked on every read) and '
              '_validate_envelope (what a supplied definition is checked for, and custody said as a '
              'qualification)'),
             ('acquisition/bvbrc_analysis_protocol.py',
              'validate_start_parameters, the shared check of the start parameters, a closed set returned as '
              'findings; prepare_rpc_request calls it on the third operand of start_app2, so the start '
              'parameters are checked again when the request is prepared'),
             ('acquisition/bvbrc_analysis_transport.py',
              'rpc() sends the native_params only inside a request that prepare_rpc_request accepts '
              'unchanged; the transport neither adds nor alters an operand'),
             ('jobs/bvbrc_job_route.py',
              '_homology_parameters builds the parameters, _homology_native calls '
              "prepare_application('Homology', parameters, {}) and refuses with the first diagnostic's code "
              'when the status is not ok; against the kept definition that first diagnostic is the '
              "qualification deployment_not_verified whenever the parameters reach the definition's checks, "
              'so the refusal names it and not the error that refused (of an ok request the route takes '
              'native_params and leaves the qualifications, which on the parameters it builds are the same '
              "on every request: the deployment, the two workspace references, the input's contents); "
              'native_params is the lighter check of the other applications, against '
              'forms/application_service_specs/original/<id>.json read with a plain parse')),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_protocol/RPCValidationError/a_refusal_names_each_problem_by_a_stable_code_and_a_path_and_repeats_nothing_it_refused.py',
               'how the findings are coded and located, and the other forms a refusal takes on this path'),
              ('acquisition/lessons/bvbrc_analysis_protocol/prepare_rpc_request/check_before_send_and_read_against_sent.py',
               'the request that carries these operands to the service, checked again before it is sent'),
              ('jobs/lessons/api_job_route/NcbiBlastUrlApi/what_belongs_to_one_service_is_one_entry_and_a_reply_is_checked_against_what_was_asked.py',
               "the route's table of applications, where this check serves one application and the lighter "
               'one the others'),
              ('acquisition/lessons/bvbrc_analysis_transport/BVBRCAnalysisClient/a_send_that_got_no_answer_is_unknown.py',
               'what is recorded once a checked request is sent and no usable answer comes back'))}
