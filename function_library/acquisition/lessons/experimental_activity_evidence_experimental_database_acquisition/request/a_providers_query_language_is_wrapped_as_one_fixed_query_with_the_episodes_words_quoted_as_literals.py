LESSON = {'topic': "Wrap a provider's query language as one fixed query whose only variable parts are the Episode's "
          'words, quoted as literals, a chosen filter and a stable order for paging',
 'use_when': 'an Episode may search a provider that publishes a structured query endpoint (a graph or SPARQL '
             'service) and its words must not be able to change the query, so that every search is a '
             'bounded, repeatable, literal lookup',
 'files': ('task.py',),
 'says': '_brenda_graph_query(arguments), which request calls for public.brenda.graph_search, returns the '
         "text of a SPARQL query. Its shape is fixed in the code: the prefixes of the provider's published "
         'schema, one SELECT DISTINCT of enzyme, identifier, EC number and label, organism and label, '
         'reference, title, PubMed id and PMCID, the pattern that links them (a few parts optional), and a '
         'closing ORDER BY and LIMIT/OFFSET. The only parts that vary are one FILTER chosen by the argument '
         '"field" (accession, EC number, enzyme name, organism, reference title), the Episode\'s text, and '
         'limit and offset (default 10 and 0).\n'
         '\n'
         "The Episode's text enters the query only through json.dumps of the string, which gives a "
         'double-quoted literal with its own quotes and backslashes escaped, so a word cannot close the '
         'literal and add a clause. The module\'s own statement of what is not accepted: "No caller-supplied '
         'SPARQL, inferred experiment or measurement calculation is accepted here." The Episode names what '
         'it is looking for and in which field; it does not write a query.\n'
         '\n'
         'How each field matches is part of what the description tells the Episode: an accession or an EC '
         "number is matched as a whole value (or as the last part of the identifier's address), while an "
         'enzyme name, an organism and a reference title match as case-insensitive contained text (an enzyme '
         'name is looked for in the description, the synonyms and the systematic name; an organism in its '
         'label; a reference in its title). Rows are ordered by every selected column (enzyme, identifier, '
         'EC, organism, reference, title, PubMed id, PMCID) and paged with limit and offset.\n'
         '\n'
         "What it returns is discovery metadata with the provider's typed bindings: identifiers, "
         'publications and, with the page, an explicit continuation. The search is described as not '
         'supplying kinetic measurements or complete coverage; the records lead to a read of the enzyme page '
         'and to the cited publications, where the experiment is assessed.\n'
         '\n'
         "The circumstance: the Episode's work is to name what it looks for and in which field, and the "
         "module accepts no query of the Episode's own writing. A designer who offers another structured "
         'endpoint the same way writes the one query, names the fields that may be filtered, quotes the '
         "Episode's text with a standard string escape and fixes the order, so that every search is a "
         'bounded literal lookup.\n'
         '\n'
         "Fixed numbers. Default limit 10 and offset 0, with the schema's limit of at most 100; the Episode "
         "chooses both. The provider's published schema and the field list are the provider's.",
 'shows': 'from function_library.acquisition.experimental_activity_evidence_acquisition import '
          'SourceSnapshot\n'
          'from '
          'function_library.acquisition.experimental_activity_evidence_experimental_database_acquisition '
          'import request\n'
          '\n'
          '\n'
          'class Client:\n'
          '    def _http(self, service, url, params, media_type, **kwargs):\n'
          '        return SourceSnapshot(service, url, params, "now", b"{}", media_type, {"status": 200, '
          '"body_complete": True})\n'
          '\n'
          '\n'
          'snapshot = request(Client(), "public.brenda.graph_search",\n'
          '                   {"field": "organism", "query": \'E. "coli"\', "limit": 5})\n'
          'query = snapshot.request["native_request"]["query"]\n'
          'assert \'LCASE("E. \\\\"coli\\\\"")\' in query\n'
          'assert query.rstrip().endswith("LIMIT 5 OFFSET 0")\n'
          'assert "ORDER BY ?enzyme ?identifier" in query',
 'runs': 'python',
 'seen_in': (('acquisition/sequence_homology_evidence_experimental_database_acquisition.py',
              'the same query function and operation'),
             ('acquisition/evolutionary_history_evidence_experimental_database_acquisition.py',
              'the same query function and operation'),
             ('records/experimental_activity_evidence_experimental_database_records.py',
              'what is done with the bindings the query returns: each record carries a read request made '
              'from the native identifier, since the labels hold enzyme names')),
 'leads_to': (('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/request/one_request_is_built_from_the_checked_arguments_alone_and_the_native_request_is_kept_beside_them.py',
               "the request function that calls this one and keeps the native request beside the Episode's "
               'arguments'),
              ('records/lessons/experimental_activity_evidence_experimental_database_records/read_records/a_database_response_is_shown_as_pages_of_its_own_records_and_each_measurement_by_where_it_sits.py',
               'how a graph binding is shown to the Episode, with the read request made from its native '
               'identifier'))}
