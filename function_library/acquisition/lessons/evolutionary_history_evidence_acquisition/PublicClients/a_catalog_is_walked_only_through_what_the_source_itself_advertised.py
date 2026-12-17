LESSON = {'topic': "Reaching a source's files by walking its own catalog: list the versions, list the objects of the "
          'version the caller picked, fetch only what that listing advertised, and choose nothing for the '
          'caller',
 'use_when': 'fetching articles, supplements and media from an open cloud archive whose layout is a listing '
             'of prefixes and objects; deciding whether a client may guess a file name, pick the newest '
             'version, or fetch a file that the listing did not name',
 'files': ('task.py',),
 'says': 'Three calls form the path. pmc_versions(pmcid) asks for one page of the listing of version '
         'prefixes for an article (the page size asked for is 1000 keys, and a continuation token continues '
         'the listing); it picks no version, so the highest number is not taken to be the newest or the '
         'preferred, since an object can change without a new prefix and the retrieval time and the digest '
         'of what was fetched are what identify the source used. pmc_files(prefix) takes a version prefix '
         'that the caller chose (a prefix of the exact form PMC<number>.<version>/ or ContractError), lists '
         "that version's objects, and fetches the version's metadata object only if its key (the prefix "
         'followed by the version name and .json) is among the objects of the page it just got. If the page '
         'was cut off and the key is not on it the answer is pmc_metadata_not_in_selected_listing_page; if '
         'the listing is whole and does not hold it, pmc_metadata_object_not_advertised; a listing that '
         'cannot be read is pmc_object_listing_invalid. None of these discards the listing: pmc_files '
         'returns a PmcFiles holding the listing snapshot, the metadata snapshot when there is one, and the '
         'error beside them, so an optional metadata failure leaves the listed files still usable. '
         'pmc_asset(original_uri, prefix) takes an address that the metadata advertised: it must be in the '
         'public bucket (as an s3 address or the https address of the same bucket), under the version '
         'prefix, with a well-formed md5 if one is given; the s3 form is converted to its https form, and '
         'the snapshot returned says in its request the original advertised address and the version prefix. '
         'The client checks only that the address is in the public bucket and under the prefix; that it is '
         'one the metadata advertised is for the calling tool to establish. The reading of the listing and '
         'the checking of the address are in the literature assets module of the copy (parse_listing, '
         'version, advertised_asset, metadata_assets). Use this wherever a catalog is the only honest way to '
         'know what files exist: a file name guessed from a title or citation can name something else, and a '
         'client that chose a version would be making a decision about which source counts. Where a source '
         'offers one fixed address per record (UniProt, Entrez), no catalog is needed and the one lookup is '
         'made directly. The page size of 1000 keys is the size of one listing page and no decision of an '
         "Episode turns on it; paging is by the caller's continuation token.",
 'shows': 'from function_library.acquisition.evolutionary_history_evidence_acquisition import PublicClients\n'
          'from function_library.records.evolutionary_history_evidence_domain import ContractError\n'
          '\n'
          'clients = PublicClients(ncbi_email=None)\n'
          'try:\n'
          '    clients.pmc_versions("12345")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "invalid_pmc_identifier"\n'
          'try:\n'
          '    clients.pmc_asset("https://example.org/file.pdf", prefix="PMC1.1/")\n'
          'except ContractError as error:\n'
          '    assert str(error) == "pmc_advertised_asset_outside_public_bucket"',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_assets.py',
              'BASE_URL, PMCID, PmcFiles, parse_listing, version, advertised_asset and metadata_assets: what '
              'the client checks each answer against'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'the same three calls, importing the literature assets of its own kind'),
             ('acquisition/gene_context_evidence_acquisition.py', 'the same three calls'),
             ('acquisition/sequence_homology_evidence_acquisition.py', 'the same three calls'),
             ('acquisition/structural_homology_evidence_acquisition.py', 'the same three calls')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               'how each of the three requests is sent and what its snapshot keeps'),
              ('literature/lessons/sequence_homology_evidence_literature_assets/PmcFiles/a_public_store_of_article_files_is_walked_only_through_what_it_lists_and_advertises.py',
               'the reading side of the same walk: each listing and advertised address checked into closed '
               'fields, and what is kept when one part fails'),
              ('acquisition/lessons/alphafold_acquisition/resolve_alphafold_file_selection/ask_only_for_what_a_kept_reply_advertised_and_keep_a_fetched_file_by_its_bytes_unread.py',
               'the same rule for the address of a structure file, with the link to the advertising reply '
               'written down'))}
