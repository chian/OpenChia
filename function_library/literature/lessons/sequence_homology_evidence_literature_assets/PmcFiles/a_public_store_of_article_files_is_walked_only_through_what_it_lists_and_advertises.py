LESSON = {
    "topic": "A public store of article files is walked only through what it lists and advertises: versions, then the "
             "files of the version the Episode chose, then one listed or advertised file; nothing ranks the versions, "
             "no address is made up, and a part that cannot be read comes back as an error beside what was kept",
    "use_when": "offering an Episode the files of a published article (full text, figures, supplements) from a public "
                "object store that keeps several versions under one identifier and lists its own contents; deciding "
                "whether a client may pick the newest version, guess a file name or follow an address the store did "
                "not list; keeping what was fetched when a later listing, metadata object or address is malformed",
    "files": ("task.py",),
    "with": ("parse_listing", "version", "advertised_asset", "metadata_assets"),
    "shows": (
        "from function_library.literature.sequence_homology_evidence_literature_assets import (\n"
        "    PmcFiles, advertised_asset, metadata_assets, parse_listing, version)\n"
        "\n"
        "versions = parse_listing(\n"
        "    b'<ListBucketResult xmlns=\"http://s3.amazonaws.com/doc/2006-03-01/\"><Prefix>PMC1.</Prefix>'\n"
        "    b'<IsTruncated>false</IsTruncated><CommonPrefixes><Prefix>PMC1.1/</Prefix></CommonPrefixes>'\n"
        "    b'<CommonPrefixes><Prefix>PMC1.2/</Prefix></CommonPrefixes></ListBucketResult>')\n"
        "assert versions['version_prefixes'] == ['PMC1.1/', 'PMC1.2/'] and versions['truncated'] is False\n"
        "records = [version(prefix, pmcid='PMC1') for prefix in versions['version_prefixes']]\n"
        "assert [record['version'] for record in records] == [1, 2]\n"
        "chosen = records[0]\n"
        "files = parse_listing(\n"
        "    b'<ListBucketResult xmlns=\"http://s3.amazonaws.com/doc/2006-03-01/\"><Prefix>PMC1.1/</Prefix>'\n"
        "    b'<IsTruncated>true</IsTruncated><NextContinuationToken>t</NextContinuationToken>'\n"
        "    b'<Contents><Key>PMC1.1/a.pdf</Key><Size>10</Size><ETag>abc</ETag>'\n"
        "    b'<LastModified>2025-01-01T00:00:00.000Z</LastModified></Contents></ListBucketResult>')\n"
        "key = chosen['prefix'] + chosen['prefix'].rstrip('/') + '.json'\n"
        "assert key not in {row['key'] for row in files['objects']} and files['next_continuation_token'] == 't'\n"
        "assert PmcFiles(listing='the listing page as fetched', error='pmc_metadata_not_in_selected_listing_page').metadata is None\n"
        "metadata = {'pmcid': 'PMC1', 'version': 1, 'pdf_url': 's3://pmc-oa-opendata/PMC1.1/a.pdf',\n"
        "            'media_urls': ['s3://pmc-oa-opendata/PMC1.2/b.png']}\n"
        "kept, refused = [], []\n"
        "for kind, field, uri in metadata_assets(metadata, chosen):\n"
        "    try:\n"
        "        kept.append(advertised_asset(uri, prefix=chosen['prefix'])['https_uri'])\n"
        "    except ValueError as error:\n"
        "        refused.append((field, str(error)))\n"
        "assert kept == ['https://pmc-oa-opendata.s3.amazonaws.com/PMC1.1/a.pdf']\n"
        "assert refused == [('media_urls[0]', 'pmc_advertised_asset_version_mismatch')]\n"
    ),
    "runs": "python",
    "seen_in": (
        ("literature/sequence_homology_evidence_literature_assets.py",
         "the reading side of the walk, which fetches nothing: parse_listing, version, advertised_asset, "
         "metadata_assets and PmcFiles; this copy and the experimental one are the two whose advertisements a tool "
         "of the library turns into records"),
        ("literature/evolutionary_history_evidence_literature_assets.py",
         "the same code, only the import lines differ; used by its acquisition alone, no tool of the library "
         "consumes its metadata_assets"),
        ("literature/gene_context_evidence_literature_assets.py",
         "the same code, only the import lines differ; used by its acquisition alone"),
        ("literature/structural_homology_evidence_literature_assets.py",
         "the same code, only the import lines differ; used by its acquisition alone"),
        ("literature/experimental_activity_evidence_literature_assets.py",
         "the same code written with other quotation marks and layout, without the comment above the advertisement "
         "loop, and with ContractError and AcquisitionError imported straight from the older modules, which are the "
         "same classes its acquisition and tools use: nothing it does differs"),
        ("acquisition/sequence_homology_evidence_acquisition.py",
         "the fetching side, three calls: pmc_versions lists one page of an article's version prefixes; pmc_files "
         "checks the prefix with version(), lists one page of that version's objects, and fetches the JSON metadata "
         "object only when its exact key is in that page, returning PmcFiles with the error in place of the metadata "
         "otherwise; pmc_asset checks the address with advertised_asset, fetches the https address and records the "
         "address as advertised and the version prefix in the request it keeps"),
        ("acquisition/*_evidence_acquisition.py",
         "the same three calls in the acquisition of each kind of evidence, each importing its own copy"),
        ("tools/sequence_homology_evidence_tools.py",
         "the publishing side, offered as public.pmc.versions, public.pmc.files and public.pmc.asset: _perform "
         "sends a PmcFiles to _publish_pmc_files by its type and the other two by the call's name; "
         "_acquisition_request turns a version record or a file record into the prefix or "
         "address the call needs (a listed-only file becomes the bucket's s3 address of its key); _publish_pmc_versions, "
         "_publish_pmc_files and _publish_pmc_asset make the records (a page of files also becomes a catalog record that says whether the listing is complete), refuse a listing that is not of the article or "
         "version asked for, and say the listing is complete or hand back next_query; a PmcFiles error or a "
         "representation_feedback makes the call partial"),
        ("tools/experimental_activity_evidence_tools.py",
         "the same publishing code, consuming the experimental copy"),
    ),
    "leads_to": (
        ("literature/lessons/evolutionary_history_evidence_literature_assets/advertised_asset/"
         "a_listing_is_read_into_closed_fields_and_each_advertised_address_is_checked_and_kept_on_its_own.py",
         "each function of the reading side taken in turn: what it reads, what it refuses and with which code"),
        ("acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/"
         "a_catalog_is_walked_only_through_what_the_source_itself_advertised.py",
         "the fetching side of the same walk, and the source with one fixed address per record that needs no walk"),
        ("acquisition/lessons/alphafold_acquisition/resolve_alphafold_file_selection/"
         "ask_only_for_what_a_kept_reply_advertised_and_keep_a_fetched_file_by_its_bytes_unread.py",
         "the same rule for another service: a file is taken only from an address the service advertised"),
        ("tools/lessons/experimental_activity_evidence_tools/A105ToolRegistry/"
         "documents_and_pmc_files_are_retained_with_what_they_came_from.py",
         "what becomes of a fetched file: a source tied to its parent with the original bytes kept"),
    ),
    "says": (
        "The point. The files of an article are reached in three calls, and each call takes only a record the call "
        "before it made: the Episode names an article identifier to the first, a version record the first made to the "
        "second, and a file record the second made to the third. It never types an address, a bucket path, a file name "
        "or a version number, so a fetch cannot leave the store, reach a version nobody listed, or be a file the source "
        "did not name. Build it as two sides: a reader that only parses and checks what the store returned into closed "
        "fields or refuses with a code (this module), and an acquisition that only fetches. Use it for any source that "
        "lists its own contents and keeps several versions under one identifier.\n"
        "The walk. (1) Versions: one page of the version prefixes of the article (names PMC<number>.<version>/); each "
        "becomes a version record through version(), which refuses a prefix of another article and ranks nothing, and "
        "the tool's answer says version_preference 'not_assigned'. No newest or preferred version is chosen, because "
        "the source's versions can differ in manuscript status and can change in place: which to read is the Episode's "
        "choice. (2) Files: one page of the objects under the chosen prefix, each kept with its size, entity tag and "
        "time; the version's JSON metadata object (its key is the prefix, then the prefix without its slash, then "
        ".json, as in PMC1.1/PMC1.1.json) is fetched only when that exact key is among the objects of this page, so "
        "nothing is fetched by a guessed name. metadata_assets first checks that the metadata is of the chosen article "
        "and version, then yields each address it advertises (xml, text, pdf, each media entry) one at a time, and each "
        "is checked on its own with advertised_asset: inside the store's own bucket, under the chosen version and more "
        "than the prefix, with at most one well-formed md5. (3) One file: the record's address (as advertised, or for "
        "a file that was only listed, the bucket's s3 address of its key) is checked again against the version's prefix "
        "and its https form is fetched.\n"
        "A part that fails leaves what was kept. pmc_files keeps the listing it fetched and returns "
        "PmcFiles(listing, metadata, error): when the page cannot be read (the reader's ContractError is a ValueError; "
        "the error is pmc_object_listing_invalid with the reader's code in its diagnostic), when the metadata key is not "
        "in the page (pmc_metadata_not_in_selected_listing_page when the page is truncated, so the object may lie on a "
        "later page and is not looked for there; pmc_metadata_object_not_advertised when the page is whole), or when "
        "fetching the metadata fails. The tool then publishes the listed files and marks the call partial with the "
        "error as feedback, so a listed file can still be fetched. A listing that cannot be read leaves only its source "
        "kept: publishing reads it again, refuses it with the reader's code, and the call is partial with that source "
        "as what was retained. An advertised address that fails is named with its field "
        "and code under pmc_partial_asset_advertisements while the others become records; metadata that is not JSON is "
        "reported as pmc_metadata_invalid_json. Because the advertisements come from a generator, those yielded before "
        "a malformed media field are already records when that field is refused; the answer then carries the refusal's "
        "code as feedback and no article metadata.\n"
        "What the source said is kept beside what was made of it. An advertised address is kept as it came beside its "
        "https form; an entity tag is never taken for a checksum, so a checksum exists only where the metadata "
        "advertises one. When an advertised file is fetched its md5 is worked out from the bytes and set beside the "
        "advertised one; when they differ the bytes are kept and the answer says "
        "advertised_checksum_differs_from_actual_bytes. A file that was only listed has no advertised checksum and "
        "nothing is compared. What is fetched is evidence, not an annotation of the target.\n"
        "Paging stays the Episode's. Every listing is one page; whether it is truncated and the continuation token are "
        "kept in what comes back and handed on as next_query, so the Episode asks for the next page if it wants it.\n"
        "The five copies are the same code made for five kinds of evidence; none adjusts anything, so there is no "
        "variation to choose between.\n"
        "Fixed numbers. The page size of 1000 keys is the size of one listing request and the Episode continues with "
        "the token; the identifier and version forms, the bucket and its host are the store's own names; 32 is the "
        "length of an md5 digest. None takes a decision from an Episode."
    ),
}
