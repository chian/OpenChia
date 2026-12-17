LESSON = {'topic': 'A fetched reply is kept as it came, beside a list of coded issues with pointers, never repaired; '
          'only a snapshot that is not the reply to this request is refused; and the variations by what the '
          'service answers',
 'use_when': "an Episode's tool keeps a public service's reply (one JSON record, a list of rows, an XML "
             'document or a table, several native formats) for later steps to judge, and the reply must stay '
             'exactly as received, good or bad, with everything wrong, cut short or unexpected in it named '
             'by code and place instead of fixed up or dropped',
 'files': ('task.py',),
 'says': 'Turn one fetched snapshot into one record that holds the reply as the service wrote it and, beside '
         'it, what was found when it was read: the request, the facts of the transfer (status, content type, '
         'whether the body was complete, the byte counts), how it parsed, and issues, each a code from a '
         'closed list with a pointer to where it shows. Nothing is renamed, dropped, chosen or repaired, and '
         'the record judges nothing: whether the reply is good enough is decided later, by the receipt and '
         'by the Episode that reads the record.\n'
         'Two kinds of wrong are kept apart. What the service or the transport did is an issue and the '
         'record is still made: a status outside 200 to 299, a body cut short, text that does not decode, a '
         "reply of the wrong shape, a service's own error message, a figure the transport did not report or "
         'reported oddly (stored as null with its issue, never filled in; in emdb, alphafold and rcsb a '
         'content type or byte count the transport did not report at all is null with no issue). A snapshot '
         'that is not the reply to this request raises ValueError and no record is made: another service, '
         'address or request, more bytes than max_bytes, a transport record that does not show a GET of that '
         "address, an artifact reference that is not 'artifact_' and the sha256 of the retained bytes. So a "
         'reply that failed is kept and described, and a reply is never saved under an identity it does not '
         'have. emdb, string, ucsc, ensembl and Entrez also require the transport record to show redirects '
         'not followed and a positive finite timeout; alphafold and rcsb leave that to the fetch, which sets '
         'them.\n'
         'Reading is strict so that what is kept is unambiguous: an object that repeats a name, NaN or '
         'Infinity, a number too large to be finite, or bytes that are not UTF-8 never become a value that '
         'silently drops or alters part of the reply.\n'
         'emdb is the plainest: one JSON object, parse_state object, non_object or decode_failed, '
         'native_json the whole reply. The variations, by what the service answers:\n'
         '- alphafold prediction: any JSON value; parse_state object, array, scalar, native_null or '
         'decode_failed, so a reply that is the JSON value null is told apart from one that did not decode.\n'
         '- rcsb entry: the whole reply stays only as the artifact; the record carries one row for each '
         'field asked, in the order asked, each present, native_null, missing or unavailable. Null and '
         'absent are kept apart, and only an absent field is an issue. Use it when a few named parts of a '
         'record matter and the rest is kept for whoever looks closer.\n'
         '- string: a list of rows. The root must be an array (else the representation is invalid); every '
         'row is checked on its own against the question (the lesson on the answer to the question); a '
         'faulty row makes the representation partial and every row stays; an empty list is complete. Its '
         "reading also refuses a nonzero number that would read as zero (its comment: float() 'can silently "
         "turn a nonzero native token into zero').\n"
         '- ensembl: XML or a table, kept as the native text and as a tree that keeps comments and '
         'processing instructions, or as lines each with its number, text, ending, cells and role. Two '
         'grades are kept apart: native_response_state says what the service sent (data; error when it sent '
         'its own diagnostic, which is kept as the answer; invalid; unavailable) and representation_state '
         'says how well it could be read (complete, partial, invalid); transfer issues change neither. A '
         "document with a DOCTYPE is refused, not expanded. The table's completion line '[success]' must "
         'appear exactly once with no row after it, so a complete empty table is told apart from a cut one.\n'
         '- ucsc: the JSON stays plain while that loses nothing, and becomes a tagged tree (members in '
         'written order, numbers as the digits written) only when a name repeats or a number cannot be held '
         'exactly (more than sixteen digits, above 2 to the 53rd less one, or not printing back as written), '
         "and then every number is carried as its token. Its comment: 'Larger integers remain exact native "
         "tokens rather than relying on consumers' IEEE-754 integer precision. This changes representation, "
         "never data coverage.' A reply in the service's error envelope is native_response_state error and "
         "is checked no further. A repeated name, a number held as a token, the service's error, the cap "
         'reached and a qualified count scope are qualifications: they stay in the issues and do not make '
         'the representation partial.\n'
         '- Entrez: always a tagged tree, for JSON, XML and GenBank alike, every node reachable by a '
         'pointer, numbers kept as tokens, the native text kept beside it. One reader for each native format '
         'locates the records the reply holds and the identity each carries, all giving the same record '
         'shape (records, population, associations, issues), so later steps count and find records without '
         'knowing the format. A reader guesses at nothing: an unexpected root is kept with an issue and no '
         'records, and a failure to read leaves no document and the state unknown; GenBank text that holds '
         'no record is such a failure, not an empty reply. An XML doctype is kept as a declaration of the '
         'document, where ensembl refuses one. A JSON reply that carries XML inside a string (the sra fields '
         'ExpXml and Runs) has it read as a document of its own beside the untouched string, with '
         'associations naming the accessions found and where; a fragment that does not read is an issue, not '
         'a guess.\n'
         'So a repeated name is held in one of three ways, and a designer picks by how the reply will be '
         'judged: the reply is refused as undecodable (emdb, alphafold, rcsb, string: one record or one list '
         'per request, judged later by a few fields); kept as plain JSON that becomes a tree only when it '
         'must (ucsc: a reply with no repeated name and no long number is read as ordinary JSON); always a '
         'tree (Entrez: replies of several formats whose exact form is read by pointer).\n'
         'A reply is never taken for everything that exists. string, ucsc and ensembl write '
         "population_coverage 'selected_response_only'; ensembl's matching_population_count is null and "
         "native_pagination 'not_exposed'; Entrez counts its population as native record occurrences in the "
         'reply that was selected, with the same coverage word. ucsc keeps each count the service reports '
         'with what it counts (returned items, returned chromosomes, the assemblies of the registry, covered '
         'bases for a bigWig track, whole-track records for a listed set of track types, unspecified for any '
         'other; a schema reply that says its table is split or its data protected has its count marked '
         "unspecified, with native_count_scope_qualified) and reads the service's own cap: reached, not "
         'reached, not reported, invalid or ambiguous, and a 206 status that does not say the cap was '
         'reached is an issue. A reply cut at the cap asked for is literal data, not a fault, and nothing in '
         'the record says it is all there is.\n'
         "Fixed numbers: 100 to 599 as a status and 200 to 299 as success are the protocol's; sixteen digits "
         'and 2 to the 53rd less one are what a floating-point number holds exactly; the lists of track '
         'types are labels for what a count means. None takes a decision from an Episode.',
 'shows': 'import hashlib, json\n'
          'from urllib.parse import urlencode\n'
          'from function_library.acquisition.structural_homology_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition.gene_context_evidence_acquisition import SourceSnapshot as '
          'GeneContextSnapshot\n'
          'from function_library.acquisition.emdb_acquisition import emdb_entry_url, emdb_entry_result\n'
          'from function_library.acquisition.string_acquisition import provider_request_spec, '
          'provider_value\n'
          '\n'
          'def transport(url, body, limit, status=200):\n'
          '    return {"request": {"method": "GET", "url": url}, "request_policy": {"automatic_redirects": '
          'False,\n'
          '        "timeout_seconds": 30}, "status": status, "headers": {"content-type": '
          '"application/json"},\n'
          '        "body_complete": True, "observed_body_bytes": len(body), "declared_body_bytes": None,\n'
          '        "retained_body_bytes": len(body), "response_byte_limit": limit}\n'
          '\n'
          'asked = {"entry_id": "EMD-1234", "max_bytes": 1000}\n'
          'url = emdb_entry_url("EMD-1234")\n'
          'body = b"<html>gateway error</html>"\n'
          'snapshot = SourceSnapshot("emdb", url, asked, "t", body, "text/html", transport(url, body, 1000, '
          'status=502))\n'
          'kept = emdb_entry_result(snapshot, arguments=asked, source_ref="source_" + "a" * 24,\n'
          '    artifact_ref="artifact_" + hashlib.sha256(body).hexdigest())\n'
          'assert kept["parse_state"] == "decode_failed" and kept["native_json"] is None\n'
          'assert [issue["code"] for issue in kept["issues"]] == ["http_not_success", '
          '"invalid_native_json"]\n'
          '\n'
          'rows_asked = {"string_ids": ["9606.ENSP1", "9606.ENSP2"], "taxon_id": 9606, "required_score": '
          '400, "max_bytes": 1000}\n'
          'spec = provider_request_spec("public.string.network", rows_asked, '
          'string_caller_identity="my-tool")\n'
          'sent = spec["url"] + "?" + urlencode(spec["params"], doseq=True)\n'
          'rows = [{"stringId_A": "9606.ENSP1", "stringId_B": "9606.ENSP2", "ncbiTaxonId": 9606},\n'
          '        {"stringId_A": "9606.ENSP1", "stringId_B": "9606.ENSP9", "ncbiTaxonId": 9606}]\n'
          'body = json.dumps(rows).encode()\n'
          'snapshot = GeneContextSnapshot("string", spec["url"], rows_asked, "t", body, "application/json", '
          'transport(sent, body, 1000))\n'
          'value = provider_value("public.string.network", snapshot, artifact_ref="artifact_" + '
          'hashlib.sha256(body).hexdigest())\n'
          'assert value["native_json"] == rows and value["representation_state"] == "partial"\n'
          'assert value["issues"] == [{"code": "native_edge_outside_request", "pointer": '
          '"/native_json/1/stringId_B", "line_number": None}]\n'
          'assert value["population_coverage"] == "selected_response_only"',
 'runs': 'python',
 'seen_in': (('acquisition/emdb_acquisition.py',
              '_response (what is refused and what becomes an issue, side by side), _decode and '
              'emdb_entry_result: one object kept whole'),
             ('acquisition/alphafold_acquisition.py',
              'alphafold_prediction_value: any JSON value, native_null told apart from decode_failed'),
             ('acquisition/rcsb_acquisition.py',
              'rcsb_entry_result: rows for the fields asked, each with its state; the whole reply only as '
              'the artifact'),
             ('acquisition/string_acquisition.py',
              '_provider_content, _response_issues and _native_json: a list of rows, the transfer faults, '
              'the reading that refuses a nonzero number read as zero'),
             ('acquisition/ensembl_acquisition.py',
              '_parse, _qualify and _native_payload: XML or lines kept with two grades, the completion line, '
              "the population not claimed, the coordinates marked as the service's one-based inclusive ones"),
             ('acquisition/ucsc_acquisition.py',
              '_parse, _analyse and _number_value (plain or tree), _count and the cap in _qualify, '
              'ucsc_result_schema'),
             ('acquisition/ncbi_entrez_acquisition.py',
              '_native_entrez_result (one reader per format, one record shape), _xml and _sra_xml (a '
              'document inside a string), entrez_result_schema (the tagged tree)'),
             ('readers/native_json.py',
              'the reader that keeps members in order, duplicates and number tokens, for Entrez'),
             ('readers/source_json.py',
              'parse_json_value: the strict reader string uses, refusing repeated names and non-finite '
              'numbers'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'SourceSnapshot and parse_genbank, read by the Entrez record'),
             ('acquisition/experimental_activity_evidence_experimental_database_acquisition.py',
              'publish: a capture that failed or is incomplete is said as unavailable with its reason, never '
              'as an empty result'),
             ('acquisition/target_model_sources.py',
              'alphafold_model: the other design, which keeps no record of the reply: a 404 is not_found and '
              'any other reply it did not expect raises')),
 'leads_to': [('acquisition/lessons/ncbi_entrez_acquisition/validate_entrez_result/a_kept_record_is_trusted_as_far_as_it_can_be_derived_again_from_what_it_holds.py',
               'the check every such record passes when it is made and again when it is read, and how far '
               'each service can derive its record again'),
              ('acquisition/lessons/ncbi_entrez_acquisition/entrez_selected_identity_state/a_reply_counts_only_as_the_answer_to_what_was_asked_and_an_unsettled_identity_is_not_a_mismatch.py',
               'how the record compares the reply with the question, and why an identity the reply leaves '
               'open is not a mismatch'),
              ('acquisition/lessons/gene_context_evidence_data_acquisition_receipts/validate_acquisition_receipt/one_receipt_of_four_fields_for_every_service_naming_the_first_failure_from_the_services_own_list.py',
               'what is decided from the record afterwards: the four-field receipt and the one failure it '
               'names'),
              ('acquisition/lessons/ensembl_acquisition/ensembl_outcome_view/show_the_model_a_finite_view_and_keep_the_whole_reply.py',
               'what of a large kept reply a deciding model is shown, while the whole stays kept'),
              ('acquisition/lessons/emdb_acquisition/publish_emdb_entry_receipt/one_service_one_chain_the_reply_is_kept_before_it_is_judged_and_only_a_receipt_goes_back.py',
               'the chain this record is step 4 of, from the closed request to the four-field receipt the '
               'Episode is handed, and the two orders in which the record and the source are made')]}
