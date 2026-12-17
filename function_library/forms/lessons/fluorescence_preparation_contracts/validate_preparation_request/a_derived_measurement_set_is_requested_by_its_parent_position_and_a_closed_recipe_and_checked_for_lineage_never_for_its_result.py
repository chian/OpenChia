LESSON = {'topic': 'A request to derive a measurement set from an earlier one names its parent by position among what '
          'was declared before it and its recipe from a closed set of methods, each with its own closed '
          'parameters, and is checked for lineage, never for the result',
 'use_when': 'defining the form in which an Episode asks for a prepared version of measured data (scaled, '
             'compensated, normalised, converted) to be made from data it has already declared, possibly in '
             'several steps one on another, so that every request is refused loudly before anything is run '
             'when it does not fit what is declared, and later parts of the plan can name what the steps '
             'will produce before it exists',
 'files': ('task.py',),
 'says': 'validate_preparation_request(request, input_domains=...) checks one step of preparation and gives '
         "back a deep copy of it. It reads no data and runs no preparation: the module's own statement is "
         'that the common sheet remains the only numerical scoring authority, and that these validators '
         'check identities and lineage, never rerun a native operation. The form says only which earlier '
         'data the new data comes from and by what named recipe; whether the recipe can be applied to the '
         'numbers is found by the code that carries it out, from the data, which reports its own failures.\n'
         "The request has five closed parts: its own key; the input, a kind ('event_input' or 'preparation') "
         'and an index; the output, which is the new measurement domain it will create (its key, a new '
         'source key, the sample it belongs to, its channels, and a comparison basis that may be null); the '
         'file that holds the recipe, named by its content hash; and the recipe itself (a fixed version '
         "text, a method from a closed set, and that method's parameters). Each part has exactly its named "
         'fields, no more and no fewer, so nothing is left implied and nothing is filled in by a default.\n'
         'The parent is a position, not a name. The caller passes input_domains, the ordered identities '
         '(key, source key, sample key, nothing more) the request may choose among, and the index picks one. '
         'The function does not use the kind to choose: the caller does, passing the original domains for '
         "'event_input' and the outputs of the requests listed before this one for 'preparation', and "
         "appending this request's output to the second list once it passes. Because each list holds only "
         'what was declared earlier, a step can only look back: a request that names a step not yet declared '
         "is refused as an index outside its list, and a chain of steps cannot loop. The function's "
         'docstring states the intent: the port never invents a future executed domain.\n'
         "What it checks against the parent: the list's keys are distinct, the index lies inside it, the "
         "output belongs to the parent's sample, and the output's key and source key are new among the list. "
         "The output's channels are checked as every channel is (key, ordinal, native name, label, unit and "
         'analyte), carry no origin field (the check treats them as observed; a channel carrying one is '
         'refused), must not be empty, have unique keys, and have ordinals that run 0, 1, 2 ... without a '
         'gap.\n'
         'The method decides the parameters. The scaling method (SCALE_METHOD) takes one parameter, '
         "metadata_policy, whose only allowed value is POLICY ('strict_present_fcs_metadata'): the policy is "
         'a checked part of the request, not a choice left open. The compensation method (COMPENSATE_METHOD) '
         'takes five: the file that holds the spillover matrix (by its hash), the position of the dataset in '
         "that file, which keyword ('spill' or 'spillover') names the matrix there, the comparison basis of "
         "the input the matrix is meant for (required here, where the output's own basis may be null), and "
         'the axes, a non-empty list that ties each label the matrix uses to a channel of the input by its '
         "native label, the input channel's key and its ordinal, each of the three unique over the axes. So "
         'the tie between the matrix and the channels is declared one to one in the request and not left to '
         'the order of anything. When a designer adds a kind of preparation, it gets its own method name and '
         'its own closed set of parameters in the same way. That the named channels exist in the parent and '
         'that the matrix holds those labels is checked by no form: the axes are not compared with the '
         "parent's channels anywhere in the declarations, so it is left to the code that reads the matrix.\n"
         "What the callers add, because the parent's channels and the whole graph are not handed to this "
         "function. The job check (add_preparation_declarations) requires every new key (the output's key, "
         "its source key, each output channel's key, and the request's own key) to be unused among "
         "everything declared so far and distinct from each other, except that the request's own key may "
         "equal its output's key (fluorescence_preparation_key_collision); the output's sample to be "
         "declared; and the output to have as many channels as the parent, each keeping the parent's "
         'ordinal, native name, label and analyte (fluorescence_preparation_channel_mismatch) and its unit '
         '(fluorescence_preparation_unit_mismatch), except that under the scaling method a channel whose '
         "native name is 'time', in any case, may change its unit. So a step cannot rename, reorder or drop "
         'the channels of its parent; it changes what the numbers are on the channels that are there. It '
         'then writes the prepared domain into the declared maps with its parent and a source of None, so '
         "the job's later checks treat it as declared: its chain of parents is walked back to its sample's "
         'primary domain, and threshold gates and intensity requests may name it and its channels, though it '
         'will exist only after the run. The report declarations rebuild the same chain from the same '
         'requests, in the same order, with this same function '
         '(fluorescence_native_report_contracts._context), repeating the sample, channel and unit checks '
         'under its own refusal code, invalid_native_report (the refusals of this function keep their own '
         "codes), and a narrower key rule (an output's domain, source and channel keys new within their own "
         "kind, the requests' own keys distinct from each other): a second place that must know the chain "
         'walks it again rather than trusting a copy. Every file a request names (the recipe file, the '
         "matrix file, the basis evidence files, an output channel's analyte file) must be among the job's "
         'support inputs, exactly. And a job that chooses a method must pin the software that method '
         'imports; the compensation method needs flowutils at exactly the version its name carries.\n'
         'Every refusal of this function raises FluorescenceContractError with the code '
         "'invalid_parameters', except a fault in the kind of a value inside an output channel, which the "
         "shared channel check refuses with 'invalid_channel'; a channel with a missing or extra field, "
         "repeated keys or a gap in its ordinals is still 'invalid_parameters'. So a malformed step is said "
         'to be malformed before any work starts. Use this shape where one derived step must be closed, '
         'refusable and testable with made-up values, and the real operation lives elsewhere and reports its '
         'own failures as data.\n'
         'Fixed values: the recipe version text, the two method names (each naming the library version that '
         'carries it out), the one metadata policy and the two keyword names are the closed vocabulary of '
         "the preparations the code can run; the 'time' exception is a fixed rule of the form; an index from "
         "0 and keys that are non-empty text without control characters are the form's own vocabulary. They "
         'set what can be asked for and take no decision from an Episode, which chooses which steps to ask '
         'for.',
 'shows': 'from function_library.forms.fluorescence_preparation_contracts import '
          'validate_preparation_request, SCALE_METHOD, COMPENSATE_METHOD\n'
          'from function_library.forms.fluorescence_event_contracts import FluorescenceContractError\n'
          '\n'
          "file = {'artifact_ref': 'artifact_' + 'b' * 64, 'sha256': 'b' * 64, 'size_bytes': 5, 'format': "
          "'json'}\n"
          "channel = {'key': 'c0', 'ordinal': 0, 'native_name': 'FL1', 'label': None, 'unit': 'a.u.', "
          "'analyte': None}\n"
          'scale = {\n'
          "    'key': 'scale1',\n"
          "    'input': {'kind': 'event_input', 'index': 0},\n"
          "    'output': {'key': 'd_scaled', 'source_key': 'src_scaled', 'sample_key': 'smp', 'channels': "
          "[channel], 'comparison_basis': None},\n"
          "    'recipe_file': file,\n"
          "    'recipe': {'version': 'fluorescence_preparation_recipe', 'method': SCALE_METHOD, "
          "'parameters': {'metadata_policy': 'strict_present_fcs_metadata'}},\n"
          '}\n'
          "originals = [{'key': 'd1', 'source_key': 's1', 'sample_key': 'smp'}]\n"
          'back = validate_preparation_request(scale, input_domains=originals)\n'
          'assert back == scale and back is not scale\n'
          '\n'
          "axes = [{'native_label': 'FL1', 'input_channel_key': 'c0', 'input_ordinal': 0}]\n"
          "compensate = dict(scale, key='comp1', input={'kind': 'preparation', 'index': 0},\n"
          "                  output=dict(scale['output'], key='d_comp', source_key='src_comp', "
          "channels=[dict(channel, key='c1')]),\n"
          "                  recipe={'version': 'fluorescence_preparation_recipe', 'method': "
          "COMPENSATE_METHOD, 'parameters': {\n"
          "                      'matrix_file': file, 'dataset_position': 0, 'keyword': 'spill',\n"
          "                      'input_domain_basis': {'key': 'basis1', 'evidence_file': file}, 'axes': "
          'axes}})\n'
          "outputs_so_far = [{'key': 'd_scaled', 'source_key': 'src_scaled', 'sample_key': 'smp'}]\n"
          'validate_preparation_request(compensate, input_domains=outputs_so_far)\n'
          '\n'
          'def code(request, domains):\n'
          '    try:\n'
          '        validate_preparation_request(request, input_domains=domains)\n'
          '    except FluorescenceContractError as error:\n'
          '        return error.code\n'
          "assert code(compensate, []) == 'invalid_parameters'\n"
          "assert code(dict(scale, output=dict(scale['output'], sample_key='other')), originals) == "
          "'invalid_parameters'\n"
          "assert code(dict(scale, output=dict(scale['output'], key='d1')), originals) == "
          "'invalid_parameters'\n"
          "assert code(dict(scale, recipe=dict(scale['recipe'], parameters={})), originals) == "
          "'invalid_parameters'\n"
          "assert code(dict(compensate, recipe=dict(compensate['recipe'], "
          "parameters=dict(compensate['recipe']['parameters'], axes=axes * 2))), outputs_so_far) == "
          "'invalid_parameters'\n"
          "assert code(dict(scale, output=dict(scale['output'], channels=[dict(channel, ordinal='0')])), "
          "originals) == 'invalid_channel'",
 'runs': 'python',
 'seen_in': (('forms/fluorescence_preparation_contracts.py',
              'validate_preparation_request and _request: the five closed parts, the parent picked by index '
              'from the list the caller hands in, the two methods each with its own closed parameters, and '
              'the one code invalid_parameters'),
             ('forms/fluorescence_event_contracts.py',
              'the shared checks it reuses for files, keys, channels and comparison bases (_file, _key, '
              '_channel, _basis) and FluorescenceContractError; the request to read events is the plainer '
              'sibling of this request'),
             ('forms/native_fluorescence_prepared_contracts.py',
              'add_preparation_declarations keeps the two lists, adds the job-wide key rule, the channel and '
              "unit keeping with the 'time' exception, and writes the prepared domain with a None source; "
              "validate_report_declarations then counts every key a preparation declared (the request's, its "
              "output's, its source's and its channels') as taken, so a report's keys cannot reuse them; "
              'validate_selected_software pins the software each chosen method imports'),
             ('forms/fluorescence_native_report_contracts.py',
              '_context walks the same chain again with this function, refusing what it adds with '
              'invalid_native_report and its own narrower key rule, so a report is declared against the same '
              'prepared domains'),
             ('forms/native_fluorescence_contracts.py',
              'PREPARATION_REQUEST_SCHEMA and the two recipe schemas give the same request as a schema of '
              'the job, with the method names written again as PREPARATION_METHODS; _required_support makes '
              'every file a request names a required support input; _definitions calls '
              'add_preparation_declarations before the joins')),
 'leads_to': (('forms/lessons/native_fluorescence_contracts/validate_fluorescence_job/a_bundle_of_declarations_is_checked_as_a_linked_graph_before_any_data_is_read.py',
               'the whole graph of a job that these steps extend, and the joins that then stand on prepared '
               'data'),
              ('forms/lessons/fluorescence_native_report_contracts/validate_report_input/a_number_of_an_outside_printout_is_declared_by_its_place_and_tied_to_the_one_meaning_its_format_gives_that_place.py',
               'the report declaration that stands on this chain'),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_software/the_software_a_run_uses_is_one_closed_record_carried_unchanged_and_grown_only_by_what_the_job_chose.py',
               'what choosing a method requires the job to pin'),
              ('forms/lessons/fluorescence_event_contracts/validate_event_input_request/one_module_holds_the_check_of_every_record_a_family_of_forms_passes_and_each_form_adds_only_its_own.py',
               'why a malformed request and bad data are refused in different words'))}
