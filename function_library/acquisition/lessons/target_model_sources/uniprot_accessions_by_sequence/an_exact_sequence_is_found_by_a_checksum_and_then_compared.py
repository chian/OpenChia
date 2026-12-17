LESSON = {'topic': 'Finding the entries that hold exactly this sequence: a checksum narrows, the sequence decides',
 'use_when': 'an Episode must go from a bare sequence to the entries of a public database that hold that '
             'very sequence, and what comes back must be controlled facts a later step can rank, not names '
             'or descriptions',
 'files': ('task.py',),
 'says': 'Ask the service for the rows that share a checksum of the sequence, then keep only the rows whose '
         "own sequence equals the target's, letter for letter and in length. A checksum can in principle "
         'give the same value for two different sequences, so it only narrows; the comparison is what makes '
         'an entry exact. The rows that share the checksum but differ in sequence are not hidden: their '
         "number comes back as 'collisions', beside 'rows_seen', so a reader can see what was set aside. "
         'uniprot_crc64 is the checksum UniProt searches by (the CRC64 of the sequence text, 16 upper-case '
         'hex digits); it is worked out locally and the query carries only the checksum, not the sequence.\n'
         "What comes back is controlled: {'status': 'found'|'not_found', 'crc64', 'accessions': "
         "[{'accession', 'reviewed', 'annotation_score'}], 'truncated', 'rows_seen', 'collisions'}. The "
         'accessions are ordered reviewed first, then higher annotation score, then by accession, so the '
         'same reply always gives the same order. No protein name is returned, on purpose: the name of an '
         'entry whose sequence is identical is not structural evidence, and it does not pass through this '
         'path.\n'
         "A sequence with no entry is the answer 'not_found', not an error; a reply that is not 200 raises, "
         'and so does a sequence that is not upper-case standard amino acids (it is refused before any '
         "request). If UniProt held more rows than one page, 'truncated' says so, and the accessions are "
         'then those of the page seen, not all of them: a caller that needs every entry must know that.\n'
         'Fixed numbers: UNIPROT_PAGE_SIZE (500) is the page size asked for; the reply says when it was not '
         "enough ('truncated'), and no decision of an Episode turns on it.",
 'shows': 'from function_library.acquisition.target_model_sources import uniprot_crc64, '
          'uniprot_accessions_by_sequence\n'
          '\n'
          "cspa = 'MSGKMTGIVKWFNADKGFGFITPDDGSKDVFVHFSAIQNDGYKSLDEGQKVSFTIESGAKGPAAGNVTSL'\n"
          "assert uniprot_crc64(cspa) == 'CED47F00BF18A49B'\n"
          'try:\n'
          "    uniprot_accessions_by_sequence('acd')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'target_sequence_must_be_upper_case_standard_amino_acids'\n"
          'else:\n'
          "    raise AssertionError('a sequence with lower-case letters must be refused before any request')",
 'runs': 'python',
 'with': ('uniprot_crc64',),
 'seen_in': (('acquisition/target_model_sources.py',
              'uniprot_crc64 and _crc64_table: the checksum worked out locally; '
              'uniprot_accessions_by_sequence: query by checksum, keep the rows whose sequence and length '
              "equal the target's, count the rest as collisions, sort, report truncation"),
             ('tools/structure_search_child.py',
              'imports PROTEIN_ALPHABET from this file, the same test of a sequence the standard amino acids '
              'that this lookup and esmfold_model refuse a sequence by')),
 'leads_to': (('acquisition/lessons/target_model_sources/alphafold_model/a_model_of_a_sequence_from_its_exact_entry_or_predicted_and_read_alike.py',
               'the next step on an accession this lookup returns: fetching the model of that entry'),
              ('literature/lessons/literature_record_publications/record_publications/the_papers_a_proteins_own_database_records_list_found_by_its_exact_sequence_join_the_search_hits_as_partial_leads.py',
               'the same rule, a checksum gives candidates and the full sequence decides, used to turn a '
               "protein's own records into paper leads for a search"))}
