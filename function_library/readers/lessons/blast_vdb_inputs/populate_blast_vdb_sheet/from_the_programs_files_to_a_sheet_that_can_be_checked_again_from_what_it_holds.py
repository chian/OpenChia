LESSON = {'topic': 'From the files an outside program wrote to a saved sheet that can be checked again from what it '
          'holds',
 'use_when': 'building a saved record from several files fetched by someone else (a run table, a feature '
             'record, a table of sequences) where later code must be able to trust each extracted field '
             'without opening the original file, and where an unverified field must be named rather than '
             'used',
 'files': ('task.py',),
 'says': 'The pieces, in the order they are used: the three parsers (parse_ncbi_sra_runinfo, '
         'parse_ncbi_gbseq_vdb_metadata, parse_blast_vdb_member_sequences) each turn one file into records '
         'and name what they could not read; bind_blast_vdb_metadata joins those records to the datasets, '
         'samples, members and features the search is about, only through links that were stated; '
         'populate_blast_vdb_sheet keeps the search and everything bound to it in one closed sheet; the '
         'calculators then check the sheet and work from it. The module states that fetching, choosing which '
         'resource to use, scoring confidence and inferring an alias do not happen in it, and that custody '
         'of the outside files stays with the acquiring caller.\n'
         '\n'
         'What makes the saved sheet checkable without the file: each parsed record carries the whole native '
         "text it was read from (every record of a run table holds the table's full text with its own row, "
         'line span, headers and cells; a feature record holds the whole document and its own XML; a '
         'sequence row holds the whole output and the extraction context it was read under), and the parse '
         "result that holds the records carries the file's sha256 and size. A record bound into the sheet "
         'keeps its whole native record (and so the native text) and its payload fields; the sha256 and size '
         'stay on the parse result and are not in the bound row. The calculator then calls the check of a '
         "saved row ('_recheck_metadata'): it reads the row's own native text again with the parser the "
         "row's format names and requires every field of the payload to equal what is saved. A row whose "
         'fields do not come out of its own text again is reported as '
         "'metadata_native_extraction_unverified' and not used. A row supplied explicitly (extraction method "
         "'supplied_explicit') is not re-read, since it has no file. A row whose format has no parser in "
         'this module (taxonomy xml, assembly json, score-matrix text) can only pass as supplied explicitly: '
         'the re-reading returns nothing for it and the check fails.\n'
         '\n'
         'The same test is made when the sheet is made: bind_blast_vdb_metadata re-reads each parsed result '
         'and compares record by record with what it was given, so a parsed result altered after parsing is '
         'marked unverified at the join, not later. Each of the three evidence-kind copies of the metadata '
         'reader calls the pieces in the same order for each search: parse each source by its named parser '
         '(refusing the extraction when the selected input, snapshot or filtered-reads setting of an '
         'entry-table extraction disagrees with the dataset record it is for), check against the parse '
         'results the pointers into parsed files that the supplied payload leaves pending (a unit whose '
         'pointer does not come out available is left out), bind, remove metadata keys that did not bind '
         'with an issue at the place that named them, then populate. A failure at any of these leaves that '
         "search's unit out with an issue and the others go on.\n"
         '\n'
         'Circumstance: the files are fetched by another party, the sheet is saved and used later and '
         'elsewhere, and reading is deterministic and the inputs small enough to keep whole inside the '
         'sheet. Where the input is large, the copy of it in every record is costly; where reading is done '
         'by a model, re-reading cannot be required to give the same result, so another check is needed.',
 'seen_in': (('readers/blast_vdb_inputs.py',
              'parse_* keep native_text and native_record; _reparse and _recheck_metadata re-read a saved '
              'row from its own text; bind_blast_vdb_metadata marks records unverified; '
              'populate_blast_vdb_sheet closes the sheet'),
             ('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              '_vdb_units is the path run for each search: parse, qualify, bind, drop unresolved keys with '
              'an issue, populate (the gene context and evolutionary history copies hold the same path)'),
             ('calculations/sequence_homology_evidence_blast_vdb_calculators.py',
              '_metadata re-checks every bound row before it is used; calculate_blast_vdb_components checks '
              'the sheet first')),
 'leads_to': [('readers/lessons/blast_vdb_inputs/bind_blast_vdb_metadata/read_records_reach_the_sheet_only_through_stated_links_and_a_closed_check.py',
               'The join step of this path, through stated links only, and the closed check that refuses the '
               'whole sheet when a part or a reference does not hold.'),
              ('readers/lessons/blast_vdb_inputs/read_blast_vdb_sequence_table/each_fetched_file_has_its_own_reader_that_keeps_what_is_written_and_names_what_it_does_not_support.py',
               'The first step: one reader for each format of fetched file, each keeping the whole native '
               'text in every record it makes.'),
              ('readers/lessons/blast_hsp_site_inputs/validate_blast_hsp_column_sheet/a_saved_sheet_carries_its_inputs_and_is_made_again_from_them_and_refused_unless_identical.py',
               'The same trust for a sheet made by one reader from one result, where the whole sheet is made '
               'again from the inputs it keeps and refused unless identical.'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/a_hit_is_tied_to_a_member_a_sample_a_feature_a_sequence_or_an_organism_only_through_a_stated_link_and_a_tie_that_would_need_a_guess_is_reported_unavailable.py',
               'How the calculator, after reading each bound row again, ties hits to members, samples and '
               'organisms only through stated links.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'The larger path this one runs inside for each search: facts supplied about the captured '
               'files lowered to the bytes they name and kept with a status, merged where sources disagree, '
               'before the archive sheet is made.')]}
