LESSON = {'topic': 'A request to a public service is a closed, checked record, everything sent is built from it '
          'alone, and the same record is kept with the reply and compared with it',
 'use_when': "an Episode's tool asks a public service a question (one record by its identifier, a list, a "
             'stretch of a genome, a search, a chain of questions) and what was asked must be fixed and '
             'checked before anything is sent, repeatable from the record, safe from a value that would '
             'change the address, and tied to the reply afterwards',
 'files': ('task.py',),
 'says': 'Make the request a record before it is a call. Every field is required and none other is allowed, '
         'so a request has no hidden default; types are strict (a boolean is not an integer, only finite '
         'numbers and plain JSON pass, text must encode as UTF-8); the validator returns a copy, so a caller '
         'cannot change a request after it was checked. Then build everything that is sent from the checked '
         'record and nothing else: the address, the parameters or body, the media type to accept, the byte '
         'limit, and follow_redirects false. An identifier that goes into an address is percent-encoded with '
         'no safe character, so it cannot add a path, a query or another host.\n'
         'max_bytes is a field of every request and has no default, and the fetch passes it on as the limit '
         "of what it retains. The host's fetch writes the checked record onto the snapshot as its request, "
         'and the record of the reply later requires the snapshot to be the reply to exactly that request, '
         'so what is kept says what was asked and a reply to any other request is refused. How the reply is '
         "tied back differs by service: emdb, alphafold and rcsb compare the snapshot's address and the "
         "transport's GET address with the address built; ucsc and ensembl compare the transport's address "
         'and its effective address, and ensembl also the POST body (by its base64 and sha256) and the '
         "Accept and Content-Type headers; Entrez requires the transport's request to hold exactly an "
         'address, a method and headers, with exactly one Accept equal to the media type, and the '
         "transport's byte limit to equal max_bytes.\n"
         "emdb is the plainest: {entry_id, max_bytes}, the id exactly 'EMD-' and digits, the address the "
         "service's root and the id. The id is also what the reply must say it is (the lesson on the answer "
         'to the question). The variations, each for a different kind of question:\n'
         '- alphafold: the prediction request is {identifier, max_bytes}; the file request holds no address '
         'at all, only the kept metadata source, a JSON pointer into it, the format and max_bytes, so a file '
         'is only ever fetched from what the service advertised (the lesson on advertised addresses).\n'
         '- rcsb: an entry request {entry_id, fields, max_bytes}, fields being distinct names from the seven '
         'the module can carry, and a file request {entry_id, file_format, max_bytes}. The address asks for '
         'the whole entry: fields choose what is read into the record, not what is downloaded. A design that '
         "must read another part adds it to the module's list.\n"
         '- string: four fields, and one rule that relates them: the number before the dot of every id must '
         'be the taxon_id, else the request is refused (molecular_provider_requested_taxon_conflict) rather '
         "than sent. The code fixes what is not the requester's choice: network_type 'functional', add_nodes "
         '0, the address of one named release. The caller identity is not a field: it travels in the '
         'address, and the record of a reply reads it back from the address actually sent (exactly one), '
         'builds the address again from the request and that identity, and requires the same text.\n'
         '- ucsc: a closed menu of read-only questions, each operation with its own operands, every operand '
         'written: one that may be absent is written as null, and null leaves the parameter out. A flag is '
         "sent as 1 when true and left out when false, so a false flag asks for the service's own default. A "
         'track is one track (a comma is refused), an interval is half-open with end greater than start, a '
         'hub address is checked for its parts.\n'
         '- ensembl: a question that needs steps is a chain of closed records (registry, datasets, '
         'configuration, gene_homologies), each after the first naming the source reference of the saved '
         'reply it rests on; ensembl_discovery_refs lists those references so the host can take them from '
         'its store before it acts. The homology step is a POST of a query document built from the record, '
         'its other attributes fixed in the code; the two sides must differ in dataset and in configuration '
         "reply. The module 'neither follows the native registry's URLs nor chooses species, aliases or "
         "follow-up queries': the Episode decides what to ask, the module makes the ask exact.\n"
         '- Entrez: three shapes by operation (search, summary, fetch); fetch exists only for the database '
         "and format pairs FETCH_FORMATS lists ('Unsupported fetch/database combinations are deliberately "
         "unexposed'), so a combination the service cannot give cannot be written; identifiers are checked "
         'against what their database accepts (numeric for a summary and for a gene or taxonomy fetch, '
         'exactly one run accession for an sra fetch). A fixed client name is sent with every request. No '
         'retry and no paging: a later page or a revised query is another request the Episode chooses.\n'
         'Choose by the question: one fixed request of one identifier is the emdb shape; several kinds of '
         'question to one service are one closed menu (ucsc, Entrez); a later question that means something '
         'only against an earlier reply is a chain (ensembl).\n'
         'Fixed numbers: max_bytes is at least 1, and at most 8 MiB in string, ucsc, ensembl and Entrez '
         "(MAX_RESPONSE_BYTES, MAX_BYTES); string asks 2 to 20 ids and a required_score of 0 to 1000; ucsc's "
         'max_items_output is at most 1,000,000; ensembl takes at most 100 gene ids a request and Entrez at '
         'most 100 ids or hits a request (MAX_IDS). They bound the size of one request and one transfer; '
         "within them which records, how many and how many bytes stay the Episode's, and a longer list is "
         'asked in more requests. The addresses, the id patterns and the suffixes belong to the services. '
         'None takes a decision from an Episode.',
 'shows': 'from function_library.acquisition.emdb_acquisition import emdb_entry_url, '
          'validate_emdb_entry_arguments\n'
          'from function_library.acquisition.string_acquisition import provider_request_spec, '
          'validate_provider_arguments\n'
          'from function_library.acquisition.ucsc_acquisition import ucsc_request_spec\n'
          '\n'
          'assert emdb_entry_url("EMD-1234") == "https://www.ebi.ac.uk/emdb/api/entry/EMD-1234"\n'
          'ok = {"entry_id": "EMD-1234", "max_bytes": 1000}\n'
          'assert validate_emdb_entry_arguments(ok) == ok\n'
          'for broken in ({"entry_id": "EMD-12/../x", "max_bytes": 1000}, dict(ok, max_bytes=True), dict(ok, '
          'extra=1), {"entry_id": "EMD-1"}):\n'
          '    try:\n'
          '        validate_emdb_entry_arguments(broken)\n'
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          '        raise AssertionError(broken)\n'
          'ask = {"string_ids": ["9606.ENSP1", "9606.ENSP2"], "taxon_id": 9606, "required_score": 400, '
          '"max_bytes": 1000}\n'
          'spec = provider_request_spec("public.string.network", ask, string_caller_identity="my-tool")\n'
          'assert spec["follow_redirects"] is False and spec["params"]["add_nodes"] == 0 and '
          'spec["max_bytes"] == 1000\n'
          'try:\n'
          '    validate_provider_arguments("public.string.network", dict(ask, taxon_id=10090))\n'
          'except ValueError as error:\n'
          '    assert str(error) == "molecular_provider_requested_taxon_conflict"\n'
          'else:\n'
          '    raise AssertionError("a taxon that disagrees with the ids was admitted")\n'
          'track = {"operation": "track", "genome": "hg38", "hub_url": None, "track": "gold", "chrom": '
          '"chr1", "start": 0,\n'
          '    "end": 100, "max_items_output": 5, "json_output_arrays": False, "max_bytes": 100000}\n'
          'assert "hubUrl" not in ucsc_request_spec(track)["params"] and "jsonOutputArrays" not in '
          'ucsc_request_spec(track)["params"]\n'
          'assert ucsc_request_spec({**track, "json_output_arrays": True})["params"]["jsonOutputArrays"] == '
          '1',
 'runs': 'python',
 'with': ('validate_emdb_entry_arguments',),
 'seen_in': (('acquisition/emdb_acquisition.py',
              'validate_emdb_entry_arguments and emdb_entry_url: one id and a byte limit; _response compares '
              'the snapshot with the address built'),
             ('acquisition/alphafold_acquisition.py',
              'validate_alphafold_prediction_arguments and alphafold_prediction_url; '
              'validate_alphafold_file_arguments, a file request that holds no address'),
             ('acquisition/rcsb_acquisition.py',
              'validate_rcsb_entry_arguments, validate_rcsb_file_arguments, rcsb_entry_url and '
              'rcsb_file_url: fields that choose what is read, a suffix chosen by the format'),
             ('acquisition/string_acquisition.py',
              'validate_provider_arguments (the taxon rule), provider_request_spec (what the code fixes) and '
              '_request_spec_from_url (the caller identity read back and the address made again)'),
             ('acquisition/ucsc_acquisition.py',
              'validate_ucsc_arguments and ucsc_request_spec: the closed menu, null operands left out, flags '
              'as 1 or absent'),
             ('acquisition/ensembl_acquisition.py',
              'validate_ensembl_arguments, ensembl_request_spec and ensembl_discovery_refs: the chain, each '
              'step naming the saved reply it rests on; _snapshot_response compares the body and headers'),
             ('acquisition/ncbi_entrez_acquisition.py',
              'validate_entrez_arguments, FETCH_FORMATS and entrez_request_spec: three shapes, only the '
              'supported combinations; _snapshot ties the reply to the spec'),
             ('tools/ncbi_entrez_tools.py',
              "ncbi_entrez_tool_contract: one request 'without redirects, retries, page traversal or "
              "follow-up requests', and 'Choose any revised query as a separate request'"),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'emdb_entry, rcsb_entry, rcsb_structure_file and alphafold_prediction: the fetch validates the '
              "record, builds the address from it and saves the record as the snapshot's request"),
             ('acquisition/gene_context_evidence_acquisition.py',
              'string_request, ucsc_request and ensembl_request: the same for the genome-context services'),
             ('acquisition/experimental_activity_evidence_experimental_database_acquisition.py',
              "_brenda_graph_query and request: a provider's query language wrapped as one fixed query whose "
              "only variable parts are the Episode's words, quoted as literals"),
             ('acquisition/api_bvbrc.py',
              'request_url: a search asked as one address, each value encoded whole and the operators left '
              'as the service reads them'),
             ('acquisition/gene_context_evidence_bvbrc_data_query.py',
              'validate_data_query and encode_native_query: a closed search request checked against the '
              'field table of the collection it asks'),
             ('acquisition/bvbrc_analysis_protocol.py',
              'prepare_rpc_request: a job call checked and returned exactly as it will be sent')),
 'leads_to': (('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'what is kept of the reply, and how a reply that is not the reply to this request is refused'),
              ('acquisition/lessons/alphafold_acquisition/resolve_alphafold_file_selection/ask_only_for_what_a_kept_reply_advertised_and_keep_a_fetched_file_by_its_bytes_unread.py',
               'a request whose address or operands come from an earlier kept reply, and the link to those '
               'bytes written down'),
              ('acquisition/lessons/emdb_acquisition/publish_emdb_entry_receipt/one_service_one_chain_the_reply_is_kept_before_it_is_judged_and_only_a_receipt_goes_back.py',
               'the chain this request is the first step of, from the fetch to the receipt the Episode is '
               'handed'))}
