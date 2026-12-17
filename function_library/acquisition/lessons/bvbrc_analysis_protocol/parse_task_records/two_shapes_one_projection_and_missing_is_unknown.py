LESSON = {'topic': 'Reading task records that come in two shapes into one set of fields, keeping what each shape '
          'called things, and treating a task that was not returned as unknown',
 'use_when': 'reading what a service says about jobs it was asked to start or asked about (a receipt on '
             'submission, a map of task states on polling), where the same fact is named differently by each '
             'call and a missing task must not be taken for a failed or a finished one',
 'files': ('task.py',),
 'says': 'The point: parse_task_records gives one row shape for two native shapes, chosen by operation. A '
         '"start_app2" receipt is one record and its fields are id, application_id, state_code and params '
         '(the parameters as one serialized string). A "query_tasks" reply is a map from the task\'s id to a '
         'record whose fields are id, app, status and parameters (an object). Each row has task_id, '
         'application_id, native_state, parameters, the times, the storage location and the output path and '
         'file, plus the name of the native field the state and the parameters were read from (state_field, '
         'parameters_field), the map key, the position, the whole native record and its diagnostics. The '
         'result is {status, records, native, diagnostics}; the status is ok with no diagnostic, partial '
         'when there are diagnostics and at least one valid row, invalid otherwise, and each row is ok or '
         'invalid.\n'
         '\n'
         'What it will not do: no submission time is taken from the request or from any clock, the elapsed '
         "time stays the service's own string, a state the reader does not know is kept as written and not "
         'mapped to a known one, and a field that is absent is None (the native record still shows absent '
         'against null). A task that was asked about and is not in the reply, or whose row in the reply has '
         'a diagnostic, is reported as "requested_task_not_returned" for the requested id; it is unknown, '
         'not failed and not completed. A reply row for a task that was not asked about is '
         '"unrequested_task_id". A map key must equal the decimal text of the record\'s own id; the id is '
         'kept in the form it came in, and requested ids are compared as text without removing leading '
         'zeros.\n'
         '\n'
         'What the caller does with it: the job route reads the state from native_state and compares it with '
         'its own table of states; a state that table does not hold is refused by the caller, not mapped '
         'here. The row is a projection that a later reader can check against native_record.\n'
         '\n'
         'When to use it: wherever one service names the same thing differently in a submit reply and a '
         'status reply and both feed one record. Pass requested_task_ids whenever the question was about '
         'particular tasks, so that an omission shows. Omit it where any returned task is wanted, as when '
         'reading a receipt.\n'
         '\n'
         'What it returns instead of raising: an operation other than the two, a requested-ids list that is '
         'not a list of task ids, or a value that is not an object each give an invalid result with one '
         'diagnostic.',
 'shows': 'from function_library.acquisition.bvbrc_analysis_protocol import parse_task_records\n'
          '\n'
          "value = {'5': {'id': 5, 'app': 'A', 'status': 'queued', 'parameters': {}}}\n"
          "parsed = parse_task_records(value, operation='query_tasks', requested_task_ids=[5, 6])\n"
          "assert parsed['status'] == 'partial'\n"
          "assert parsed['diagnostics'][0]['code'] == 'requested_task_not_returned'\n"
          "assert parsed['records'][0]['native_state'] == 'queued' and parsed['records'][0]['state_field'] "
          "== 'status'",
 'runs': 'python',
 'seen_in': (('jobs/bvbrc_job_route.py',
              'submit() reads the receipt with operation start_app2 and takes the task id and native state; '
              'status() reads query_tasks with the one requested id and refuses a reply that is not ok'),),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_protocol/prepare_rpc_request/check_before_send_and_read_against_sent.py',
               'the whole protocol path this reading is one step of, from the checked request to the decoded '
               'reply'),
              ('acquisition/lessons/bvbrc_analysis_protocol/parse_workspace_records/tie_each_row_to_what_was_asked_by_identity_not_order.py',
               'the sister reading for file-store replies, where rows are tied to what was asked by path or '
               'identifier and never by order'),
              ('jobs/lessons/api_job_route/NcbiBlastUrlApi/what_belongs_to_one_service_is_one_entry_and_a_reply_is_checked_against_what_was_asked.py',
               "the job route's table that maps the service's own states, as read here, to its own, and "
               'refuses a state the table does not hold'))}
