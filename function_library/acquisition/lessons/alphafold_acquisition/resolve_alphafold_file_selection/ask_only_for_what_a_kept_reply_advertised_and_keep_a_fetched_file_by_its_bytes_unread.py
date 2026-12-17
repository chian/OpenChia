LESSON = {'topic': 'Ask a service only for what a reply already kept advertised, with the link from those bytes to '
          'the new request written down; and keep a fetched file by its bytes, unread',
 'use_when': 'a public service answers a first request with metadata or a listing that names the real data '
             '(a download address, a dataset, a column), so the next request must come from exactly what was '
             'advertised and be checkable against it later; or a data file is downloaded that a later step '
             'will open',
 'files': ('task.py',),
 'says': 'Take the next request only out of a reply that was kept as it came, and record which bytes it came '
         'from. resolve_alphafold_file_selection takes the original bytes of the prediction reply and the '
         'file request (the kept metadata source, a JSON pointer the caller gives, the format, max_bytes), '
         'decodes the bytes, follows the pointer to one string, checks it as an address, and returns it with '
         'an association: the metadata source, the metadata artifact (the sha256 of those exact bytes), the '
         'pointer, the address and the format. The fetch of the file is given only that association, checks '
         'it again against the request (alphafold_file_association_conflict otherwise) and fetches only its '
         'address, with no redirect followed. The check of the association does not read the metadata bytes '
         'again: it is as good as the selection that wrote it. The module says what it leaves to others: it '
         "neither acquires data nor establishes the Source's authority, the caller authenticates the "
         'original bytes before selecting, and native field names and the meaning of model and version stay '
         "uninterpreted; the pointer is the caller's, so no code here looks for a field by its name.\n"
         "The address is refused, never repaired, unless it is https, on one of the service's two official "
         'hosts, with no user, password or fragment, port 443 or none, no whitespace, control character or '
         "backslash, and a path /files/<name>.<suffix> whose suffix is the requested format's (pdb for "
         'pdb_3x_text, cif for pdbx_mmcif_text). A pointer that does not resolve, a repeated name or a '
         'non-finite number in the reply, or bytes that are not UTF-8 JSON, raise.\n'
         'The same rule without an address: validate_ensembl_discovery allows a later question only when the '
         'replies already kept advertise exactly once what it names (the mart in the registry, the dataset '
         'in the datasets listing, the gene filter and every column in the configuration); each of those '
         'replies is graded again and must be complete data with no issue; anything absent or doubled is '
         'refused with a code saying which. It returns the lineage of replies the question rests on and, for '
         "each column, the label the service will print, which the answer's header is later compared with. "
         "The module 'neither follows the native registry's URLs' and treats discovery evidence as "
         "'immutable input, not authority'. A shorter path: alphafold_model in target_model_sources reads "
         'the reply itself, requires exactly one entry, of the accession asked, passes its address through '
         'the same address check and fetches it; it keeps no association and returns the address beside the '
         'bytes and the values it read.\n'
         'A fetched file is kept by what it provably is and is not opened. alphafold_file_result and '
         'rcsb_file_result record the file as its artifact reference, sha256, byte length and format, '
         "checked by the library's file-identity form, with observed_identity always null and 'not_parsed'; "
         'the transfer facts and issues are those of any reply, so a bad status or a cut-short body is an '
         'issue of the record, not a missing record. Their receipts confirm the transfer only '
         "(rcsb_file_receipt's docstring: 'Confirm the selected transfer, without parsing structure "
         "identity'). The two differ in where the address comes from: rcsb builds it from the identifier and "
         'a suffix chosen by the format and fetches it as bytes (octet-stream); alphafold takes it from the '
         'advertisement, so its file record carries the association that ties the file to the reply that '
         'named it.\n'
         "Fixed numbers: port 443 and the host names are the service's public address; 64 hex digits for an "
         "artifact and 24 to 64 for a source are the form of the library's references. None takes a decision "
         'from an Episode.',
 'shows': 'import hashlib, json\n'
          'from function_library.acquisition.alphafold_acquisition import resolve_alphafold_file_selection\n'
          'from function_library.acquisition.structural_homology_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition import rcsb_acquisition as rcsb\n'
          '\n'
          'reply = json.dumps([{"pdbUrl": '
          '"https://alphafold.ebi.ac.uk/files/AF-P0A9Y6-F1-model_v4.pdb"}]).encode()\n'
          'arguments = dict(metadata_source_ref="source_" + "a" * 24, url_pointer="/0/pdbUrl",\n'
          '    file_format="pdb_3x_text", max_bytes=1000)\n'
          'chosen = resolve_alphafold_file_selection(reply, arguments=arguments)\n'
          'assert chosen["url"].endswith(".pdb")\n'
          'assert chosen["association"]["metadata_artifact_ref"] == "artifact_" + '
          'hashlib.sha256(reply).hexdigest()\n'
          'for elsewhere in (reply.replace(b"alphafold.ebi.ac.uk", b"example.org"), reply.replace(b".pdb", '
          'b".cif")):\n'
          '    try:\n'
          '        resolve_alphafold_file_selection(elsewhere, arguments=arguments)\n'
          '    except ValueError as refused:\n'
          '        assert str(refused) == "alphafold_advertised_file_url_invalid"\n'
          '    else:\n'
          '        raise AssertionError("an address the service did not advertise for this format was '
          'taken")\n'
          '\n'
          'asked = {"entry_id": "4HHB", "file_format": "pdb_3x_text", "max_bytes": 1000}\n'
          'url = rcsb.rcsb_file_url("4HHB", "pdb_3x_text")\n'
          'body = b"HEADER    OXYGEN TRANSPORT\\n"\n'
          'snapshot = SourceSnapshot("rcsb_pdb", url, asked, "t", body, "application/octet-stream", '
          '{"request": {"method": "GET",\n'
          '    "url": url}, "status": 200, "headers": {}, "body_complete": True, "observed_body_bytes": '
          'len(body),\n'
          '    "declared_body_bytes": None, "retained_body_bytes": len(body), "response_byte_limit": 1000})\n'
          'kept = rcsb.rcsb_file_result(snapshot, arguments=asked, source_ref="source_" + "a" * 24,\n'
          '    artifact_ref="artifact_" + hashlib.sha256(body).hexdigest())\n'
          'assert kept["file"]["byte_length"] == len(body) and kept["observed_identity"]["state"] == '
          '"not_parsed"\n'
          'assert rcsb.rcsb_file_receipt(kept)["data_ref"] == kept["file"]["artifact_ref"]',
 'runs': 'python',
 'with': ('alphafold_advertised_file_url', 'validate_alphafold_file_association'),
 'seen_in': (('acquisition/alphafold_acquisition.py',
              'resolve_alphafold_file_selection, alphafold_advertised_file_url and _advertised_file_url (the '
              'selection and the address check), validate_alphafold_file_association, alphafold_file_result '
              'and alphafold_file_receipt'),
             ('acquisition/rcsb_acquisition.py',
              'rcsb_file_url, rcsb_file_result and rcsb_file_receipt: a file whose address is built, kept by '
              'its bytes'),
             ('acquisition/ensembl_acquisition.py',
              'validate_ensembl_discovery, _registry_marts, _configuration_attribute and _one: a later '
              "question allowed only for what kept replies advertise once; the datasets' versions it returns "
              "are marked as the service's assembly or genebuild, not a release"),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'alphafold_structure_file: the fetch re-checks the association and requests only its address; '
              'rcsb_structure_file asks for bytes'),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              'validate_file_identity: the form the file part of a record must satisfy'),
             ('acquisition/target_model_sources.py',
              'alphafold_model: the shorter path, the same address check with no association kept'),
             ('acquisition/evolutionary_history_evidence_acquisition.py',
              "pmc_versions, pmc_files and pmc_asset: a source's catalog walked only through what its own "
              'listing advertised; the metadata is fetched only after the listing named it, and an asset '
              'only from an advertised address inside the public bucket and the version asked')),
 'leads_to': (('acquisition/lessons/emdb_acquisition/emdb_entry_url/a_request_is_a_closed_checked_record_and_everything_sent_is_built_from_it_alone.py',
               'the general rule this file request follows: every request to a public service is a closed, '
               'checked record, everything sent is built from it alone, and the reply is tied back to it'),
              ('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'how the reply that advertises the address is kept as it came beside its coded issues, which '
               'is what makes it safe to select the next request from'),
              ('acquisition/lessons/ncbi_entrez_acquisition/entrez_selected_identity_state/a_reply_counts_only_as_the_answer_to_what_was_asked_and_an_unsettled_identity_is_not_a_mismatch.py',
               'how a kept reply is compared with what was asked by the identity it states, the check that a '
               'file kept by its bytes and left unread does not make'),
              ('acquisition/lessons/target_model_sources/alphafold_model/a_model_of_a_sequence_from_its_exact_entry_or_predicted_and_read_alike.py',
               'the shorter path for a structure model: the advertising reply read at once, the same address '
               'check, no association kept, and the confidence worked out from the file'))}
