LESSON = {'topic': 'A reply counts only as the answer to what was asked: identity is read only from what the reply '
          'states, rows are tied to the question by what they name, an identity the reply leaves open is its '
          'own word and not a mismatch, and data is handed on only when the whole reply agrees',
 'use_when': 'a public service can answer with another record than the one asked for, a renamed, merged or '
             'retired one, rows that do not belong to the question, or a stretch of sequence of the wrong '
             'place or length, and a later step must know whether what was kept is the answer to this '
             'question without rejecting a reply for an identity it merely did not state',
 'files': ('task.py',),
 'says': 'Compare what the reply says it is with what was asked, using only roles the reply states in its '
         'own words. Rewrite no identifier, infer no replacement for a retired one, make no missing record, '
         'ask nothing further. Keep three outcomes apart: the reply states the identity asked (matched), the '
         'reply states another (mismatch), the reply does not settle it (unavailable); and say separately '
         'when nothing came back.\n'
         'entrez_selected_identity_state is the fullest form: one of matched, mismatch, unavailable and '
         "empty (the reply's returned count is 0; a search is only ever empty or unavailable). Its "
         "docstring: 'Unknown aliases and qualified historical mappings are unavailable identity, not "
         "disagreement.' Each database's roles are its own: for a summary, the member's name and the uid it "
         'reports (compared with leading zeros removed), and a gene summary carrying a status or currentid '
         "member is unavailable unless its name is exactly an id asked; for a gene fetch, the record's "
         'geneid, a record marked with a current id, a discontinue date or a status other than live being '
         'unavailable unless it is exactly an id asked; for taxonomy, the TaxId and the TaxIds listed as its '
         'aliases, so a secondary id matches through its alias; for protein and nuccore, the accessions and '
         'the gi, where a letter-case difference, a version the record does not declare, a name that is not '
         'accession-shaped and a number with no gi to compare are unavailable, and a mismatch is only an '
         "accession-shaped name that is none of them or a number that is not the record's gi; for an sra "
         'fetch, only the run asked for, other runs of its package being kept and no disagreement. Several '
         'records combine one way: any mismatch makes the whole a mismatch, all matched makes matched, '
         "anything else is unavailable. Rows are tied by what they name, not where they stand: a summary's "
         'members are compared with its own list of uids.\n'
         "What an unsettled identity does is the variation. In Entrez's retrieval check a mismatch fails the "
         'receipt for every database, but an unavailable identity is still an acquired reply the Episode may '
         'read, except for an sra fetch (anything but matched fails) and for snp summaries. '
         'alphafold_prediction_identity has the same three words (confirmed, conflict, unavailable) and '
         'fails the receipt on both conflict and unavailable: every row must state its uniprotAccession, a '
         'row with none is unavailable, one that differs is a conflict, and the renamed aliases entryId and '
         'modelEntityId contradict each other only when both are present, non-null and differ (its comment: '
         "'their absence/null is not such a conflict'). The docstring gives the circumstance: the prediction "
         "service 'is keyed on UniProt accession' and those fields are renamed aliases. So: where the "
         'service answers exactly the key asked and every row should state it, a row that does not is a '
         'failed acquisition; where the service resolves identifiers (aliases, versions, merges, retired '
         'records), unavailable stays its own word and the reply stays acquired for the Episode to weigh.\n'
         'The other services compare what they echo:\n'
         '- emdb and rcsb read the one identifier the reply carries (emdb_id; rcsb_id, read whether or not '
         'it was asked for) and compare it with the request letter for letter, case counting, so ask in the '
         'form the service writes. Missing, null and not-text are each named apart from differs; the receipt '
         'fails on any of them. In rcsb an rcsb_id field row that disagrees with the observed identifier is '
         'rcsb_request_conflict.\n'
         '- string checks every row on its own: both ids must be among those asked and the taxon the one '
         'asked. A row outside the question makes the record partial and fails the receipt, while every row '
         'stays kept.\n'
         '- ucsc compares the genome, hub address, track and chromosome the reply names with the request '
         '(missing, invalid and ambiguous named apart; where a tracks or track reply names no genome or '
         'track, the name of the container it answered under stands for it and the record says so under '
         'basis), the start and end as digit text so any length is exact, the orientation of DNA, and what '
         'the reply says it returned with what its container holds. ucsc_sequence_interval returns a stretch '
         "of DNA, for the host's reference importer, only when the whole reply agrees: the sequence "
         "question, decoded, complete, the service's answer data, the cap not reached, invalid or ambiguous, "
         'no transfer issue at all (stricter than its receipt, which lets a content type through), every '
         'echo equal, and the DNA made of nucleotide letters and exactly end minus start long; otherwise '
         'None, with the reply still kept (its docstring: missing or ambiguous identities, unexpected '
         "orientation and capture failures 'remain unavailable').\n"
         "- ensembl compares the table's header with the labels the kept configuration gave for each column "
         "asked, and each row's source gene with the genes asked.\n"
         "Fixed numbers: none; the accession and run patterns and the nucleotide letters are the services' "
         'naming.',
 'shows': 'import hashlib, json\n'
          'from urllib.parse import urlencode\n'
          'from function_library.acquisition.sequence_homology_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition.structural_homology_evidence_acquisition import SourceSnapshot '
          'as StructureSnapshot\n'
          'from function_library.acquisition import ncbi_entrez_acquisition as ncbi\n'
          'from function_library.acquisition.alphafold_acquisition import (alphafold_prediction_url, '
          'alphafold_prediction_value,\n'
          '    alphafold_prediction_identity)\n'
          '\n'
          'def gene_reply(asked, status_tag):\n'
          '    args = {"operation": "fetch", "database": "gene", "ids": [asked], "native_format": '
          '"gene_xml", "max_bytes": 10000}\n'
          '    spec = ncbi.entrez_request_spec(args)\n'
          '    address = spec["url"] + "?" + urlencode(spec["params"])\n'
          '    body = '
          '("<Entrezgene-Set><Entrezgene><Entrezgene_track-info><Gene-track><Gene-track_geneid>7157"\n'
          '        "</Gene-track_geneid>" + status_tag + '
          '"</Gene-track></Entrezgene_track-info></Entrezgene></Entrezgene-Set>").encode()\n'
          '    snapshot = SourceSnapshot(service="ncbi_entrez", url=address, request=args, retrieved_at="t", '
          'content=body,\n'
          '        media_type="application/xml", transport={"request": {"url": address, "method": "GET",\n'
          '        "headers": {"Accept": "application/xml"}}, "request_policy": {"timeout_seconds": 30, '
          '"automatic_redirects": False},\n'
          '        "status": 200, "headers": {"content-type": "text/xml"}, "body_complete": True,\n'
          '        "observed_body_bytes": len(body), "retained_body_bytes": len(body), '
          '"declared_body_bytes": None,\n'
          '        "response_byte_limit": 10000})\n'
          '    return ncbi.entrez_result(snapshot, arguments=args, source_ref="source_" + "a" * 24,\n'
          '        artifact_ref="artifact_" + hashlib.sha256(body).hexdigest())\n'
          '\n'
          'live = \'<Gene-track_status value="live"/>\'\n'
          'assert ncbi.entrez_selected_identity_state(gene_reply("7157", live)) == "matched"\n'
          'assert ncbi.entrez_selected_identity_state(gene_reply("1", live)) == "mismatch"\n'
          'retired = \'<Gene-track_status value="discontinued"/>\'\n'
          'assert ncbi.entrez_selected_identity_state(gene_reply("1", retired)) == "unavailable"\n'
          '\n'
          'def prediction(rows):\n'
          '    asked = {"identifier": "P0A9Y6", "max_bytes": 1000}\n'
          '    url = alphafold_prediction_url("P0A9Y6")\n'
          '    body = json.dumps(rows).encode()\n'
          '    snapshot = StructureSnapshot("alphafold", url, asked, "t", body, "application/json", '
          '{"request": {"method": "GET",\n'
          '        "url": url}, "status": 200, "headers": {}, "body_complete": True, "observed_body_bytes": '
          'len(body),\n'
          '        "declared_body_bytes": None, "retained_body_bytes": len(body), "response_byte_limit": '
          '1000})\n'
          '    return alphafold_prediction_value(snapshot, arguments=asked, artifact_ref="artifact_" + '
          'hashlib.sha256(body).hexdigest())\n'
          '\n'
          'assert alphafold_prediction_identity(prediction([{"uniprotAccession": "P0A9Y6", "entryId": '
          'None}])) == "confirmed"\n'
          'assert alphafold_prediction_identity(prediction([{"uniprotAccession": "Q00001"}])) == "conflict"\n'
          'assert alphafold_prediction_identity(prediction([{"uniprotAccession": None}])) == "unavailable"',
 'runs': 'python',
 'seen_in': (('acquisition/ncbi_entrez_acquisition.py',
              'entrez_selected_identity_state, _uid_identity, _genbank_identity and '
              "_sra_fetch_identity_state: each database's roles, and the comments that give the reason for "
              'each unavailable'),
             ('tools/ncbi_entrez_tools.py',
              '_retrieval_failure and _snp_response_identity_failure: mismatch fails for every database, '
              'unavailable only for an sra fetch and snp summaries'),
             ('acquisition/alphafold_acquisition.py',
              "alphafold_prediction_identity and alphafold_prediction_receipt: every row's accession, "
              'unavailable failing the receipt'),
             ('acquisition/emdb_acquisition.py',
              "_native_issues: the reply's emdb_id compared with the request"),
             ('acquisition/rcsb_acquisition.py',
              "rcsb_entry_result's observed_identity, and the rcsb_id row check in rcsb_entry_receipt"),
             ('acquisition/string_acquisition.py',
              "_native_qualification: each row's ids and taxon against the question"),
             ('acquisition/ucsc_acquisition.py',
              '_qualify: the echoes, the interval, the orientation and the counts; ucsc_sequence_interval: '
              'DNA handed on only when the whole reply agrees'),
             ('acquisition/ensembl_acquisition.py',
              "_qualify and _row_issues: the header against the labels, each row's source gene"),
             ('acquisition/bvbrc_analysis_protocol.py',
              'decode_rpc_response (a value only when envelope, id, status and result all agree with what '
              'was asked) and parse_workspace_records (for create, rows tied to the request by path or '
              'identifier, never by row order)')),
 'leads_to': [('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'the record these comparisons are made on, which keeps the reply whatever the word'),
              ('acquisition/lessons/gene_context_evidence_data_acquisition_receipts/validate_acquisition_receipt/one_receipt_of_four_fields_for_every_service_naming_the_first_failure_from_the_services_own_list.py',
               'where the words become a failed or an acquired receipt'),
              ('acquisition/lessons/bvbrc_analysis_protocol/parse_workspace_records/tie_each_row_to_what_was_asked_by_identity_not_order.py',
               "the same rule in a file store's replies: a row of a reply that comes in no fixed order is "
               'tied to the path or identifier asked, never to its place, and a request no row answers is '
               'said as not returned'),
              ('acquisition/lessons/alphafold_acquisition/resolve_alphafold_file_selection/ask_only_for_what_a_kept_reply_advertised_and_keep_a_fetched_file_by_its_bytes_unread.py',
               'a fetched file kept by its bytes, whose identity is not read at all')]}
