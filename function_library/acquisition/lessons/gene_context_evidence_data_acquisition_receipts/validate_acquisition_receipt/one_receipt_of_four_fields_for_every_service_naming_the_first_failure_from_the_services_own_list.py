LESSON = {'topic': 'One receipt of four fields for every service, checked by one shared validator; each service gives '
          'it its own list of failure codes and names the first failure in a fixed order',
 'use_when': 'several fetching tools must each tell an Episode whether they acquired something, in one small '
             'form the Episode reads the same way for every source, which never claims data for a reply that '
             'went wrong and says in one named code why it did not arrive',
 'files': ('task.py',),
 'says': 'Every service hands back the same receipt: acquired, source_ref, data_ref, failure_code. One '
         'validator checks how the four relate: acquired true needs both references and no failure code; '
         'acquired false needs no data_ref and a failure code from the list the service passes in; '
         'source_ref may still be given on a failure, so a failure can name the reply that was kept. A '
         'failed receipt can therefore never carry data, and the receipt says nothing of what the data '
         "means: a richer account of the reply stays in the record kept beside it. The module's docstring "
         "draws the line: 'Provider adapters own their requests, native representations and failure codes. "
         "This module only validates the four-field receipt and its reference relationships.'\n"
         'acquisition_receipt_schema(failure_codes=...) gives the same form as a closed schema, marking '
         "source_ref and data_ref as references of the namespaces 'source' and 'artifact' and failure_code "
         "as null or one of the service's codes. A schema cannot say how the fields relate (it accepts an "
         'acquired receipt with null references), so the schema and the validator are built from the same '
         'list and used together. The validator is strict: exactly a dict of those four keys, a real '
         "boolean, references that match in full in ASCII ('source_' and 24 to 64 lowercase hex digits, "
         "'artifact_' and 64). A breach raises ContractError, a ValueError, carrying the one invalid code "
         'the service gave, with no word of which field failed. It looks in no store and does not say that '
         'the data is the right data or may be used.\n'
         "What a service owns: its list and four small functions. The list is '<service>_' plus each issue "
         "code of its record, the codes of its request conflicts, and the three codes the host's tools use "
         '(invalid_tool_input, data_acquisition_failed, data_acquisition_publication_incomplete), which no '
         'service module sets. Some lists hold more codes their modules do not set: emdb, alphafold and '
         'ensembl a <service>_saved_outcome_conflict, alphafold alphafold_file_metadata_not_received and '
         "alphafold_file_selection_conflict, string molecular_provider_empty_lookup; ensembl's list also "
         'holds the codes its own checks raise. <service>_receipt_schema and validate_<service>_receipt hand '
         'the shared pair that list (the invalid code is <service>_receipt_invalid); '
         'failed_<service>_receipt builds a validated failure from a code, so a code off the list raises '
         'instead of passing on; one more function decides the receipt from a validated record.\n'
         'The decision names one failure, the first in a fixed order: the transfer, then the reading, then '
         'the identity, then the fields or rows. So a reply with status 404 whose body also lacks an '
         'identifier fails as http_not_success; the rest stays in the record. The variation is in what is '
         'read first and in what is let through.\n'
         '- emdb and alphafold read the issue list in a fixed order of codes (http_not_success, '
         "transport_metadata_unavailable, response_incomplete, then emdb's reading and identity codes, "
         "alphafold's invalid_native_json); with none, they still refuse acquired when an observed or "
         'declared size, where given, differs from the bytes retained (response_incomplete); an observed '
         'size that was not reported passes. alphafold_prediction_receipt then asks the identity of every '
         'row (the lesson on the answer to the question); alphafold_file_receipt stops after the transfer.\n'
         '- rcsb reads the response facts first and requires the observed size: no status, no known '
         'completeness or no observed size is transport_metadata_unavailable; then the issues the facts '
         "cannot show (its comment: the record 'carries transport qualifications that cannot be "
         "reconstructed from its projected response fields, such as a bad limit'); then the reading, the "
         'identity, and the fields in the order asked, where a field the service wrote as null is available '
         'and an rcsb_id row that differs from the observed identity is rcsb_request_conflict; then any '
         'issue left. rcsb_file_receipt checks the transfer and then the first issue.\n'
         '- ensembl, string and ucsc share one order for the transfer, read from the response and '
         'observed_transfer: a missing status; a status outside 200 to 299 (http_redirect for 300 to 399, '
         'else http_not_success); a body not complete; a declared size or capture failure the transport gave '
         'in the wrong kind; a missing reported, observed or limit figure; a capture failure '
         "(response_byte_limit_exceeded when the provider's byte limit was the cause, else "
         'response_capture_failure); counts that disagree (transport_count_conflict); string and ucsc then '
         'also more bytes than the limit. Then the reply, and here each lets through what leaves the literal '
         'data true: ensembl names the first issue except content_type_mismatch; string the first row fault '
         'in row order, except a taxon written as text that equals the requested taxon, and never the '
         "content type (its comment: 'MIME is a retained qualification, not an identity or transfer "
         "assertion'); ucsc a decode error, then a service error envelope, then the first issue except "
         "native_item_cap_reached and native_count_scope_qualified (its comment: 'A cap bounds the selected "
         'response. These native qualifications neither establish a complete matching population nor '
         "invalidate literal data.'). ucsc's receipt reads neither the transfer issue list nor the reading's "
         'issues, so a content type is let through too, and a repeated member name or a number held as a '
         'token is not read at all, except that a repeated name the question needs (its container, an echoed '
         'identity) is named as an ambiguity of that field, which does fail. emdb, alphafold and rcsb record '
         'no content-type issue at all.\n'
         "- Entrez's receipt, in the tool file, has the same four fields but no closed list: its schema "
         'leaves failure_code as any text, the shared validator is not called, and the failure is the '
         "retrieval check's own code or the record builder's error text. Its retrieval check also fails a "
         'reply with status 206 or a Content-Range header (ncbi_entrez_unrequested_range_response), where '
         'ucsc reads 206 as the service saying it cut the reply at the cap asked for.\n'
         'A designer lets a qualification through when the data it marks is still literally true but partial '
         'or unusual (a content type, a cap, a qualified count): the receipt says acquired, the '
         'qualification stays in the record, and an Episode that must exclude such replies reads the record. '
         'The decision is automatic code, never a choice of an Episode.\n'
         'The two receipts files are the same code, made once for each kind of evidence: they differ in the '
         "docstring's wording and in the domain module ContractError is imported through (both give the same "
         'class). ensembl, string and ucsc bind the first; alphafold, emdb and rcsb the second.\n'
         "Fixed numbers: 24 to 64 and 64 hex digits are the lengths of the library's references; the status "
         "ranges are the protocol's. None takes a decision from an Episode.",
 'shows': 'from function_library.acquisition.gene_context_evidence_data_acquisition_receipts import '
          'validate_acquisition_receipt\n'
          'from function_library.acquisition.emdb_acquisition import emdb_entry_receipt, '
          'failed_emdb_receipt\n'
          '\n'
          'codes = ["x_http_not_success"]\n'
          'got = {"acquired": True, "source_ref": "source_" + "a" * 24, "data_ref": "artifact_" + "b" * 64, '
          '"failure_code": None}\n'
          'assert validate_acquisition_receipt(got, failure_codes=codes, invalid_code="x_receipt_invalid") '
          '== got\n'
          'failed = {"acquired": False, "source_ref": got["source_ref"], "data_ref": None, "failure_code": '
          '"x_http_not_success"}\n'
          'for bad in (dict(got, failure_code="x_http_not_success"), dict(failed, '
          'data_ref=got["data_ref"]),\n'
          '        dict(failed, failure_code="another_code"), dict(got, acquired=1)):\n'
          '    try:\n'
          '        validate_acquisition_receipt(bad, failure_codes=codes, invalid_code="x_receipt_invalid")\n'
          '    except ValueError as error:\n'
          '        assert str(error) == "x_receipt_invalid"\n'
          '    else:\n'
          '        raise AssertionError(bad)\n'
          'result = {"version": "emdb_entry_result", "source_ref": "source_" + "a" * 24,\n'
          '    "raw_artifact_ref": "artifact_" + "b" * 64, "requested": {"entry_id": "EMD-1", "max_bytes": '
          '100},\n'
          '    "response": {"http_status": 404, "content_type": None, "body_complete": True, '
          '"retained_bytes": 17,\n'
          '    "observed_body_bytes": 17, "declared_body_bytes": None}, "parse_state": "object",\n'
          '    "native_json": {"emdb_id": "EMD-2"},\n'
          '    "issues": [{"code": "http_not_success", "pointer": "/transport/status"},\n'
          '               {"code": "native_entry_id_differs_from_request", "pointer": "/emdb_id"}]}\n'
          'receipt = emdb_entry_receipt(result)\n'
          'assert receipt["failure_code"] == "emdb_http_not_success" and receipt["data_ref"] is None\n'
          'assert receipt["source_ref"] == result["source_ref"]\n'
          'try:\n'
          '    failed_emdb_receipt("some_other_failure")\n'
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          '    raise AssertionError("a code outside the service\'s list was accepted")',
 'runs': 'python',
 'with': ('acquisition_receipt_schema',),
 'seen_in': (('acquisition/gene_context_evidence_data_acquisition_receipts.py',
              'acquisition_receipt_schema and validate_acquisition_receipt: the shared form and its '
              'relations'),
             ('acquisition/structural_homology_evidence_data_acquisition_receipts.py',
              'the same code for the structure sources; only the docstring and the module ContractError '
              'comes through differ'),
             ('acquisition/emdb_acquisition.py',
              'EMDB_FAILURE_CODES, the three small functions, and emdb_entry_receipt: the issue codes in '
              'order, then the sizes'),
             ('acquisition/alphafold_acquisition.py',
              'ALPHAFOLD_FAILURE_CODES, _response_failure, alphafold_prediction_receipt (identity after the '
              'transfer) and alphafold_file_receipt (the transfer only)'),
             ('acquisition/rcsb_acquisition.py',
              '_receipt_response_failure (the facts first, the observed size required, then the issues the '
              'facts cannot show), rcsb_entry_receipt (reading, identity, fields) and rcsb_file_receipt'),
             ('acquisition/ensembl_acquisition.py',
              '_receipt_transfer_failure and ensembl_receipt: the shared transfer order, then the first '
              'issue except the content type'),
             ('acquisition/string_acquisition.py',
              '_receipt_response_failure and _receipt_native_failure: the shared transfer order, then the '
              'first row fault, with the taxon-as-text exception'),
             ('acquisition/ucsc_acquisition.py',
              '_receipt_transfer_failure and _receipt_native_failure: the shared transfer order, then the '
              'reply, letting the cap and a qualified count through'),
             ('tools/ncbi_entrez_tools.py',
              'ncbi_entrez_receipt_schema and _retrieval_failure: the four fields with a free-text failure '
              'code, and the 206 or Content-Range refusal')),
 'leads_to': (('acquisition/lessons/emdb_acquisition/publish_emdb_entry_receipt/one_service_one_chain_the_reply_is_kept_before_it_is_judged_and_only_a_receipt_goes_back.py',
               'the chain this receipt ends, and the references handed back beside it'),
              ('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'the record whose issues the receipt reads, which keeps what the receipt lets through'),
              ('acquisition/lessons/ncbi_entrez_acquisition/entrez_selected_identity_state/a_reply_counts_only_as_the_answer_to_what_was_asked_and_an_unsettled_identity_is_not_a_mismatch.py',
               'the identity checks that come after the transfer in the order a receipt names its failure'))}
