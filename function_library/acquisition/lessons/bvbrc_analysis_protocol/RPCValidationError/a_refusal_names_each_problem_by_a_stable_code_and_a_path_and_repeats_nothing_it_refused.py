LESSON = {'topic': 'A refusal names each problem by a short fixed code (and, where it can, a JSON path) and never '
          'repeats what it refused; the variations are whether every problem is gathered or the first one '
          'refuses, and whether a finding refuses at all',
 'use_when': 'designing what a checker gives back when a request, a form or a stored record is wrong, so '
             'that the code that called it can act on the finding without reading a sentence, can put it '
             'into its own refusal or record, and carries none of the refused content with it; deciding '
             'whether to raise or to return findings, whether to report one problem or all, and how to say '
             'what a check could not establish',
 'files': ('task.py',),
 'says': "The point: a finding is a short fixed word that names the relation that failed ('invalid_task_id', "
         "'expected_array', 'selected_input_missing'), with, where the checked thing is a nested value, a "
         'JSON path to the place it applies ($.params[0].paths, an item with its index in brackets). The '
         'message of a raised refusal is the code alone, and nothing the caller supplied is serialized into '
         'it. RPCValidationError shows the whole form: a ValueError that holds a copy of the findings, a '
         'list of {code, path}, takes its code from the first, and has that code as its message (its '
         'docstring: stable codes and paths and no serialized operands). Because the message is the code, a '
         'caller can put it inside its own refusal as it is: the reader of a kept MinHash request raises '
         'bvbrc_minhash_projection_invalid:native_request:<path>.request:<code>, and the job route raises '
         'bvbrc_blast_application_request_invalid:<code> from the first finding of the application check. '
         'The same {code, path} form is what the reply decoder and the record readers of this protocol '
         'return in their diagnostics.\n'
         '\n'
         'This holds on the whole path. The transport refuses a request it cannot send, at the first problem '
         "it meets, with a ValueError whose message is a code ('bvbrc_native_url_invalid', "
         "'bvbrc_download_byte_limit_required'), and when a send fails it keeps only the exception's type "
         "name as its diagnostic, not the exception's text. The application check's findings carry the "
         "definition's own values where they help (the allowed choices, the duplicated values, the "
         'declarations) and never a parameter value of the request.\n'
         '\n'
         'Three variations, each in this library, and what each gives:\n'
         '- Gather every problem, then refuse once. prepare_rpc_request collects all it finds before '
         'raising, so one refusal shows every problem of the request. Its findings have no severity: what it '
         'cannot establish (whether an object exists, a type is available, the login may act; its docstring '
         'names these) is not said in its output at all. The first finding still gives the code; a caller '
         'that passes on only error.code or the first diagnostic passes on one problem of several. From a '
         'check with severities the first diagnostic need not even be an error: against the kept definition '
         'the application check puts the qualification deployment_not_verified first whenever the parameters '
         "reach the definition's checks, so the job route's refusal "
         'bvbrc_blast_application_request_invalid:<code> names that qualification and not what refused. A '
         'caller that passes on one code of such a check takes it from the errors.\n'
         '- Gather and return, never raise, with a severity. prepare_application returns {status, value, '
         'diagnostics}, each finding an error (refused) or a qualification (could not be established: '
         'whether a workspace reference resolves, the deployed application); only errors make it invalid. '
         'decode_rpc_response returns its findings too, with status ok or invalid, and the two record '
         'readers theirs with ok, partial (findings beside at least one good row) or invalid. Returning is '
         'what lets a finding that refuses nothing be said at all; the phylogeny contracts do the same for a '
         'recorded association finding (diagnostic(): severity qualification, its code prefixed '
         'phylogeny_).\n'
         '- The first failure refuses, by its code alone. The small exact checks of '
         'calculations/phylogeny_calculation_contracts.py are built of require(condition, code), which '
         "raises ValueError('phylogeny_' + code); shape says a value is a real dict whose keys are exactly "
         'the set given (a record is closed, so a field added later must be added to the check); integer '
         'takes a real int at or above a minimum, 0 unless said, so a boolean is refused; number an int or a '
         'finite float; text a real string, empty only when allowed; sequence a list when stored and a list '
         'or tuple when only passed; unique_indices and strings add that no entry repeats; digest exactly 64 '
         'lower-case hexadecimal characters, the form of a sha256. A long check then reads as a list of '
         'relations and the refusal says which one failed. The data request check of the public search '
         'service (validate_data_query) raises a ContractError with its code at the first failure too, and '
         'is built so that its codes are specific: its schema of the shape is loosened where the '
         "collection's field table decides (any collection text, any filter operand), so that an unknown "
         'collection or an operand of the wrong type is refused afterwards with its own code '
         "('bvbrc_unknown_collection', 'bvbrc_filter_value_type_mismatch') and not with the one generic "
         'schema failure.\n'
         '\n'
         'What to watch when copying: a code is stable within its module, not across modules. The same '
         "plain-JSON finding is 'nonstring_json_key', 'not_plain_json' or 'recursive_or_too_deep_json' in "
         "the protocol and 'non_string_key', 'not_json_value' or 'cyclic_value' in the application check. "
         "Paths differ too: the protocol's plain-JSON check, its reply decoder and its record readers write "
         'every key in brackets with the key quoted ($["5"]), its checks of named fields write the name '
         'after a dot ($.params[0].recursive, $.start_parameters.workspace), and the application check '
         'writes a key after a dot when it is an identifier and in brackets otherwise. Code that compares '
         'findings from both reads both vocabularies.\n'
         '\n'
         'Fixed numbers: 64 hexadecimal characters is the length of a sha256 digest, and the minimum of 0 '
         'for an integer is that of a count or an index (callers raise it where the thing starts at 1); no '
         'Episode decision turns on them.',
 'shows': 'from function_library.acquisition.bvbrc_analysis_protocol import RPCValidationError, '
          'prepare_rpc_request\n'
          'from function_library.acquisition.bvbrc_analysis_transport import BVBRCAnalysisClient\n'
          'from function_library.calculations import phylogeny_calculation_contracts as c\n'
          '\n'
          'try:\n'
          "    prepare_rpc_request('Workspace.ls', [{'paths': 'nope', 'recursive': True}], request_id=1)\n"
          'except RPCValidationError as error:\n'
          "    assert str(error) == error.code == 'expected_integer_boolean' and 'nope' not in str(error)\n"
          "    assert [item['path'] for item in error.diagnostics] == ['$.params[0].recursive', "
          "'$.params[0].paths']\n"
          'try:\n'
          "    BVBRCAnalysisClient({'AppService': 'ftp://hidden.example/app'})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'bvbrc_native_url_invalid'\n"
          'try:\n'
          '    c.integer(True)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'phylogeny_integer_invalid'",
 'runs': 'python',
 'seen_in': (('acquisition/bvbrc_analysis_protocol.py',
              'RPCValidationError and prepare_rpc_request (every problem gathered, then one refusal coded by '
              'the first); validate_start_parameters, decode_rpc_response, parse_task_records and '
              'parse_workspace_records return the same {code, path} findings instead of raising'),
             ('acquisition/bvbrc_application_definitions.py',
              "_issue adds a severity and the definition's own values to each finding; prepare_application "
              'returns them and only an error makes the request invalid'),
             ('acquisition/bvbrc_analysis_transport.py',
              'each refusal before a send is a ValueError whose message is a code; a failed send keeps only '
              "the exception's type name"),
             ('calculations/phylogeny_calculation_contracts.py',
              'fail, require, shape, text, integer, number, sequence, unique_indices, strings, digest: the '
              'first failure refuses with phylogeny_<code>; diagnostic() is the recorded qualification'),
             ('acquisition/gene_context_evidence_bvbrc_data_query.py',
              'validate_data_query: a loosened schema first, then the field table, each refusal its own '
              'ContractError code at the first failure'),
             ('acquisition/sequence_homology_evidence_bvbrc_data_query.py',
              'the same data request check, for the other kind of evidence'),
             ('jobs/bvbrc_job_route.py',
              "_homology_native passes on the first finding's code inside its own; refusal() reads the "
              "transport's codes"),
             ('readers/sequence_homology_evidence_bvbrc_minhash_views.py',
              "a kept request is prepared again and a refusal's code is put inside the reader's own, with "
              'the path of the record'),
             ('readers/gene_context_evidence_bvbrc_minhash_views.py',
              'the same, for the other kind of evidence')),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_protocol/prepare_rpc_request/check_before_send_and_read_against_sent.py',
               'the protocol path this refusal belongs to: the request checked before it is sent and the '
               'reply read against what was sent'),
              ('acquisition/lessons/bvbrc_application_definitions/prepare_application/a_request_is_checked_against_the_services_own_kept_definition_chooses_nothing_and_says_what_could_not_be_checked.py',
               'the check whose findings carry a severity, an error or a qualification, and what it says it '
               'could not establish'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/AcquisitionError/a_failed_lookup_is_a_code_that_carries_what_came_back_and_whether_anything_was_sent.py',
               'the coded error of a call that went out, which carries the reply that came and says whether '
               'anything was sent'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'how the job route turns a coded error of the transport into its own failure, keeping what '
               'the service objected to'))}
