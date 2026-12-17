LESSON = {'topic': 'Reading file-store replies so that every row is tied to what was asked by its path or identifier, '
          'never by its place in the reply, and nothing is claimed about content that was not returned',
 'use_when': 'reading listings, object metadata, download addresses and creation results from a remote file '
             'store, where replies may be unordered, may add parent folders, may omit empty ones, or may be '
             'shorter than the request',
 'files': ('task.py',),
 'says': 'The point: parse_workspace_records reads the four operations of the store (ls, get, '
         'get_download_url, create) into rows, and for each row says which requested path or identifier it '
         'answers (request_index, or request_indices when there is more than one), with the whole native '
         'record and its diagnostics kept. Which way a row is tied depends on how the reply is shaped: get '
         'and get_download_url answer by position, so the row at a position is the answer for the request at '
         'that position, and a difference in count is "response_count_mismatch" with each missing request '
         'listed as not returned; create answers without order and may list ancestors, so a row is tied by '
         "comparing the paths and identifiers requested with the row's actual path or UUID, never by row "
         "order, and an ancestor that was not requested is tied to nothing; ls is a map from a folder's path "
         'to its rows, each kept with its map key and its position within that key, and a row answers a '
         'requested folder when it sits under it. A request tied to no row, for create, is '
         '"requested_object_not_returned": it is not read as a creation that failed, since the store leaves '
         'out a folder that already exists. For ls, a requested folder that matches no row raises no '
         'diagnostic, since the store may leave out the key of an empty folder. A request tied to two '
         'created rows is "ambiguous_created_object" on each of them, and a duplicated requested path keeps '
         'all its indices.\n'
         '\n'
         "What a row says and does not say: the metadata tuple has 12 fields and a thirteenth, the store's "
         "own error, is a diagnostic when it is not empty; the object's path is the parent path and the name "
         "joined with one separator; the store's UUID and its Shock address are kept as two different "
         'things; the size is what the store gave, and a folder of size zero does not show that it has no '
         'children. For get, content_kind separates not returned, null, inline text, a directory '
         "placeholder, an address of the store's file node and invalid (content that is not text), decided "
         'from the metadata (the Shock address in the metadata, not from the look of the text), and an '
         "address is never taken for the file's bytes. For get_download_url a row holds an address or null "
         'as given and neither the expiry nor the bytes are inferred. For get, a requested path written as a '
         'workspace UUID alias ("/_uuid/...") cannot be compared, since the reply carries no mapping for it: '
         'the row says "workspace_uuid_mapping_unavailable" and no match is guessed; in ls and create such a '
         'request matches no row.\n'
         '\n'
         'Why it is built so: create answers unordered and may add ancestors, ls may leave out the key of an '
         'empty folder, and a caller must examine the diagnostics and the associations before using a row. '
         'The job route reads the home listing with it and keeps only the row that is a folder named "home" '
         'on which the login has owner permission.\n'
         '\n'
         'When to use it: a store whose reply shape differs by operation and is not guaranteed in order. '
         'Where a reply is always an ordered list in step with the request, get shows the way: tie by '
         'position and check the count.\n'
         '\n'
         'Fixed numbers: an ls row or a get tuple holds 12 or 13 fields, a get reply holds 1 or 2 items '
         "(metadata, then content); these are the store's own shapes. The status of the result follows the "
         'same ok, partial, invalid rule as the task reader.',
 'shows': 'from function_library.acquisition.bvbrc_analysis_protocol import parse_workspace_records\n'
          '\n'
          "parsed = parse_workspace_records(['https://files.example/a/'], operation='get_download_url', "
          "requested_paths=['/u/home/a'])\n"
          "assert parsed['status'] == 'ok'\n"
          "assert parsed['records'][0]['request_index'] == 0 and parsed['records'][0]['download_url'] == "
          "'https://files.example/a/'\n"
          "short = parse_workspace_records([], operation='get_download_url', requested_paths=['/u/home/a'])\n"
          "assert short['diagnostics'][0]['code'] == 'response_count_mismatch'",
 'runs': 'python',
 'seen_in': (('jobs/bvbrc_job_route.py',
              '_home() reads the listing of the root with operation ls and keeps the one folder named home '
              'that the login owns; a later listing of the job folder is read with requested_paths'),),
 'leads_to': (('acquisition/lessons/bvbrc_analysis_protocol/prepare_rpc_request/check_before_send_and_read_against_sent.py',
               'the whole protocol path this reading is one step of, from the checked request to the decoded '
               'reply'),
              ('acquisition/lessons/bvbrc_analysis_protocol/parse_task_records/two_shapes_one_projection_and_missing_is_unknown.py',
               'the sister reading for task records, where a task asked about and not returned is unknown'),
              ('jobs/lessons/api_job_route/ApiJobRoute/a_job_at_an_outside_service_is_sent_once_asked_at_its_pace_and_fetched_once.py',
               'how the job route uses these rows: the one home folder it keeps, the job folder it creates '
               'and the result listing whose files it then reads one by one'))}
