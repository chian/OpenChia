LESSON = {'topic': "A second, partial source of candidates (the papers a database cites for the target's own records) "
          'merged into the search hits, each paper once and marked as partial',
 'use_when': 'a curated but incomplete list kept for the exact item under study should add candidates to a '
             "search's results, without being taken as evidence and without opening the same item twice",
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': "Beside the hits of the query, the papers a database lists for the target's own records join the "
         'same list, as leads to read and never as evidence. Code runs this once, after the search, and only '
         "when the claim's subject is a protein with a sequence. A sequence-identity lookup finds the "
         "records whose complete residue string equals the target's: a checksum only finds the candidates, "
         'and every residue is compared. The papers each such record cites are read with the scope the '
         'database reports for each. Those with a PubMed identifier are looked up in Europe PMC for their '
         'PMCID and abstract, at most 25 identifiers a request, in as many requests as they need. Only a '
         'paper with a PMCID can be opened, so only those join the list, after the search hits and in the '
         "database's order, each paper once. A listed paper that shares a PMCID, PMID or DOI with a hit "
         "already there is that hit. Each added hit's description begins with where it came from and the "
         'words Partial list. The model is told separately which hits came from the list, that the list is '
         'partial (the papers the curators cited, not every paper that studied the protein), that the '
         "reported scope is the database's own wording and not a result, and how many listed papers could "
         'not be opened. Jev then scores these hits with the rest, and the model picks among all of them. '
         'The reason: what matters is the exact sequence the experimental data belong to, so that it is '
         "known how close the real evidence is to the target, and the target's own records are a sure link "
         'to papers on this very protein. Papers name proteins by name or database identifier, though, and '
         'almost no one looks them up by sequence, so the name search stays the main route and the '
         "database's list only adds to it. A lookup that does not complete is that go's outcome and adds "
         'nothing, and a target with no equal record adds nothing. The listing runs again in every run of '
         'this Episode, so each query its parent hands down also offers the listed papers no page has '
         'examined yet.',
 'shows': 'from function_library.literature.literature_record_publications import listed_without_full_text, '
          'merge_listed, resolve_queries\n'
          '\n'
          'hits = [{"pmcid": "PMC1", "pmid": "11", "doi": None, "provider_rank": 1},\n'
          '        {"pmcid": "PMC2", "pmid": None, "doi": "10.1/b", "provider_rank": 2}]\n'
          'listed = [{"pmcid": None, "pmid": str(n), "doi": None, "title": f"T{n}"} for n in range(100, '
          '130)]\n'
          '# Every listed PubMed id is looked up, 25 to a request.\n'
          'assert [request["size"] for request in resolve_queries(listed)] == [25, 5]\n'
          '# After the lookup: one paper is already a hit, one can now be opened, one still cannot.\n'
          'found = [{"pmcid": "PMC2", "pmid": "13", "doi": "10.1/b", "listed_by": "uniprot"},\n'
          '         {"pmcid": "PMC3", "pmid": "14", "doi": None, "listed_by": "uniprot"},\n'
          '         {"pmcid": None, "pmid": "15", "doi": None, "title": "no full text", "listed_by": '
          '"uniprot"}]\n'
          'merged = merge_listed(hits, found)\n'
          'assert [(hit["pmcid"], hit["provider_rank"], hit.get("listed_by")) for hit in merged] == [\n'
          '    ("PMC1", 1, None), ("PMC2", 2, None), ("PMC3", 3, "uniprot")]\n'
          'assert listed_without_full_text(found) == 1\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_record_publications/record_publications/the_papers_a_proteins_own_database_records_list_found_by_its_exact_sequence_join_the_search_hits_as_partial_leads.py',
               'The listing unit step by step: the checksum query written by code, every residue compared '
               'again, the PubMed identifiers turned into PMCIDs in requests of 25, and the merge after the '
               'search hits.'),
              ('records/lessons/sequence_discovery_values/identity_result/from_a_held_protein_sequence_to_its_own_database_records_and_a_page_of_their_citations_as_leads.py',
               'The other reader of the same list, where the model itself calls the lookup and reads a '
               "record's citations a page at a time, each with a pointer back to where it sits."),
              ('literature/lessons/search_result_assessment/ranked_hits/the_candidates_are_made_by_code_each_once_under_the_id_the_next_step_takes.py',
               "How the provider's own hits are read and joined by the same three identifiers the listed "
               'papers are merged on, and why a hit without a PMCID is passed over.'))}
