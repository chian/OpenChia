LESSON = {'topic': 'A bucket listing is read into closed fields or refused, and each address that a record advertises '
          'is checked, converted and kept on its own, so one malformed advertisement costs only itself',
 'use_when': 'reading an object-store listing and the metadata that advertises files into typed records '
             'before anything is fetched: the listing must say whether it is whole, a key must be decoded '
             'only as the listing says, and an advertised address with a checksum must be turned into a '
             'fetchable one without losing what the source said',
 'files': ('task.py',),
 'with': ('PmcFiles', 'parse_listing', 'version', 'metadata_assets'),
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_assets import (\n'
          '    advertised_asset, metadata_assets, parse_listing, version)\n'
          'from function_library.records.evolutionary_history_evidence_domain import ContractError\n'
          '\n'
          "listing = b'<ListBucketResult "
          'xmlns="http://s3.amazonaws.com/doc/2006-03-01/"><Prefix>PMC1.1/</Prefix>\' \\\n'
          '    '
          "b'<IsTruncated>false</IsTruncated><Contents><Key>PMC1.1/PMC1.1.json</Key><Size>10</Size><ETag>abc</ETag>' "
          '\\\n'
          "    b'<LastModified>2025-01-01T00:00:00.000Z</LastModified></Contents></ListBucketResult>'\n"
          'page = parse_listing(listing)\n'
          "assert page['truncated'] is False and page['objects'][0]['key'] == 'PMC1.1/PMC1.1.json'\n"
          "assert version('PMC1.1/', pmcid='PMC1') == {'pmcid': 'PMC1', 'version': 1, 'prefix': 'PMC1.1/'}\n"
          "found = advertised_asset('s3://pmc-oa-opendata/PMC1.1/a "
          "b.pdf?md5=ABCDEFABCDEFABCDEFABCDEFABCDEFAB', prefix='PMC1.1/')\n"
          'assert '
          "found['https_uri'].startswith('https://pmc-oa-opendata.s3.amazonaws.com/PMC1.1/a%20b.pdf')\n"
          "assert found['advertised_md5'] == 'abcdefabcdefabcdefabcdefabcdefab'\n"
          "metadata = {'pmcid': 'PMC1', 'version': 1, 'xml_url': 's3://pmc-oa-opendata/PMC1.1/x.xml', "
          "'media_urls': 'bad'}\n"
          "advertisements = metadata_assets(metadata, {'pmcid': 'PMC1', 'version': 1})\n"
          "assert next(advertisements)[0] == 'xml'\n"
          'try:\n'
          '    next(advertisements)\n'
          'except ContractError as error:\n'
          "    assert str(error) == 'pmc_metadata_media_list_required'\n",
 'runs': 'python',
 'seen_in': (('literature/*_evidence_literature_assets.py',
              'the same code made for the other kinds of evidence (and the copy for the experimental kind, '
              'which differs only in quotation marks and in its import lines)'),
             ('tools/sequence_homology_evidence_tools.py',
              'where the advertisements are consumed one at a time: a bad one is reported as '
              'pmc_partial_asset_advertisements and the others are registered; a downloaded file is compared '
              'with the advertised checksum and kept either way')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/a_catalog_is_walked_only_through_what_the_source_itself_advertised.py',
               'the three calls that walk the catalog and use these functions, and what each refuses to '
               'choose'),
              ('literature/lessons/sequence_homology_evidence_literature_assets/PmcFiles/a_public_store_of_article_files_is_walked_only_through_what_it_lists_and_advertises.py',
               'the whole walk these functions are the reading side of: versions, then the files of the '
               'chosen version, then one advertised file, and what a failed part leaves kept')),
 'says': 'These functions turn what the source returned into controlled fields and say what could not be '
         'read; they fetch nothing and choose nothing. parse_listing(content) reads one page of a bucket '
         'listing: its prefix, the version prefixes (common prefixes), the objects (key, size, entity tag, '
         'last modified), whether the page is truncated and the token that continues it. It insists on a '
         'listing of the right kind, on a size that is a whole number and on a truncation flag that says '
         'exactly true or false; anything else is refused with a code (pmc_bucket_listing_required, '
         'pmc_listing_invalid_fields, pmc_listing_invalid_xml). A key or prefix is decoded as a URL only '
         'when the listing declares that encoding, so a literal percent sign in an unencoded listing is not '
         'damaged. The truncation flag is kept with the page, so the caller can tell a whole listing from '
         'one that continues. version(prefix, pmcid=) accepts only a prefix of the exact form '
         'PMC<number>.<version>/ and, when an article is named, only one of that article; it returns the '
         'article, the version number and the prefix and does not rank versions or prefer one.\n'
         'advertised_asset(uri, prefix=) takes an address from the metadata of one version. It must be in '
         'the public bucket, either as an s3 address or as the https address of the same bucket, and under '
         "the version's prefix and not the prefix itself; it may carry at most one md5 parameter, of 32 "
         'hexadecimal digits. It returns the key, the address as advertised, the https address to fetch (the '
         'key percent-encoded, the query kept) and the advertised md5 in lower case or none. An entity tag '
         'is never taken for an md5: a checksum exists only where the metadata advertises one, and when the '
         'file is fetched the advertised and the actual digests are both recorded and the actual bytes are '
         'kept even if they differ.\n'
         'metadata_assets(body, selected) yields, for the metadata of the selected version, each '
         'advertisement as (kind, field, address): the xml, the text and the pdf address, and each entry of '
         'a list of media. It first checks that the metadata is about the selected article and version '
         '(pmc_metadata_version_identity_mismatch). It is a generator, so the advertisements that came '
         "before a malformed field are in the caller's hands when the refusal comes, and the caller checks "
         'each address with advertised_asset on its own: the independent advertisements are preserved if one '
         'field is malformed. A media field that is not a list is refused.\n'
         'What is refused and what is built: what cannot be read is refused with a code and not guessed, and '
         "an address is accepted only when it is in the source's own bucket and under the version that was "
         'chosen. No file name is built from a title, a citation or a media label.\n'
         "Fixed numbers: none. The page size of a listing is the caller's and no decision of an Episode "
         'turns on it.'}
