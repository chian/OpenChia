LESSON = {'topic': 'From a protein sequence that is held to the public database records of that very sequence and a '
          'page of their citations: the model names what to look up and sets only paging and one filter, '
          'code reads the sequence and builds the query, a checksum retrieves, a full residue-string '
          'comparison decides, and every citation comes with a pointer back to where it sits in what was '
          'received; all of it is a lead to papers, never evidence',
 'use_when': 'a task holds a protein sequence and must find the records of a public database that carry that '
             'exact sequence and the papers they cite, so that which protein the published experiments are '
             'about is known; or any lookup a model may call where a long exact value must not be retyped, a '
             'cheap key (a hash, a name, an accession) only retrieves candidates and an exact comparison '
             "must decide which are the target's, and a long list inside one received record is read in "
             'pages with each item traceable to where it came from',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'The point. Two calls take an Episode from a protein sequence it holds to the papers a public '
         'database cites for that very protein. The first (the form identity_schema, the answer '
         'identity_result) names the subject; code reads its sequence, searches the database by a checksum '
         "of it, and keeps as matches only the rows whose complete residue string equals the target's. Each "
         'match carries references_query, which is exactly the argument set of the second call. The second '
         "(the form references_schema, the answer reference_results) gives one page of that match's "
         "citations, each with a pointer to where it sits in the stored response, the database's own words "
         'about its scope kept as reported, and the arguments of the next page. Every answer that holds '
         "records or citations says, in a 'qualification' of its own, that what it holds is a set of leads "
         'to papers: the experiment behind a citation must be read before anything is concluded.\n'
         '\n'
         'What the model fills and what code fills. Both forms are closed (obj sets additionalProperties '
         "False), and every reference in them must have the form of a stored record's ID (or, in a reasoning "
         'commit only, an @name alias of an earlier row of the same commit). The identity call takes '
         'subject_ref (required), size, cursor and reviewed; the references call takes subject_ref, '
         'source_ref and record_index (required), offset and limit. The model never types a sequence and '
         'never writes a query. Code (protein_operand and identity_request in the step file) checks, through '
         "the registry's _check_sequence_operand, that the subject is a kind of record that carries a "
         'sequence, that the scope is valid and, for a subject drawn from the input, that it lies within the '
         "Episode's bounds; it refuses a subject that is not a protein or whose sequence is not plain "
         "residue letters, upper-cases the sequence, and writes the query itself: 'checksum:' and the "
         "upper-case MD5 of the sequence, with ' AND reviewed:true' or 'false' only if the model set the "
         "filter (the search's own field: true keeps only the reviewed entries of Swiss-Prot, false only the "
         'unreviewed ones), a page of 10 unless size is given, and the cursor if one is given. So the exact '
         'value that decides the lookup cannot be mis-copied, and what the service was asked always follows '
         "from the subject and the call's own arguments. The second call is addressed by what was received "
         '(the stored response and the position of a record in it), not by free text, so it can only name a '
         'record of a response already held. The next page of either call is the same arguments with the '
         'cursor or the offset moved, which a model can pass back unchanged.\n'
         '\n'
         "A key retrieves, equality decides (identity_result). The code's own comment: a checksum is only "
         'the retrieval key; every actual sequence must agree. A row whose sequence is not equal to the '
         "target's, compared as whole strings, is not dropped silently: it stays in the answer under "
         "rejected_records with the reason 'full_sequence_not_equal', and returned_records counts every row, "
         'so what the search returned and what was accepted can both be read afterwards. A match is '
         "summarised as the record's accession, entry id and type, its names, gene names, organism and "
         "enzyme numbers, how many citations it lists, and the record's own cross-references to five "
         'databases of measurements (BRENDA, SABIO-RK, ChEMBL, MaveDB, PubChem), carried as links to follow, '
         "not as results. The answer keeps the query as sent, the SHA-256 and the length of the target's "
         'sequence (so which sequence was looked up can be checked without the sequence being in the '
         'answer), and the residue letters B, X, Z, J that occur in the target (ambiguous_residue_symbols), '
         'so a reader sees whether an equality rests on ambiguity codes. experimental_assessment is None: '
         'nothing here is, or looks like, a measurement or a score. Its qualification also says what an '
         'equal sequence does not settle: organism, construct and experimental attribution require source '
         'evidence, so several equal records of different organisms stay leads to be told apart in the '
         'papers. Equality and nothing less is accepted because the point of finding a record of the same '
         'sequence is to know exactly which protein the experimental data belong to, so that the closeness '
         'of the evidence to the target is known; how close a nearly equal record is would be a different '
         "question, measured by aligning. The next page's cursor is read from the response's Link header "
         '(rel=next) and handed back as next_query; total_results is the count in the x-total-results '
         'header, None when it is absent or not a whole number, and pagination_metadata_available says '
         'whether the header was there. The function returns the answer together with the stored source it '
         'rests on, so what was received is kept beside what was concluded.\n'
         '\n'
         "Each step checks from what is stored (reference_results and the step before it). The step file's "
         "references, before it calls reference_results, reads the target's sequence again, opens the stored "
         'response only through received_source (it must be a source the Episode was handed and inside its '
         "scope), refuses a record index beyond the response, and compares the record's complete sequence "
         "with the target's again, refusing one that differs; the tool's description says it reverifies "
         'equality for the selected record. So a page of citations is never read for a record that is not '
         "the target's, and the second call does not rest on the first having been right. The page is taken "
         "by offset and limit from the record's list in the database's order, and holds, for each citation, "
         "reference_index, source_pointer ('/results/<record>/references/<n>'), title, date, journal, type "
         'and identifiers (an empty list when none; any other field missing is None), and, under their own '
         "names, 'reported_scope' (the database's text for which part of the protein the citation covers) "
         "and 'reported_source' (its comments on it); with the record's summary, total_references and "
         'next_query (None on the last page). Its qualification says citation scopes are discovery metadata '
         "and the cited experiment must be read to identify the construct it actually assayed: a database's "
         'list is partial (a protein is studied in more papers than any entry cites) and is never an '
         "experiment's result. A record that holds no list gives an empty page with status "
         "'references_unavailable' and no continuation, which is not an error (that answer holds only "
         'source_ref, references, status and next_query, and no qualification); an empty list gives an empty '
         'page; an offset exactly at the end gives an empty page, and one beyond it raises '
         "ContractError('sequence_citation_offset_out_of_bounds'). It makes no new source: its second value "
         "is an empty list, where identity_result's is the source the page was stored as.\n"
         '\n'
         'Two readers of the same list. When a model reads the citations, it reads them this way, a page at '
         'a time with a pointer back to each. When code takes the list as search leads (the search step of '
         'the experimental-activity axis), target_record_refs repeats the full residue-string comparison on '
         "the stored response (it upper-cases the database's row as well as the target before comparing; "
         'identity_result compares the row as the database gave it) and holds the equal rows as records, and '
         "record_publications reads each record's whole list at once into search hits marked as the "
         "database's partial list, with the scope as reported_scope. In that step the code runs the lookup "
         "(one page, its continuation not followed) whenever the proposed annotation's subject is a protein "
         'with a sequence, and adds the listed papers that can be opened to the hits of the provider search; '
         "the Episode's model is not asked whether to run it. Where the sequence-homology registry offers "
         'the two calls, they are tools of its catalog that the Episode chooses like any other, and nothing '
         'in the Episode folder runs them by code.\n'
         '\n'
         'When another design is right. Where the target is named by a name or a database accession rather '
         'than held as a sequence, walk from the name or accession to the record and compare its sequence '
         "with the target's afterwards; this lookup is the way in only when a sequence is held and what is "
         'wanted is which records carry it. Where closeness, not equality, is wanted, a pairwise alignment '
         'measures it.\n'
         '\n'
         'Fixed numbers. size and limit are at least 1 and at most 25, with a default of 10 (in '
         'identity_request and reference_results); offset and record_index are at least 0 and a cursor at '
         "least one character. They are the size of a page of a public service's answer and of a read; "
         'next_query reaches every page and every citation, and total_references says how many there are, so '
         'no decision of an Episode turns on them. B, X, Z, J are the standard symbols for ambiguous '
         'residues, taken from the sequence alphabet. MD5 is the checksum the database indexes its sequences '
         'by. The five databases whose cross-references are kept as experiment links are a fixed list of '
         "names; it only selects which of the record's own links are shown as leads, and the reason for this "
         'particular set is not stated in the code.',
 'shows': 'from types import SimpleNamespace\n'
          'from function_library.records.sequence_discovery_values import (\n'
          '    identity_result, identity_schema, reference_results, references_schema)\n'
          '\n'
          "assert identity_schema()['required'] == ['subject_ref'] and "
          "identity_schema()['additionalProperties'] is False\n"
          "assert set(references_schema()['required']) == {'subject_ref', 'source_ref', 'record_index'}\n"
          '\n'
          "rows = [{'primaryAccession': 'P1', 'sequence': {'value': 'MKV'},\n"
          "         'references': [{'citation': {'title': 'A'}, 'referencePositions': ['FUNCTION']},\n"
          "                        {'citation': {'title': 'B'}}, {'citation': {'title': 'C'}}]},\n"
          "        {'primaryAccession': 'P2', 'sequence': {'value': 'MKA'}}]\n"
          "snapshot = SimpleNamespace(request={'query': 'checksum:X'}, transport={'response': {'headers': {\n"
          '    \'Link\': \'<https://example.org/search?cursor=abc>; rel="next"\', \'X-Total-Results\': '
          "'7'}}})\n"
          "found, sources = identity_result('MKV', rows, {'subject_ref': 'subject_1'}, {'id': 'source_1'}, "
          'snapshot)\n'
          "assert [m['accession'] for m in found['matches']] == ['P1'] and sources == ['source_1']\n"
          "assert found['rejected_records'] == [{'record_index': 1, 'reason': 'full_sequence_not_equal'}]\n"
          "assert found['next_query'] == {'subject_ref': 'subject_1', 'cursor': 'abc'} and "
          "found['total_results'] == 7\n"
          "assert found['experimental_assessment'] is None\n"
          '\n'
          "args = {**found['matches'][0]['references_query'], 'limit': 2}\n"
          "page, made = reference_results(rows[0], 0, args, {'id': 'artifact_1'})\n"
          "assert [r['title'] for r in page['references']] == ['A', 'B'] and made == []\n"
          "assert page['references'][0]['source_pointer'] == '/results/0/references/0'\n"
          "assert page['references'][0]['reported_scope'] == ['FUNCTION'] and page['total_references'] == 3\n"
          "last, _ = reference_results(rows[0], 0, page['next_query'], {'id': 'artifact_1'})\n"
          "assert [r['title'] for r in last['references']] == ['C'] and last['next_query'] is None\n"
          "none, _ = reference_results(rows[1], 1, args, {'id': 'artifact_1'})\n"
          "assert none['status'] == 'references_unavailable'",
 'runs': 'python',
 'with': ('identity_schema', 'references_schema', 'reference_results'),
 'seen_in': (('records/sequence_discovery_values.py',
              'the whole family: identity_schema and references_schema (the closed forms of the two calls), '
              '_records, _sequence and _summary (reading a response and one row), identity_result (the '
              "comment 'A checksum is only the retrieval key', rejected rows kept with their reason, the "
              'continuation from the Link header) and reference_results (the pointer per citation, the scope '
              'kept as reported, the empty second value). Its first line says custody remains at the host '
              'call boundary: these are functions of their arguments alone'),
             ('literature/sequence_homology_evidence_literature_sequence_discovery.py',
              "the steps around the values: protein_operand reads and refuses the subject's sequence, "
              'identity_request builds the checksum query and the page size, publish_identity stores the '
              'response and ends in identity_result, references opens the stored response through '
              'received_source, bounds the index, compares the sequence again and ends in reference_results'),
             ('literature/experimental_activity_evidence_literature_sequence_discovery.py',
              'the same steps with the forms, the row summary and both answers written out inside the file; '
              'they do what this module does, line for line, and differ only in layout and in taking REF, '
              "obj, ContractError and received_source from the experimental-activity axis's own modules"),
             ('tools/sequence_homology_evidence_tools.py',
              "catalog() attaches identity_schema() to 'public.literature.sequence_identity' and "
              "references_schema() to 'source.sequence.references', each with a description that says the "
              'results are leads; here the Episode chooses them as tools'),
             ('tools/experimental_activity_evidence_tools.py',
              'the same offer in the experimental-activity axis; the references read opens its source as '
              "'original' with the Episode's permitted inputs"),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              "definitions() pairs both tools' descriptions with the two forms for a commissioner's "
              "selection; this Episode's own model is offered only state.query"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              'list_record_publications runs the identity lookup by code for each protein subject with a '
              'sequence, then target_record_refs and record_publications read the equal records and their '
              'whole list of papers'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              'listing_subjects picks the protein subjects that carry a sequence; merge_listed adds the '
              "listed papers that can be opened after the provider search's hits"),
             ('literature/literature_record_publications.py',
              'target_record_refs compares the full residue string again (upper-casing the row) and holds '
              'equal rows as records; record_publications reads the list unpaged as hits marked partial, '
              "with the database's scope as reported_scope"),
             ('literature/literature_subject_resolution.py',
              "UNIPROT_NAME_RESULTS is 25, which its comment gives as the largest page identity_schema's "
              "size allows, so a name lookup reads no more rows than this lookup's largest page")),
 'leads_to': (('literature/lessons/literature_record_publications/record_publications/the_papers_a_proteins_own_database_records_list_found_by_its_exact_sequence_join_the_search_hits_as_partial_leads.py',
               'the steps around these values that run the lookup by code, hold the equal records and merge '
               'their listed papers into the search hits, and why the forms and answers are kept apart from '
               'the steps that touch custody'),
              ('readers/lessons/sequence_homology_evidence_source_locations/locate/an_episode_reads_a_stored_source_by_byte_position_after_a_custody_check_and_every_position_it_is_given_can_anchor_a_record.py',
               'the custody check (received_source) the references step opens the stored response through'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/a_partial_list_from_the_targets_own_records_merged_into_the_hits.py',
               'the Episode in which this lookup runs by code after each search, its listed papers joining '
               'the hits as partial leads'))}
