LESSON = {'topic': "The papers a database lists for a protein's own records, found by code from its exact sequence, "
          'join the search hits as extra leads: a checksum only gives candidates, only a record whose '
          "complete residue string equals the target's is its own, each listed paper is added once after the "
          'search hits and only if its full text can be fetched, and the list is said to be partial',
 'use_when': 'a search for papers about one exact molecule can be helped by the citations a public database '
             'keeps for its record of that very molecule; a cheap key (a hash, a name, an accession) only '
             "retrieves candidates and an exact comparison must decide which are the target's; a second list "
             'of papers must be merged into ranked hits without opening the same paper twice; or a lookup '
             'whose exact argument (a sequence) must be written by code and never retyped by a model',
 'files': ('task.py', 'messages/internal_summary.py'),
 'with': ('target_record_refs',
          'resolve_queries',
          'with_full_text',
          'merge_listed',
          'listed_without_full_text'),
 'says': "The point. The target's own records in a public database are a sure link to papers on this very "
         'protein, and the papers a record lists are leads for the search step, beside the hits of the '
         'provider search, never results and never evidence of their own. Code walks the whole way, with no '
         "model call: the subject's sequence finds candidate records by its checksum; only a record whose "
         "complete residue string equals the target's is held as the target's own; the papers that record "
         "lists become hits of the search step's own shape, marked with where they came from; their PubMed "
         'identifiers are turned into the PMCIDs the full-text fetch takes; and each paper that can be '
         'opened joins the hit list once, after the search hits. A paper with no PMCID stays listed but '
         'unopened and is counted, and the model that picks a hit is told which hits came from the list, '
         'that the list is partial and how many could not be opened.\n'
         'The path, step by step.\n'
         '1. The query is built by code (protein_operand and identity_request, in both copies of the lookup '
         'steps). The model, or the code that runs the lookup, names the subject (and may set the page size, '
         'a cursor and the reviewed filter), never the sequence. Code checks through the registry that the '
         "subject is a record of the Episode's scope that carries a sequence, refuses anything that is not a "
         'protein (literature_sequence_requires_protein) or not plain residue letters '
         '(literature_sequence_requires_residue_string), upper-cases it and writes the query itself: '
         "'checksum:' and the upper-case MD5 of the sequence, with ' AND reviewed:true' or 'false' only if "
         'the call set that filter, a page of 10 unless size is given, and a cursor if one is given. So the '
         'exact value that decides the lookup cannot be mistyped, and what the service was asked always '
         'follows from the subject.\n'
         '2. The page is kept as received (publish_identity): it is registered as a source of the registry '
         'together with the subject it was asked for, and the answer made from it keeps the equal rows as '
         'matches, the others as rejected with the reason full_sequence_not_equal, and where to read on.\n'
         "3. The target's own records are held (target_record_refs). It forms the same checksum query from "
         "the held subject, finds every retained 'uniprot' response whose request began with it, compares "
         "each row's full residue string with the target's again (it upper-cases the row first; "
         'publish_identity and references compare the row as the database gave it) and holds each equal row '
         "through the unit's store as a reference record (accession, label, its own sequence artifact, "
         'length, the response as its source), as an external record; a record already held for the row is '
         'the same record, and each is returned once. A checksum is a lead, not the equality. If no lookup '
         'of the target was retained it raises (sequence_identity_lookup_not_held); a lookup that found no '
         'equal row gives an empty list, and then the listing adds nothing.\n'
         "4. The listed papers become hits (record_publications). For one held record it reads the record's "
         'entry out of its source (a page of search results or a single entry; an entry that is not there '
         'exactly once raises record_not_in_its_source) and returns every paper the entry lists, unpaged and '
         "in the database's order, in the shape the search step's hits already have: pmcid (None at this "
         'point), pmid, doi, title, journal, year and abstract, plus listed_for_record_ref, '
         "listed_accession, listed_by and reported_scope, the database's own wording of what the citation "
         "covers (its reference positions and comments). The abstract opens with '[Listed by uniprot for "
         "<accession>, a record of the target's sequence. Partial list.]'. A record whose source is not a "
         'UniProt response lists nothing.\n'
         '5. The listed papers are given their PMCID (resolve_queries, then with_full_text). The database '
         'lists PubMed identifiers and DOIs, rarely a PMCID, and the full-text fetch takes only a PMCID. '
         'resolve_queries makes one literature-search request for each group of at most RESOLVE_BATCH '
         "distinct PubMed identifiers ('(EXT_ID:<id> OR ...) AND SRC:MED', the group's size as the page "
         'size); it only makes requests, and the unit runs them as operations and retains the responses. '
         'with_full_text gives each listed hit the PMCID a response holds for the same PubMed identifier or, '
         "failing that, the same DOI, fills the journal if the hit had none, and appends the response's "
         'abstract after the note of where the hit came from. A paper listed with only a DOI is not searched '
         'for. A hit the responses hold nothing for is returned unchanged, with no PMCID.\n'
         "6. The list is merged into the hits (merge_listed, in the summary). The provider's hits keep their "
         'order and rank; after them come the listed hits that have a PMCID and share no identifier (PMCID, '
         "PubMed id, DOI) with a hit already in the list, in the database's order, ranked after the search "
         'hits. A listed paper that matches on any one identifier is that hit and the first keeps its place, '
         'and the same paper listed for two records is added once. listed_without_full_text counts the '
         'distinct listed papers (by PubMed id, DOI and title) that have no PMCID.\n'
         "7. The model is told what the list is. The summary's listed_publications says source, partial: "
         'True, the PARTIAL_LIST text (the papers the curators cited, not every paper that studied this '
         "protein; the reported scope is the database's wording, not a result), the ids of the listed hits "
         "in the list, and listed_without_full_text; the Episode's instructions say the same of any hit "
         "whose description begins '[Listed by'. Listed hits are then scored with the rest and offered for "
         'the model to pick like any other.\n'
         'Where it runs. In the search step of the experimental-activity Episodes the whole path is one '
         'automatic unit, list_record_publications, which decide() calls with no model call once the '
         'provider search has run and before the hits are scored, for the protein subjects of the proposed '
         'annotation that carry a sequence. It runs the lookup with the subject alone (no reviewed filter, '
         'one page), holds the equal records, reads their lists, runs the PMCID requests, and keeps the '
         'whole list as one artifact (publications_ref), which the summary reads back (listed_hits). An '
         "operation that does not complete is that unit's outcome, and the listing adds nothing in that "
         'run.\n'
         'Why it is built so. What this step is for is the exact sequence the experimental data belong to, '
         'so that how close the evidence is to the target is known. Papers name a protein by name or by '
         'database identifier, and almost no one looks one up by sequence, so the name search stays the main '
         "route and the database's list only adds to it. A database lists only some of the papers about a "
         'record, so a listed paper is a lead to read like any other hit, and the model is told the list is '
         "partial. A checksum is only the key that retrieves rows, so every row's actual sequence must agree "
         "before the row counts as the target's. Each step checks from what is stored and does not rest on "
         'the step before: target_record_refs compares the rows again rather than trusting the matches '
         'publish_identity reported.\n'
         "The other reader of the same list. Where a model reads a record's citations itself, the registry "
         "offers references (the tool source.sequence.references): it reads the subject's sequence again, "
         'opens the stored response only through received_source (a source the Episode was handed, inside '
         'its scope), refuses a record index beyond the response '
         "(sequence_identity_record_index_out_of_bounds), compares the record's complete sequence with the "
         "target's again and refuses one that differs (sequence_identity_full_sequence_not_equal), and only "
         'then gives one page of citations, each with a pointer back to where it sits in the stored '
         'response; the page says that citation scopes are discovery metadata and that the cited experiment '
         'must be read to identify the construct it actually assayed. Code that takes the list as search '
         'leads reads it whole with record_publications instead.\n'
         'The variation: two copies of the lookup steps, which differ only in where the lines live. '
         'experimental_activity_evidence_literature_sequence_discovery.py writes everything in one file: the '
         'closed forms of the two calls (identity_schema, references_schema), the reading of a response and '
         'of one row, and both answers. sequence_homology_evidence_literature_sequence_discovery.py keeps in '
         'its own file only the steps that need the registry (protein_operand, identity_request, '
         'publish_identity, references: the scope check, the stored source, the permission to open it) and '
         'imports the forms and the answers from records/sequence_discovery_values.py, where they are '
         'functions of their arguments alone; publish_identity there ends in identity_result(...) and '
         'references in reference_results(...). Given the same registry and the same page, the two give the '
         'same request and the same answer. A designer wants the split when the forms are attached to a '
         'catalog apart from the steps, or the answers are to be tried on made-up rows without a registry, a '
         'store or a network; the one-file copy is plainer to read where neither is needed. What surrounds '
         'the two copies differs too: in the experimental-activity registry the lookup is offered in the '
         'catalog and is also run by code in the search step as above; in the sequence-homology registry '
         'both calls are tools of its catalog that the Episode chooses like any other, and '
         'readers/source_sequences.py reuses its protein_operand. Only literature_record_publications.py '
         'turns a lookup into search hits; a designer who wants the lookup run by itself whenever a protein '
         'subject is held follows the experimental-activity search step.\n'
         'When another design is right. Where the target is held only as a name or a database accession, the '
         'walk to the record starts from that; the checksum lookup is the way in only when a sequence is '
         'held.\n'
         'Fixed numbers. RESOLVE_BATCH = 25 is the number of PubMed identifiers in one request, the largest '
         'page the citation reader (references) takes, and a request of a few hundred identifiers is too '
         'long for one request; every listed paper is queried, in as many requests as it needs, so it is a '
         'request size and takes no decision from an Episode. The page size of the lookup (10 unless given, '
         'at most 25 by the form) and of the citation page (10, at most 25) are sizes of a page of a public '
         "service's answer; a model-chosen call reaches every page through next_query. The automatic unit "
         'asks for one page of 10 with the subject alone and does not follow next_query, so it holds the '
         'equal records among the first 10 rows the checksum returns. The MD5 of the upper-case sequence is '
         "the key the 'checksum:' query is written with; no decision of an Episode turns on it.",
 'shows': 'import hashlib, json\n'
          'from types import SimpleNamespace\n'
          'from function_library.literature.literature_record_publications import (\n'
          '    listed_without_full_text, merge_listed, record_publications, resolve_queries, '
          'target_record_refs,\n'
          '    with_full_text)\n'
          'from function_library.literature import '
          'experimental_activity_evidence_literature_sequence_discovery as one_file\n'
          'from function_library.literature import sequence_homology_evidence_literature_sequence_discovery '
          'as split\n'
          '\n'
          "class Store:   # the few calls of a unit's store that the path uses\n"
          '    def __init__(self):\n'
          '        self.records, self.artifacts = {}, {}\n'
          '    def artifact(self, data, media):\n'
          "        ref = 'artifact_' + str(len(self.artifacts))\n"
          '        self.artifacts[ref] = data if isinstance(data, bytes) else data.encode()\n'
          '        return ref\n'
          '    def get_artifact(self, ref): return self.artifacts[ref]\n'
          '    def get(self, ref): return self.records[ref]\n'
          '    def refs(self): return list(self.records)\n'
          '    def put(self, kind, record, origin):\n'
          "        ref = kind + '_' + record['accession']\n"
          "        self.records[ref] = {'id': ref, **record}\n"
          '        return self.records[ref]\n'
          '\n'
          'store = Store()\n'
          "store.records['subject_1'] = {'id': 'subject_1', 'sequence_ref': store.artifact(b'mkv', "
          "'text/plain')}\n"
          "cited = {'citation': {'title': 'Assay', 'publicationDate': '2001', 'journal': '',\n"
          "                      'citationCrossReferences': [{'database': 'PubMed', 'id': '11'}]},\n"
          "         'referencePositions': ['FUNCTION']}\n"
          "rows = [{'primaryAccession': 'P1', 'uniProtkbId': 'P1_X', 'sequence': {'value': 'MKV'}, "
          "'references': [cited]},\n"
          "        {'primaryAccession': 'P2', 'uniProtkbId': 'P2_X', 'sequence': {'value': 'MKA'}, "
          "'references': [cited]}]\n"
          '\n'
          '# Code writes the request from the subject; both copies of the steps give the same request and '
          'answer.\n'
          'registry = SimpleNamespace(_check_sequence_operand=lambda ref, scope: None,\n'
          "    store=SimpleNamespace(subject_molecule=lambda ref: 'protein'), _sequence=lambda ref: 'mkv',\n"
          "    _source=lambda provider, body, **keywords: {'id': 'source_1'},\n"
          "    clients=SimpleNamespace(uniprot_search='search-client'))\n"
          "client, request = one_file.identity_request(registry, {'subject_ref': 'subject_1'}, {})\n"
          "assert request == {'query': 'checksum:' + hashlib.md5(b'MKV').hexdigest().upper(), 'size': 10}\n"
          "assert split.identity_request(registry, {'subject_ref': 'subject_1'}, {}) == (client, request)\n"
          "page = SimpleNamespace(content=json.dumps({'results': rows}).encode(), request=request, "
          'transport={})\n'
          "answer = one_file.publish_identity(registry, {'subject_ref': 'subject_1'}, {}, page)\n"
          "assert answer == split.publish_identity(registry, {'subject_ref': 'subject_1'}, {}, page)\n"
          "assert answer[0]['rejected_records'] == [{'record_index': 1, 'reason': "
          "'full_sequence_not_equal'}]\n"
          '\n'
          '# The retained page: two candidates by checksum, one whose whole residue string equals the '
          "target's.\n"
          "store.records['source_1'] = {'id': 'source_1', 'provider': 'uniprot',\n"
          "    'request_ref': store.artifact(json.dumps({'request': request}), 'application/json'),\n"
          "    'artifact_ref': store.artifact(page.content, 'application/json')}\n"
          "assert target_record_refs(store, subject_ref='subject_1') == ['reference_P1']\n"
          "listed = record_publications(store, record_ref='reference_P1')\n"
          "assert listed[0]['pmcid'] is None and listed[0]['abstract'].startswith('[Listed by uniprot for "
          "P1')\n"
          "assert resolve_queries(listed) == [{'query': '(EXT_ID:11) AND SRC:MED', 'size': 1}]\n"
          "found = json.dumps({'resultList': {'result': [{'pmcid': 'PMC11', 'pmid': '11', 'abstractText': "
          "'x'}]}})\n"
          'listed = with_full_text(listed, [found.encode()])\n'
          "unopenable = {'pmcid': None, 'pmid': '44', 'doi': None, 'title': 't'}\n"
          "ranked = [{'pmcid': 'PMC9', 'pmid': '9', 'doi': None, 'provider_rank': 1}]\n"
          'merged = merge_listed(ranked, [*listed, *listed, unopenable])   # the same paper listed twice is '
          'added once\n'
          "assert [(hit['pmcid'], hit['provider_rank']) for hit in merged] == [('PMC9', 1), ('PMC11', 2)]\n"
          'assert listed_without_full_text([*listed, unopenable]) == 1\n',
 'runs': 'python',
 'seen_in': (('literature/literature_record_publications.py',
              'the code-run half of the path: target_record_refs (finds the retained lookups by the checksum '
              'prefix, compares every row again, holds equal rows as reference records), record_publications '
              '(the whole list as hits marked partial, with reported_scope), resolve_queries and '
              'with_full_text (PMCIDs by PubMed id in batches of RESOLVE_BATCH), merge_listed and '
              'listed_without_full_text, and the PARTIAL_LIST text; its docstring says why the list is a '
              'lead and partial'),
             ('literature/experimental_activity_evidence_literature_sequence_discovery.py',
              'the plain copy of the lookup steps, with everything in one file: protein_operand and '
              'identity_request (code writes the checksum query from the subject), publish_identity (equal '
              'rows kept, others rejected with their reason), references (custody, index bound and equality '
              'checked again before a page of citations), and the forms, row summary and answers written out '
              'inline'),
             ('literature/sequence_homology_evidence_literature_sequence_discovery.py',
              'the variation: the same four steps, the same checks and errors, but the forms and both '
              'answers are imported from records/sequence_discovery_values.py, so only the steps that touch '
              'custody live here; it also names the two tools (IDENTITY_TOOL, REFERENCES_TOOL)'),
             ('records/sequence_discovery_values.py',
              'the values the split copy imports: identity_schema, references_schema, identity_result and '
              'reference_results, functions of their arguments alone; its first line says custody remains at '
              'the host call boundary'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              'list_record_publications runs the whole path as one automatic unit (lookup with the subject '
              'alone, target_record_refs, record_publications, the PMCID requests, with_full_text) and keeps '
              'the list as one artifact; decide() calls it after the provider search and before the hits are '
              "scored; CHILD_GUIDANCE tells the model what a hit beginning '[Listed by' is"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              'listing_subjects picks the protein subjects that carry a sequence; listed_hits reads the held '
              "list back; merge_listed adds it after the provider's hits; listed_publications tells the "
              'model the list is partial and how many listed papers cannot be opened'),
             ('literature/search_result_assessment.py',
              'IDENTIFIERS (pmcid, pmid, doi) compared by merge_listed; provider_hits reads the PMCID '
              'responses, keeping only hits with a PMCID; hit_candidate makes a merged hit a candidate like '
              'any other'),
             ('tools/experimental_activity_evidence_tools.py',
              'offers the lookup and the citation page in its catalog with descriptions that say they are '
              'leads; _acquisition_request and _perform call identity_request, publish_identity and '
              'references of the one-file copy'),
             ('tools/sequence_homology_evidence_tools.py',
              'the same two catalog tools, calling the split copy; here the Episode chooses them like any '
              'other tool'),
             ('readers/source_sequences.py',
              "scan reuses the split copy's protein_operand to read and check the query sequence")),
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/a_partial_list_from_the_targets_own_records_merged_into_the_hits.py',
               'the Episode that runs this path: when the listing runs in its loop and what the model then '
               'picks among'),
              ('records/lessons/sequence_discovery_values/identity_result/from_a_held_protein_sequence_to_its_own_database_records_and_a_page_of_their_citations_as_leads.py',
               'the model-chosen two-call path over the same lookup: the closed forms, what the answer made '
               'from the checksum page holds, and the citations a page at a time with a pointer back to '
               'each'),
              ('readers/lessons/sequence_homology_evidence_source_locations/locate/an_episode_reads_a_stored_source_by_byte_position_after_a_custody_check_and_every_position_it_is_given_can_anchor_a_record.py',
               'the custody check (received_source) the citation page starts with'),
              ('literature/lessons/search_result_assessment/ranked_hits/the_candidates_are_made_by_code_each_once_under_the_id_the_next_step_takes.py',
               "the same rule of one paper, one hit, by any shared identifier, inside the provider's own "
               'list, and why only a hit with a PMCID can be opened'))}
