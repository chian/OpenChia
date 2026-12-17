LESSON = {'topic': 'One public service, one fetch chain: a closed request, one bounded fetch, the reply kept whatever '
          'it is, a record of the reply, and a four-field receipt that is all the Episode is handed',
 'use_when': 'designing the tool by which an Episode fetches from a public web service (one record, a list '
             'of rows, a table, a file), where the reply must be kept exactly as it came even when it went '
             'wrong and the Episode is to be handed only whether the data arrived and where it is kept',
 'files': ('task.py',),
 'says': 'Each public service is asked through one chain, built once for that service, in five steps. (1) '
         'The request is a closed, checked record, and everything sent is built from it alone (the lesson on '
         "the request). (2) The host makes one fetch under the request's byte limit with redirects not "
         'followed, and writes the checked request onto the snapshot it returns, an error snapshot included, '
         'so what is kept says what was asked. The Entrez fetch writes it only when the parameters the '
         'snapshot records equal the ones the request makes; otherwise it keeps the snapshot as captured '
         "(its comment: 'Never relabel its request') and the record then refuses it. (3) The reply's bytes "
         "are kept in the host's store whatever their outcome. (4) A record of the reply is made: the reply "
         'as it came beside a list of coded issues (the lesson on keeping a reply). (5) A receipt of four '
         'fields is decided from the record (the lesson on the receipt). The function that joins the steps '
         "returns the receipt and the references of what was kept: the source always, the reply's artifact "
         'only when the receipt says acquired. A reply that failed stays in the store for anyone who needs '
         "to read the service's own words, and the Episode is never handed a failed reply as data.\n"
         "Why the reply is kept before it is judged: the code's own comment, 'Custody preserves the literal "
         'response even when its selected-request join fails. A failed response never exposes its primary '
         "entity as acquired data.' The service modules do no input or output and hold no store: the "
         "registry is an argument, and keeping and authenticating the bytes is the host's ('The ordinary "
         "acquisition host retains and authenticates the bytes'; 'HTTP, Source custody, admission and "
         "receipts belong to the existing host'). A module supplies only what is particular to its service: "
         'the request, the record, the failure codes.\n'
         'The chain is built in two orders, and that is the variation.\n'
         '- The source first (publish_emdb_entry_receipt, publish_rcsb_request, and the Entrez publication '
         'in the tool file). The snapshot is registered as a source at once, under the requested identifier '
         "as its accession (the comment: 'accession retains the supplied request label, never a parsed file "
         "identity'). The record is then made from the selected arguments with that source's references; if "
         'it raises, because the snapshot is not the reply to this request, the receipt is '
         '<service>_request_conflict and still names the source. publish_rcsb_request first picks the entry '
         'path or the file path by the operation it is given. The Entrez publication registers with no '
         "accession, and its failure is the retrieval check's code or the builder's own error text.\n"
         '- The record first (publish_molecular_provider_request, publish_ucsc_request). The record is made '
         'in its value form, which has no source reference, from the request the snapshot itself carries. If '
         'that raises, the failure is <service>_request_conflict and a small failure witness (the service '
         'and address the snapshot names, and the failure code) is kept in place of the record; if the '
         "record's request is not the one that was selected, the failure is "
         '<service>_selected_request_conflict, named apart. The record or the witness is stored as a private '
         'artifact of its canonical JSON, and only then is the source registered, with that artifact beside '
         "the reply. The full address that was sent replaces the snapshot's address only when nothing "
         "conflicted (the comment: 'A full wire URI is substituted only after both observed and selected "
         "requests authenticate. A contradiction keeps the literal captured URI.'), and the source must hold "
         'the artifact whose digest the module computed, or the call raises.\n'
         'Take the second order when what was read of the reply is to be kept in the store beside the reply '
         'itself, with a mismatch between the request the reply answers and the request that was selected '
         'named as its own failure; the first keeps the bytes alone and makes the record from them with the '
         'source already named.\n'
         'The value form is why the second order is possible: a record is made before the source that names '
         "it exists ('The private evidence has no invented Source identity'), and "
         '<service>_result_from_value later adds the source reference, drops observed_transfer and writes '
         "the result's version, changing no other field, and checks the outcome as a result. string, ucsc "
         'and ensembl have both forms, the value carrying observed_transfer (the declared length and the '
         'capture failure exactly as the transport wrote them); alphafold has both forms without '
         'observed_transfer; emdb, rcsb and Entrez have the result form only. Where the source reference is '
         'already known when the reply is described, one form is enough: provider_result, ucsc_result, '
         'ensembl_result and alphafold_prediction_result build the result straight from the snapshot.\n'
         'One service adds a step: publish_ucsc_request, when the receipt says acquired and the question was '
         "the sequence question, gives the record its source and hands it to the registry's importer of "
         'reference sequences (its docstring: the optional reference publication grants no operand). '
         'alphafold and ensembl carry their records and receipts but no joining function: their joining is '
         "the host's.\n"
         'Fixed numbers: none in the chain; the limits of a request are in the lesson on the request.',
 'shows': 'import hashlib, json\n'
          'from function_library.acquisition.structural_homology_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition.emdb_acquisition import emdb_entry_url, '
          'publish_emdb_entry_receipt\n'
          '\n'
          'class Registry:\n'
          '    def _source(self, service, version, *, snapshot, accession, software_version):\n'
          '        return {"id": "source_" + "a" * 24, "artifact_ref": "artifact_" + '
          'hashlib.sha256(snapshot.content).hexdigest()}\n'
          '\n'
          'def fetched(entry_id, saved_request, body):\n'
          '    url = emdb_entry_url(entry_id)\n'
          '    return SourceSnapshot(service="emdb", url=url, request=saved_request, retrieved_at="t", '
          'content=body,\n'
          '        media_type="application/json", transport={"request": {"method": "GET", "url": url},\n'
          '        "request_policy": {"automatic_redirects": False, "timeout_seconds": 30}, "status": 200,\n'
          '        "headers": {"content-type": "application/json"}, "body_complete": True,\n'
          '        "observed_body_bytes": len(body), "declared_body_bytes": None, "retained_body_bytes": '
          'len(body),\n'
          '        "response_byte_limit": 1000})\n'
          '\n'
          'asked = {"entry_id": "EMD-1234", "max_bytes": 1000}\n'
          'body = json.dumps({"emdb_id": "EMD-1234"}).encode()\n'
          'receipt, kept = publish_emdb_entry_receipt(Registry(), asked, fetched("EMD-1234", asked, body))\n'
          'assert receipt["acquired"] and kept == [receipt["source_ref"], receipt["data_ref"]]\n'
          'other = {"entry_id": "EMD-9", "max_bytes": 1000}\n'
          'receipt, kept = publish_emdb_entry_receipt(Registry(), asked, fetched("EMD-9", other, body))\n'
          'assert receipt["failure_code"] == "emdb_request_conflict" and kept == [receipt["source_ref"]]\n'
          'assert receipt["data_ref"] is None',
 'runs': 'python',
 'seen_in': (('acquisition/emdb_acquisition.py',
              'publish_emdb_entry_receipt: the plainest chain, source first; its comment gives the reason '
              'for the order'),
             ('acquisition/rcsb_acquisition.py',
              'publish_rcsb_request: the same order, choosing the entry or the file path by the operation; '
              'its comment on the accession label'),
             ('acquisition/string_acquisition.py',
              'publish_molecular_provider_request and _failure_witness: the record first, the witness on a '
              'conflict, the selected-request check and the address substituted only when nothing '
              'conflicted; provider_value and provider_result_from_value: the two forms'),
             ('acquisition/ucsc_acquisition.py',
              "publish_ucsc_request: the same order as string, plus the reference handed to the host's "
              'importer for an acquired sequence; ucsc_value and ucsc_result_from_value: the two forms'),
             ('acquisition/alphafold_acquisition.py',
              'alphafold_prediction_value and alphafold_prediction_result_from_value: the two forms without '
              'observed_transfer; the receipts with no joining function'),
             ('acquisition/ensembl_acquisition.py',
              'ensembl_value and ensembl_result_from_value: the two forms; ensembl_receipt; no joining '
              'function'),
             ('acquisition/ncbi_entrez_acquisition.py',
              "entrez_result: the record the tool file's publication makes after registering the source"),
             ('tools/ncbi_entrez_tools.py',
              "request_ncbi_entrez names the snapshot's request by the selected arguments only when the sent "
              "parameters equal the spec's; publish_ncbi_entrez_request registers first and turns the "
              "builder's error into the failure code"),
             ('acquisition/structural_homology_evidence_acquisition.py',
              "_bounded_provider_get: the host's one fetch for emdb, rcsb and alphafold, redirects off, the "
              'checked request written onto the snapshot and onto an error snapshot'),
             ('acquisition/gene_context_evidence_acquisition.py',
              'string_request, ucsc_request and ensembl_request: the same fetch for those services'),
             ('acquisition/gene_context_evidence_data_acquisition_receipts.py',
              'the shared receipt the chain ends in'),
             ('acquisition/structural_homology_evidence_data_acquisition_receipts.py',
              'the same receipt for the structure sources'),
             ('records/gene_context_evidence_domain.py',
              'canonical: the text a kept record or witness is stored as')),
 'leads_to': (('acquisition/lessons/emdb_acquisition/emdb_entry_url/a_request_is_a_closed_checked_record_and_everything_sent_is_built_from_it_alone.py',
               'step 1, the closed request everything sent is built from'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               "step 2, the one bounded fetch: the bytes as they came, read under the request's limit, with "
               'the checked request written onto the snapshot'),
              ('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'step 4, the record of the reply beside its coded issues'),
              ('acquisition/lessons/gene_context_evidence_data_acquisition_receipts/validate_acquisition_receipt/one_receipt_of_four_fields_for_every_service_naming_the_first_failure_from_the_services_own_list.py',
               'step 5, the four-field receipt and the order in which it names a failure'),
              ('acquisition/lessons/ncbi_entrez_acquisition/validate_entrez_result/a_kept_record_is_trusted_as_far_as_it_can_be_derived_again_from_what_it_holds.py',
               'how a kept record is trusted when it is read again, by deriving it again from what it '
               'holds'))}
