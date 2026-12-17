LESSON = {'topic': 'Reading a full-text article into its own identifiers, its paragraphs in order, and the '
          'publications it cites, in one pass, keeping what the article is apart from what it cites',
 'use_when': 'turning the full text of a paper into controlled data for later reading: deciding where the '
             'identity of the article comes from, what happens when the metadata is missing, doubled or '
             'malformed, how paragraph text is kept, and what the bibliography is allowed to be used for',
 'files': ('task.py',),
 'says': 'article_details(content) parses the XML once and returns four things: sections, '
         'publication_identifiers, metadata_issues and cited_publications. article_sections(content) is the '
         'first of them alone. Identity: only the primary metadata block of the article (the article-meta of '
         'the one front matter of the root article) can name the article; its identifiers of the kinds '
         'pmcid, pmid and doi are normalised (a DOI loses its resolver prefix and is lower-cased, a numeric '
         'PMC id gets its PMC prefix without leading zeros) and kept only if they match the pattern of their '
         'kind and are at most 512 characters, which is the bound the record schema gives a stored '
         'identifier. What does not pass becomes an issue that names the kind and the position '
         '(invalid_publication_identifier) and never carries the text; two different values of one kind are '
         'both kept with conflicting_publication_identifiers; more than one front matter or more than one '
         'metadata block gives ambiguous_primary_article_metadata and no block is chosen by its order. '
         'Missing metadata stays missing: an identifier is never made from a citation, a file name or the id '
         'that was asked for. The text is still returned whatever the identity: a failure of the identity '
         'never costs the paragraphs. A caller that knows what it asked for compares it to the reported ids '
         'and records a mismatch as an issue, as the import tool does with '
         'requested_publication_identifier_mismatch. Text: every paragraph in document order, with inline '
         'marks such as a subscript joined without a space (k and cat give kcat) and, for a table inside a '
         'paragraph, a tab after each cell and a line break after each row, so that two decimal values in '
         'neighbouring cells can never run into one number. paragraph_index counts every paragraph, empty '
         'ones included, so an index is stable; only paragraphs with text are returned. Headings, and tables '
         'that are not inside a paragraph, are not in this projection; the original XML stays the source for '
         'them. Citations: each reference of the back matter becomes an entry with its id, label, titles, '
         'years, its whole citation text, its own normalised identifiers (with '
         'invalid_cited_publication_identifier on failure) and the indexes of the paragraphs that cite it. '
         'They are a separate list for finding what to read next and never enter the identity of this '
         'article: a cited publication does not identify an experiment, establish independence, or earn '
         "progress. Malformed XML raises the parser's error; the tool that imports the text keeps the "
         'acquired bytes as a source before it raises, so a failed reading never discards what was fetched. '
         'Use this reading where the same text must answer later questions about methods and numbers; where '
         'only the abstract is wanted, a search result is enough. The only fixed number is the 512 character '
         'bound.',
 'shows': 'from function_library.acquisition.evolutionary_history_evidence_acquisition import '
          'article_details, article_sections\n'
          '\n'
          'xml = (b"<article><front><article-meta>"\n'
          '       b"<article-id pub-id-type=\\"doi\\">https://doi.org/10.1000/ABC</article-id>"\n'
          '       b"<article-id pub-id-type=\\"pmc\\">0123</article-id>"\n'
          '       b"<article-id pub-id-type=\\"pmid\\">not a number</article-id>"\n'
          '       b"</article-meta></front><body><p>Rate <italic>k</italic><sub>cat</sub> was <xref '
          'ref-type=\\"bibr\\" rid=\\"r1\\">1</xref>.</p>"\n'
          '       b"<p><table><tr><td>1.5</td><td>2.5</td></tr></table></p></body>"\n'
          '       b"<back><ref-list><ref id=\\"r1\\"><article-title>Cited</article-title>"\n'
          '       b"<pub-id pub-id-type=\\"doi\\">10.5555/XYZ</pub-id></ref></ref-list></back></article>")\n'
          'details = article_details(xml)\n'
          'assert {(item["namespace"], item["value"]) for item in details["publication_identifiers"]} == '
          '{("doi", "10.1000/abc"), ("pmcid", "PMC123")}\n'
          'assert details["metadata_issues"][0]["code"] == "invalid_publication_identifier"\n'
          'assert details["sections"][0]["text"] == "Rate kcat was 1." and "1.5\\t2.5" in '
          'details["sections"][1]["text"]\n'
          'assert details["cited_publications"][0]["cited_in_paragraphs"] == [0]\n'
          'assert article_sections(xml) == details["sections"]',
 'runs': 'python',
 'with': ('article_sections',),
 'seen_in': (('acquisition/experimental_activity_evidence_acquisition.py',
              'the same reader (without article_sections); the tool of the experimental-activity Episode '
              'reads its literature with it'),
             ('acquisition/gene_context_evidence_acquisition.py', 'the same reader'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              "the same reader; the sequence tool's _import also checks the requested PMC id against the "
              'reported ones'),
             ('acquisition/structural_homology_evidence_acquisition.py', 'the same reader'),
             ('tools/sequence_homology_evidence_tools.py',
              '_import for public.literature.read: paragraphs joined as the text of the source, identifiers '
              'kept on the source, a mismatch with the requested id added to the issues, and malformed XML '
              'keeping the bytes'),
             ('records/evolutionary_history_evidence_domain.py',
              'PUBLICATION_ID_PATTERNS and PUBLICATION_IDENTIFIER: the patterns and the 512 character bound '
              'the reader applies')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/each_method_is_one_lookup_that_decides_nothing_and_a_request_too_early_is_refused_with_how_long_to_wait.py',
               'the lookup that fetches the full-text XML this reads, one request that decides nothing'),
              ('readers/lessons/sequence_homology_evidence_source_locations/locate/an_episode_reads_a_stored_source_by_byte_position_after_a_custody_check_and_every_position_it_is_given_can_anchor_a_record.py',
               "how an Episode later reads the article's text, kept as the source's derived text, a window "
               'at a time by byte position, and finds exact words in it'))}
