LESSON = {'topic': 'A kept record is checked by the same validator when it is made and when it is read, and is '
          'trusted as far as what it says can be derived again from what it holds; how far each service goes',
 'use_when': 'a record of a fetched reply is stored and read back later (by another Episode, a later go, a '
             'store), and a reader must be able to rely on its states and its list of problems without '
             'trusting whoever wrote them',
 'files': ('task.py',),
 'says': 'The function that builds a record ends by calling the validator, and the validator is what every '
         'later reader calls. It checks a closed form first (every field present, none extra, plain finite '
         'JSON, a boolean is not an integer, references of their fixed shape) and then derives again, from '
         'what the record holds, everything in it that can be derived, and demands equality. A record that '
         'passes was either built by this code or still says exactly what this code would say; it can differ '
         'from what it holds only by having been altered, and then it is refused.\n'
         "validate_entrez_result goes furthest, because the record keeps the reply's text: it encodes the "
         'text again, requires its length to be the bytes retained and its sha256 to be the artifact '
         'reference, rebuilds the whole record from the text, the request and the transfer facts with the '
         'very function that first built it, and accepts the record only if it equals the rebuilt one '
         '(ncbi_entrez_native_result_conflict otherwise). Records, population, associations, issues and '
         'states all come from the text, so none can say more than the reply said. The one case with no text '
         'is a reply that was not valid UTF-8; then the record must be exactly the unavailable shape (no '
         'document, no records, the capture issues followed by invalid_native_utf8, empty counts).\n'
         'The other services check as far as what they keep allows:\n'
         '- ensembl keeps the text too and does the same: hash and length against the artifact, parse and '
         'grade again, every derived field and the issue list compared. Its discovery is checked again in '
         'one of two ways: with the earlier replies given, the full check runs; without them, '
         'validate_ensembl_value checks only that the lineage descriptors fit the request and rebuilds '
         'nothing absent, while validate_ensembl_result requires the replies for any question but the '
         'first.\n'
         '- ucsc keeps the parsed reply, not the text: it rebuilds from the plain JSON or the tree the '
         'profile, the states and the issue list, and checks that the reply was held plainly or as a tree '
         'exactly as it had to be.\n'
         '- string recomputes, from the stored rows and the transfer facts, the representation state and the '
         "whole issue list in order, so issues removed, added or reordered, or 'complete' over a bad row, "
         'are refused.\n'
         '- emdb recomputes the identity issues from the stored JSON, requires http_not_success exactly when '
         'the status is known and not a success and response_incomplete exactly when the body is not known '
         'complete, requires transport_metadata_unavailable where the status or the completeness is null, '
         'and allows that issue on another figure of the response only where the figure is null.\n'
         '- alphafold ties issues and facts in both directions in the same way, the parse state to the '
         'stored value, and for a file the format to the request, the length to the bytes retained and the '
         'artifact to the sha256.\n'
         "- rcsb checks only how the record's fields relate: the rows are the fields asked in order, a row "
         "is present exactly when its value is not null, the identity's relation follows from the "
         'identifier. It does not tie the issues to the facts, so a record with status 404 and no issue '
         'passes; its receipt reads the response facts themselves first and the issue list after them.\n'
         'Where a value form exists (string, ucsc, ensembl), it carries observed_transfer, the declared '
         'length and the capture failure exactly as the transport wrote them, and the validator requires the '
         "record's own figures to be those when they are of the right kind and null otherwise: a strange "
         'statement of the transport is kept as it was said and not trusted. The record schemas of emdb, '
         "string, ucsc and ensembl, the value schemas of string and ucsc, alphafold's two prediction schemas "
         "and rcsb's entry schema carry an $id made from the hash of their own content, so a changed form is "
         "a different form by name; the file-record schemas of alphafold and rcsb, ensembl's value schema "
         "and Entrez's schema carry none.\n"
         'Use the full rebuilding where a record is a summary of a reply it also holds; keep the text (or '
         'the parsed reply) in the record when later readers must be able to check it without the store. '
         'Where a record holds a fact measured outside that it cannot be derived from, that fact needs its '
         'own check against its form.\n'
         "Fixed numbers: the reference lengths and the status ranges are the shapes of the library's "
         'references and of HTTP. None takes a decision from an Episode.',
 'shows': 'import copy, hashlib, json\n'
          'from urllib.parse import urlencode\n'
          'from function_library.acquisition.sequence_homology_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition import ncbi_entrez_acquisition as ncbi\n'
          'from function_library.acquisition.rcsb_acquisition import validate_rcsb_entry_result\n'
          '\n'
          'args = {"operation": "search", "database": "gene", "term": "kinase", "retstart": 0, "retmax": 5,\n'
          '    "native_format": "json", "max_bytes": 10000}\n'
          'spec = ncbi.entrez_request_spec(args)\n'
          'address = spec["url"] + "?" + urlencode(spec["params"])\n'
          'body = json.dumps({"esearchresult": {"count": "2", "retmax": "5", "retstart": "0", "idlist": '
          '["1", "2"]}}).encode()\n'
          'snapshot = SourceSnapshot(service="ncbi_entrez", url=address, request=args, retrieved_at="t", '
          'content=body,\n'
          '    media_type="application/json", transport={"request": {"url": address, "method": "GET",\n'
          '    "headers": {"Accept": "application/json"}}, "request_policy": {"timeout_seconds": 30, '
          '"automatic_redirects": False},\n'
          '    "status": 200, "headers": {"content-type": "application/json"}, "body_complete": True,\n'
          '    "observed_body_bytes": len(body), "retained_body_bytes": len(body), "declared_body_bytes": '
          'None,\n'
          '    "response_byte_limit": 10000})\n'
          'record = ncbi.entrez_result(snapshot, arguments=args, source_ref="source_" + "a" * 24,\n'
          '    artifact_ref="artifact_" + hashlib.sha256(body).hexdigest())\n'
          'assert ncbi.validate_entrez_result(record) == record\n'
          'forged = copy.deepcopy(record)\n'
          'forged["population"]["returned_record_count"] = 3\n'
          'try:\n'
          '    ncbi.validate_entrez_result(forged)\n'
          'except ValueError as error:\n'
          '    assert str(error) == "ncbi_entrez_native_result_conflict"\n'
          'else:\n'
          '    raise AssertionError("a forged count was accepted")\n'
          'loose = {"version": "rcsb_entry_result", "source_ref": "source_" + "a" * 24, "raw_artifact_ref": '
          '"artifact_" + "b" * 64,\n'
          '    "requested": {"entry_id": "4HHB", "fields": [], "max_bytes": 100},\n'
          '    "response": {"http_status": 404, "content_type": None, "body_complete": True, '
          '"retained_bytes": 2,\n'
          '        "observed_body_bytes": 2, "declared_body_bytes": None},\n'
          '    "parse_state": "object", "observed_identity": {"native_entry_id": "4HHB", "state": "present", '
          '"relation": "exact_literal_match"},\n'
          '    "values": [], "issues": []}\n'
          'assert validate_rcsb_entry_result(loose) == loose',
 'runs': 'python',
 'seen_in': (('acquisition/ncbi_entrez_acquisition.py',
              'validate_entrez_result ends in the comparison with _native_entrez_result, the builder '
              'entrez_result also uses'),
             ('acquisition/ensembl_acquisition.py',
              '_validate_ensembl_content and _native_payload (the one function both the grading and the '
              're-check call); _retained_discovery, the check when only descriptors are kept'),
             ('acquisition/ucsc_acquisition.py',
              '_validate_ucsc_content: the profile, states and issues rebuilt from the stored plain JSON or '
              'tree; validate_ucsc_value and the observed transfer'),
             ('acquisition/string_acquisition.py',
              '_validate_provider_content and validate_provider_value: states and issues recomputed in '
              'order, the observed transfer'),
             ('acquisition/emdb_acquisition.py',
              '_validate_response_issues and _native_issues: transfer issues tied to the facts, identity '
              'issues recomputed'),
             ('acquisition/alphafold_acquisition.py',
              '_validate_response_issues, _validate_prediction_content and validate_alphafold_file_result'),
             ('acquisition/rcsb_acquisition.py',
              'validate_rcsb_entry_result and validate_rcsb_file_result: relations between fields only'),
             ('calculations/hmmer_model_calculations.py',
              'validate_hmmer_probability_cell: the same acceptance, rebuilding a saved number from its own '
              'retained source, for three encodings of a model file')),
 'leads_to': [('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'the builders whose records these checks derive again'),
              ('acquisition/lessons/gene_context_evidence_data_acquisition_receipts/validate_acquisition_receipt/one_receipt_of_four_fields_for_every_service_naming_the_first_failure_from_the_services_own_list.py',
               'the receipt decided from a record these validators have passed: four fields, and the one '
               'failure it names, taken in a fixed order from the transfer to the reading, the identity and '
               'the fields')]}
