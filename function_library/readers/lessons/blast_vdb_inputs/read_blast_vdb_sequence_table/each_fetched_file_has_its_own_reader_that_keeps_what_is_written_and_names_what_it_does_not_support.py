LESSON = {'topic': 'Each kind of fetched file about a searched collection has its own reader, which keeps what the '
          'file writes as it is written and names by a code and a place what it could not read or does not '
          'support; the readers differ only where their formats differ',
 'use_when': 'reading files that someone else fetched about the things a search ran over (a table of runs '
             'and samples, a sequence record with annotated features, the printed output of a command that '
             'extracted chosen entries) into records that a later step joins and checks, where nothing may '
             'be approximated, repaired or silently dropped, where an output can be read perfectly and still '
             'be incomplete, and where an organism named in a file must keep the scope it was named for',
 'files': ('task.py',),
 'says': 'The point. There is one reader for each format, chosen by the format the source names (the '
         "metadata reader calls parse_ncbi_sra_runinfo for a source whose parser is 'runinfo_csv', "
         "parse_ncbi_gbseq_vdb_metadata for 'ncbi_gbseq_xml', and parse_blast_vdb_member_sequences for the "
         "entry table), never by guessing from the content. Every reader takes the file's bytes and gives "
         "back a parse result of one shape: the file's sha256 and size, its whole text, the records (the "
         'plain reader holds rows in their place), and the issues. It keeps what the file writes as it is '
         'written and names, by a code and the place it stands, what it could not read or does not support; '
         'the parts it could read are kept beside that, and nothing is approximated or filled in. The later '
         'steps (the join through stated links, the re-reading of a saved row) rely on exactly this.\n'
         '\n'
         'What all of them do the same.\n'
         "- Bytes that are not UTF-8 give no records and one 'format_unsupported' issue. What goes wrong in "
         "a file's content comes back as an issue, not as an exception (only a number cell too long for "
         'Python to turn into an integer escapes this: the entry-table reader against the request and the '
         "GBSeq reader raise on it, where the plain reader names it 'integer_conversion_unavailable' and the "
         'run table reader stops reading with an issue). A reader raises for a call it cannot make sense of: '
         'contents that are not bytes, a blank source name, a source version given blank (the two readers of '
         'the entry table also refuse none), and in parse_blast_vdb_member_sequences a bad request context.\n'
         '- Identifiers are kept as spelled, under the namespace the format gives them, with no version '
         "split off and no namespace inferred: the run table's five columns under their own namespaces, a "
         'GBSeq accession-version whole as the value under NCBI.Nucleotide (its spelling already holds the '
         "version) and its other sequence ids under NCBI.Seq-id, the entry table's printed identifier and "
         'accession under NCBI.Seq-id.\n'
         '- Every record is made in one place (_emit): a record key of the source name and its ordinal, a '
         "pointer '/records/N', its kind (dataset, sample, member, feature), its parent's record key, the "
         "extraction method 'native_parser', and a native record that holds the whole input text together "
         "with the record's own place in it (a run table row's number, line span, headers and cells; a "
         "GBSeq's XML and a feature's XML; an output row with the extraction context it was read under). "
         'That is what lets a saved row be read again from what it holds.\n'
         "- A sequence is kept only when its letters belong to the molecule's alphabet and their number "
         'equals the length the file declares; it is kept with lines joined, upper-cased, with its length '
         "and the sha256 of its letters. A sequence that fails is not kept and 'sequence_length_conflict' "
         'says so. The calculators check a saved sequence the same way again.\n'
         "- An organism number keeps the scope it was stated for: 'sample_context' from a run table, "
         "'entity_organism' from a sequence record's source feature, 'unknown' (and no number) for a row of "
         "the entry table. Of the joined rows, the calculators take a hit's taxon only from those scoped "
         "'entity_organism' or 'reported_subject' (beside the taxids the search report itself gives) and "
         "keep 'sample_context' taxa apart, per sample.\n"
         '\n'
         'The plain reader and what each variant adjusts.\n'
         'read_blast_vdb_sequence_table is the plain layer and says only what is lexically there. It splits '
         'the extraction output on line ends and tabs and gives one row per line with nothing filtered: the '
         'row and line number, all cells, the four named fields when there are four, the length as an '
         'integer only when the cell is all digits (zero is kept), and per row what is odd: '
         "'column_count_invalid', 'field_empty', 'field_unavailable' for N/A, 'integer_lexeme_invalid', "
         "'integer_conversion_unavailable'. It knows no request and no completion, and its result holds "
         'rows, not records.\n'
         '\n'
         'parse_blast_vdb_member_sequences adjusts it by reading those rows against what was asked for; it '
         'only reads the output and never runs the command. Its extraction context names the dataset, the '
         "selected input, the snapshot, the entries asked for, the command's return code and whether its "
         'producer finished; a context whose output format is not exactly identifier, accession, length, '
         "sequence, or that asks for 'all', is refused. A row that is not four non-empty cells, or holds "
         "N/A, becomes no record and is named 'metadata_native_extraction_unverified' with its number and "
         "cells. A row is linked to the asked-for entry whose value equals the row's identifier, its "
         "accession, or the identifier without a leading 'gnl|SRA|'; with exactly one such entry, the entry "
         'as the caller wrote it is added to the identifiers and becomes the member identifier, and '
         "otherwise the first printed identifier stands and 'member_identifier_unlinked' is named. Only the "
         "value is compared there, not the entry's namespace or version; the join later compares whole "
         'identifiers. A reported length of zero gives no sequence. After the rows one issue, '
         "'execution_completion_unqualified', lists the entries that no row matched alone, with the return "
         'code and the producer flag, whenever an entry is missing, the return code is not zero or the '
         'producer did not finish; the rows read stay records. A designer wants this adjustment when an '
         'output can be read perfectly and still be incomplete, as with any command that prints only the '
         'entries it found: reading and completion are two facts, the second needs the request, and the '
         'entries missing are named so that whoever decides is shown them rather than a count.\n'
         '\n'
         'parse_ncbi_sra_runinfo adjusts the shape for a table whose rows name two things. The CSV is read '
         "strictly, row by row: each row of the header's width gives a record of kind dataset identified by "
         'its Run, and, when Sample or BioSample is filled, a record of kind sample whose parent is that '
         "dataset record, so the run-to-sample link is the file's own and the join later requires it. The "
         "TaxID gives a number only when it is plain digits and not zero, scoped 'sample_context': it names "
         'the organism of the sample the run came from, not of any sequence in the run. Spots and bases are '
         'kept as native counts in their own units and never fill a count of reads. A blank line is passed '
         'over; a row of the wrong width is named with its number, line span and cells and reading goes on; '
         'repeated or empty headers, a quoting error, a number too long to convert or an empty file stop the '
         'reading with one issue, and the rows already read stay. A designer wants this adjustment when a '
         'column looks like the organism of the thing searched but describes where a sample came from.\n'
         '\n'
         'parse_ncbi_gbseq_vdb_metadata adjusts the shape for a nested record that is parsed whole. A '
         'document that declares entities, fails to parse (the issue gives the position) or has a root other '
         'than GBSeq or GBSet gives no records; an entry of a set that is not a GBSeq is named by its number '
         'and the others are read. Each GBSeq is a member record and each of its features a feature record '
         'whose parent is the member, the feature named by its place in this file '
         '(NCBI.GBSeq.Feature:<source>#GBSeq/N/feature/M), never by a locus tag. The molecule type chooses '
         'the alphabet (AA protein; DNA, RNA, mRNA, tRNA, rRNA, ncRNA, tmRNA nucleotide; any other gives no '
         "sequence). A location is understood only as one span 'a..b' or 'complement(a..b)', kept as a "
         'zero-based half-open interval with a strand; any other form (a join, a partial marker, a remote '
         "span) leaves the feature with no segments and 'feature_location_unavailable' carrying the location "
         'as written, and the feature record is still kept. Intervals the file also gives only confirm a '
         'location the reader understood (one interval, same bounds, no other sequence, not between bases, '
         'the complement flag agreeing); otherwise the segments are dropped with '
         "'feature_location_conflict'; they never stand in for a location the reader does not support. The "
         "organism comes only from a 'taxon:N' reference on the source feature, scoped 'entity_organism'; "
         "two different give none and 'taxonomy_lineage_conflict'. A codon start, translation table or "
         'translation is taken only when its qualifier occurs once, a codon start only when it is 1, 2 or 3. '
         'EC_number, product and function qualifiers become function assignments with the qualifier as their '
         'evidence. A feature with no key or no location keeps no feature data and names what is missing; a '
         'qualifier with no name is left out with an issue. A designer wants this adjustment when a field '
         'may be written in forms a later computation cannot use exactly: support the exact forms, and name '
         'the rest as written instead of approximating.\n'
         '\n'
         'Where the format decides what survives a break: a format read row by row (the CSV) keeps the rows '
         'before a fault; a format parsed whole (the XML) keeps nothing at all when the document fails to '
         'parse, not even the entries before the fault, though each entry inside a readable document is '
         'still taken on its own.\n'
         '\n'
         "Fixed values. The four-column output format, the 'N/A' marker, the 'gnl|SRA|' prefix, the five run "
         'table columns and their namespaces, the molecule types, the location forms and the codon starts 1 '
         "to 3 are the vocabularies of the files' own formats. No decision of an Episode turns on them.",
 'shows': 'from function_library.readers.blast_vdb_inputs import (\n'
          '    read_blast_vdb_sequence_table, parse_blast_vdb_member_sequences, parse_ncbi_sra_runinfo, '
          'parse_ncbi_gbseq_vdb_metadata)\n'
          '\n'
          '# The plain reader keeps every line as a row and only names what is odd in it.\n'
          'output = b"gnl|SRA|SRR1.1\\tSRR1.1\\t4\\tACGT\\nx\\tN/A\\t3\\tACG\\n"\n'
          'table = read_blast_vdb_sequence_table(output, source_ref="entries.tsv", source_version="v1")\n'
          'assert [[i["code"] for i in row["issues"]] for row in table["rows"]] == [[], '
          '["field_unavailable"]]\n'
          '\n'
          '# The same bytes read against what was asked for: the odd row is no record, and an entry that '
          'never came back is named.\n'
          'asked = {"namespace": "NCBI.SRA.Run", "value": "SRR1.1", "version": None}\n'
          'absent = {"namespace": "NCBI.SRA.Run", "value": "SRR9", "version": None}\n'
          'context = {"dataset_key": "d", "selected_input": {"kind": "accession", "value": "SRR1"},\n'
          '           "snapshot": {"release": None, "snapshot_id": None, "manifest_sha256": None},\n'
          '           "entry_identifiers": [asked, absent], "native_returncode": 0, "producer_complete": '
          'True,\n'
          '           "include_filtered_reads": None, "reference_selection": None, "outfmt": '
          '"%i\\t%a\\t%l\\t%s",\n'
          '           "source": {"source_ref": "s", "pointer": ""}}\n'
          'members = parse_blast_vdb_member_sequences(output, source_ref="entries.tsv", source_version="v1", '
          'extraction_context=context)\n'
          'assert len(members["records"]) == 1 and '
          'members["records"][0]["source_entity"]["member_identifier"] == asked\n'
          'assert members["issues"][-1]["code"] == "blast_vdb_execution_completion_unqualified"\n'
          'assert members["issues"][-1]["details"]["missing_entries"] == [absent]\n'
          '\n'
          "# A run table: the taxid is the sample's context, and a short row is named and passed over.\n"
          'runs = '
          'parse_ncbi_sra_runinfo(b"Run,Sample,BioSample,TaxID,spots,bases\\nSRR1,SRS1,SAMN1,9606,10,1000\\nSRR2,SRS2\\n",\n'
          '                              source_ref="runinfo.csv", source_version="v1")\n'
          'assert [r["source_entity"]["kind"] for r in runs["records"]] == ["dataset", "sample"]\n'
          'assert runs["records"][0]["taxid_scope"] == "sample_context"\n'
          'assert runs["records"][0]["native_record"]["counts"] == {"spots": 10, "bases": 1000}\n'
          'assert [i["code"] for i in runs["issues"]] == '
          '["blast_vdb_metadata_native_extraction_unverified"]\n'
          '\n'
          '# A GBSeq record: a contiguous location is kept exactly, a joined one is named and left without '
          'segments.\n'
          'def feature(key, location, name, value):\n'
          '    return ("<GBFeature><GBFeature_key>" + key + "</GBFeature_key><GBFeature_location>" + '
          'location + "</GBFeature_location>"\n'
          '            "<GBFeature_quals><GBQualifier><GBQualifier_name>" + name + '
          '"</GBQualifier_name><GBQualifier_value>" + value\n'
          '            + "</GBQualifier_value></GBQualifier></GBFeature_quals></GBFeature>")\n'
          'document = ("<GBSet><GBSeq><GBSeq_moltype>DNA</GBSeq_moltype><GBSeq_length>8</GBSeq_length>"\n'
          '            '
          '"<GBSeq_accession-version>AB1.1</GBSeq_accession-version><GBSeq_sequence>acgtacgt</GBSeq_sequence>"\n'
          '            "<GBSeq_feature-table>" + feature("source", "1..8", "db_xref", "taxon:562")\n'
          '            + feature("CDS", "join(1..2,4..8)", "product", "kinase") + feature("CDS", '
          '"complement(2..7)", "EC_number", "2.7.1.1")\n'
          '            + "</GBSeq_feature-table></GBSeq></GBSet>").encode()\n'
          'member, plain, joined, reverse = parse_ncbi_gbseq_vdb_metadata(document, source_ref="g.xml", '
          'source_version=None)["records"]\n'
          'assert member["taxid"] == 562 and member["taxid_scope"] == "entity_organism" and '
          'member["sequence"]["symbols"] == "ACGTACGT"\n'
          'assert joined["feature"]["segments"] == [] and [i["code"] for i in joined["issues"]] == '
          '["blast_vdb_feature_location_unavailable"]\n'
          'assert reverse["feature"]["segments"] == [[1, 7]] and reverse["feature"]["strand"] == -1\n'
          '\n'
          '# Every record carries the whole text it was read from.\n'
          'assert all(r["native_record"]["input_text"] for r in members["records"] + runs["records"] + '
          '[member, plain])\n',
 'runs': 'python',
 'seen_in': (('readers/blast_vdb_inputs.py',
              'read_blast_vdb_sequence_table is the plain lexical layer: one row per line, nothing filtered, '
              'each odd cell named'),
             ('readers/blast_vdb_inputs.py',
              "parse_blast_vdb_member_sequences reuses the plain reader's rows and adds the request: the "
              'context check, the link of a row to one asked-for entry, and the completion issue that names '
              'what never came back'),
             ('readers/blast_vdb_inputs.py',
              'parse_ncbi_sra_runinfo: a dataset record and a child sample record per row, taxid scoped '
              "'sample_context', spots and bases in their own units"),
             ('readers/blast_vdb_inputs.py',
              "parse_ncbi_gbseq_vdb_metadata: member and feature records, only 'a..b' and 'complement(a..b)' "
              "locations, organism from the source feature scoped 'entity_organism', function assignments "
              'from three qualifiers'),
             ('readers/blast_vdb_inputs.py',
              'the same in all: _parsed_start (the result shape, sha256 and size, non-UTF-8 named), _emit '
              '(the one place a record is made, with its whole native text), _symbols (the alphabet and '
              'declared-length check of a sequence)'),
             ('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              '_vdb_units picks the reader by the parser the source names, and refuses an entry-table '
              'extraction whose selected input, snapshot or filtered-reads setting disagrees with its '
              'dataset record (the gene context and evolutionary history copies hold the same code)'),
             ('calculations/sequence_homology_evidence_blast_vdb_calculators.py',
              '_metadata re-checks each saved sequence with the same _symbols; of the joined rows, a '
              "subject's taxa are taken only from those scoped 'entity_organism' or 'reported_subject', and "
              "'sample_context' taxa are kept per sample (the other two evidence-kind copies hold the same "
              'code)')),
 'leads_to': (('readers/lessons/blast_vdb_inputs/populate_blast_vdb_sheet/from_the_programs_files_to_a_sheet_that_can_be_checked_again_from_what_it_holds.py',
               'The path these readers are the first step of, and why each record keeps its whole native '
               'text.'),
              ('readers/lessons/blast_vdb_inputs/bind_blast_vdb_metadata/read_records_reach_the_sheet_only_through_stated_links_and_a_closed_check.py',
               'Where the records these readers give are joined to the datasets, samples, members and '
               'features of a search.'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/a_hit_is_tied_to_a_member_a_sample_a_feature_a_sequence_or_an_organism_only_through_a_stated_link_and_a_tie_that_would_need_a_guess_is_reported_unavailable.py',
               'Where the scope a reader puts on an organism number decides whether it counts as the taxon '
               'of a hit or is listed under its sample.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_vdb_function_metadata/populate_native_blast_vdb_function_sheets/a_function_reaches_a_searchs_function_sheet_from_the_databases_own_feature_records_or_from_a_supply_whose_scope_is_declared_and_supply_never_decides_whether_the_evidence_exists.py',
               "Where the function assignments the sequence record reader makes from a feature's qualifiers "
               'are read into the function sheet, tied to the feature and never to the whole sequence.'))}
