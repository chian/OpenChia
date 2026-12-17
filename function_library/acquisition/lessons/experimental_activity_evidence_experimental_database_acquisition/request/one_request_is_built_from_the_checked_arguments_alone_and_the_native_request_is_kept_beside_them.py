LESSON = {'topic': "Build one public read request from the operation's checked arguments alone, refuse argument sets "
          "that contradict each other, and keep the Episode's arguments beside the provider's native request",
 'use_when': "writing the step that turns an Episode's chosen search or read of a public provider into a "
             'real request, for several providers with different address forms (a query string, a path, a '
             'posted body), and a failed answer still has to be kept as what the provider said',
 'files': ('task.py',),
 'says': "request(client, operation, arguments) first checks the arguments against the catalog's schema for "
         'that operation, then builds exactly one request for that provider, runs it through the client the '
         'registry passes in, and returns the captured response (a SourceSnapshot). It makes no other call, '
         'picks no result, retries nothing and follows no redirect. What the Episode wrote is what is sent: '
         'the query is passed to the provider as given, an identifier is placed in the address only after '
         'its pattern has been checked by the schema, and the BRENDA category names are turned into the '
         "provider's own table numbers.\n"
         '\n'
         'Each provider is built its own way inside the one function (a query string for the kinetics '
         'provider, the full-text pages and the structured query of the enzyme provider, a literal path for '
         'the compound-activity and assay providers, a posted body for the variant-effect search), and the '
         'snapshot that comes back is the same kind of thing for all of them. That is the point to copy when '
         'several providers are offered: one request function and one shape of capture, with only the '
         'address and parameters differing.\n'
         '\n'
         'Arguments the schema cannot judge one at a time are refused by name, with a coded ContractError, '
         'and nothing is repaired: a ChEMBL search must have a query, an accession or a target id; an '
         'accession belongs to the target collection and a target id to the assay collection; an organism '
         'filter belongs to the target collection; a PubChem section other than the results table cannot be '
         'narrowed to one substance (bioassay_sid_requires_results). An operation that is not in the catalog '
         'raises a KeyError when its schema is looked up, before anything is built; the coded '
         'experimental_database_provider_unknown stands after the provider branches and is not reached by an '
         'operation of the catalog.\n'
         '\n'
         'The capture carries two requests. replace() sets snapshot.request to {operation, arguments, '
         'native_request}: the operation the Episode chose, its arguments as it wrote them, and the '
         "provider's own parameters. The service is labelled experimental.<provider>. publish later refuses "
         'a snapshot whose operation or arguments differ from the ones it is publishing, so what is saved '
         'says what was asked and by what native request.\n'
         '\n'
         "What happens when the provider answers badly. A failure that carries the provider's response (an "
         'HTTP error status, a response over the byte limit, a redirect that was not followed) is raised by '
         'the client as an AcquisitionError with the snapshot attached. request catches it and returns that '
         'snapshot, with the comment "Retained HTTP failures and partial responses are published as such": '
         'the answer the provider gave is kept as a capture, and publish says it is unavailable and why. A '
         'failure with no response (a timeout, a missing client) has no snapshot and is raised again as it '
         'is.\n'
         '\n'
         'Every ChEMBL request and every PubChem BioAssay read is made through an installed command client '
         "(a path is built and handed to it) and the others by the registry client's direct HTTP call. The "
         "command client is also given max_items 10; the registry client's own comment is that such a "
         "client's compact preview is never parsed as full data, and what is kept and read is the complete "
         'response entity, captured under the byte limit.\n'
         '\n'
         'Fixed numbers. When the Episode leaves them out: limit 10, offset 0, page 1 (kinetics search), '
         'max_bytes 8 MiB; a read of MaveDB scores or counts defaults to a page of 100. These are practical '
         'sizes of a first look; the Episode can set each one in the call, and the description tells it to '
         'raise max_bytes after a reported capture limit, so no decision of the Episode is taken away. A '
         'kinetics read asks for one entry (pageSize 1); that is what a read of one entry is.',
 'shows': 'from function_library.acquisition.experimental_activity_evidence_acquisition import '
          'SourceSnapshot\n'
          'from '
          'function_library.acquisition.experimental_activity_evidence_experimental_database_acquisition '
          'import request\n'
          '\n'
          '\n'
          'class Client:\n'
          '    timeout = 90\n'
          '\n'
          '    def _http(self, service, url, params, media_type, **kwargs):\n'
          '        self.kwargs = kwargs\n'
          '        return SourceSnapshot(service, url, params, "now", b"{}", media_type, {"status": 200, '
          '"body_complete": True})\n'
          '\n'
          '\n'
          'client = Client()\n'
          'snapshot = request(client, "public.sabiork.read", {"entry_id": 100})\n'
          'assert snapshot.service == "experimental.sabiork"\n'
          'assert snapshot.request["operation"] == "public.sabiork.read"\n'
          'assert snapshot.request["arguments"] == {"entry_id": 100}\n'
          'assert snapshot.request["native_request"]["q"] == "EntryID:100"\n'
          'assert client.kwargs["follow_redirects"] is False\n'
          'for operation, broken in (("public.sabiork.read", {"entry_id": 0}),\n'
          '                          ("public.chembl.search", {"collection": "assay", "accession": '
          '"P00374"})):\n'
          '    try:\n'
          '        request(client, operation, broken)\n'
          '    except Exception as error:\n'
          '        assert type(error).__name__ == "ContractError"\n'
          '    else:\n'
          '        raise AssertionError(broken)',
 'runs': 'python',
 'seen_in': (('acquisition/sequence_homology_evidence_experimental_database_acquisition.py',
              'the same request function, taking its snapshot, error and schema checks from the sequence '
              'homology modules'),
             ('acquisition/evolutionary_history_evidence_experimental_database_acquisition.py',
              'the same request function, taking them from the evolutionary history modules'),
             ('tools/experimental_activity_evidence_tools.py',
              '_acquisition_request returns this request function with the client, operation and arguments, '
              'and the registry runs it'),
             ('tools/sequence_homology_evidence_tools.py', 'the same, importing the sequence homology copy'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              "the client's _http and _skill: what a byte limit, a refused redirect and a failure with a "
              'kept response look like before request sees them')),
 'leads_to': (('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/publish/a_response_is_kept_whole_as_a_source_with_its_outcome_and_unavailable_is_said_with_its_reason.py',
               "what is done with the capture this returns, a failed answer's included, and how unavailable "
               'is said with its reason'),
              ('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/request/a_providers_query_language_is_wrapped_as_one_fixed_query_with_the_episodes_words_quoted_as_literals.py',
               "the one operation whose query is composed by code, with the Episode's words quoted as "
               'literals'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/AcquisitionError/a_failed_lookup_is_a_code_that_carries_what_came_back_and_whether_anything_was_sent.py',
               'what the error a failure is raised as carries, and which failures bring a kept reply with '
               'them'))}
