LESSON = {'topic': 'Reading a GenBank or GenPept reply into controlled data without losing where each feature is, how '
          'certain its ends are, or that the sequence was not given',
 'use_when': 'turning a fetched sequence record into rows of features and a sequence: deciding what '
             'coordinate system the rows use, what an uncertain or open end means, what to do with a record '
             'whose sequence is undefined, and what a feature of a public record is allowed to be taken for',
 'files': ('task.py',),
 'says': 'parse_genbank(content) returns one mapping for each record of the reply, in order, each holding '
         'the accession, the sequence (or None), its length, the name, topology, accession list, version, '
         'cross-references, description, the annotations, the features and the features that had no '
         'location. It fixes four things so that they are never guessed afterwards. Coordinates: every '
         "position is zero-based and half-open (coordinate_system says so), taken from the parser's own "
         'parts, with the order of the parts of a compound location kept and its operator (join or order), '
         'and the strand of each part as +, - or unknown. Uncertain ends: each end keeps the class of its '
         'position (an exact position, a "before" or "after" position, a range and so on), its text, and a '
         'partial flag that is true for the open ends and false for the exact ones, and left unset (None) '
         "for any other class; the flag is said to describe the source's location markers and is not an "
         'inference of damaged sequence (partialness_basis). Remote references of a part (ref, ref_db) are '
         'kept. A sequence that the record does not give (an undefined sequence, as in a record that only '
         'names its contig) comes out as None with sequence_available false and the length from the header, '
         'never filled with placeholder bases. A feature with no location goes to the list of features '
         'without one with its qualifiers and a location text of None. Finally every record says '
         "interpretation: external_features_not_target_annotations: the features describe the source's own "
         "subject, and copying them onto the caller's target is a separate judgment that this reader does "
         'not make. The coordinates are the numbers of the record that was fetched. ncbi_sequence(accession, '
         'database, start, end) can fetch a stretch of a nucleotide record: it checks 0 <= start < end and '
         'sends them as the 1-based seq_start = start + 1 and seq_stop = end, and keeps those parameters in '
         'the request of the snapshot; the reply is then a record whose positions begin at the stretch, and '
         'the reader does not map them back onto the full accession. Whoever maps them reads the request '
         'that came with the snapshot first. A protein fetch asks for the GenPept form and a nucleotide '
         'fetch for the form with its parts. ncbi_search(database, term, size, offset) asks one page from a '
         'closed list of eight databases (gene, protein, nuccore, assembly, taxonomy, biosample, bioproject, '
         'pubmed) and any other is a ValueError; the caller pages by offset. In use, the tool that imports a '
         'snapshot makes one reference record per sequence, keeps the sequence as an artifact only when '
         'sequence_available, and leaves the features in the source (original_feature_context_in_source). '
         'Content that is not UTF-8 raises on decoding; there is no fixed number in it.',
 'shows': 'from function_library.acquisition.evolutionary_history_evidence_acquisition import parse_genbank\n'
          '\n'
          'text = "\\n".join([\n'
          '    "LOCUS       TEST1                     60 bp    DNA     linear   BCT 01-JAN-2000",\n'
          '    "DEFINITION  A made-up record.",\n'
          '    "ACCESSION   TEST1",\n'
          '    "VERSION     TEST1.1",\n'
          '    "FEATURES             Location/Qualifiers",\n'
          '    "     CDS             <10..>30",\n'
          '    "                     /product=\\"made up protein\\"",\n'
          '    "     CDS             join(35..40,45..55)",\n'
          '    "ORIGIN",\n'
          '    "        1 atgaaaaaaa aaaaaaaaaa aaaaaaaaaa aaaaaaaaaa aaaaaaaaaa aaaaaaaaaa",\n'
          '    "//",\n'
          '    "",\n'
          '])\n'
          'record = parse_genbank(text.encode())[0]\n'
          'open_ends, joined = record["features"]\n'
          'assert record["coordinate_system"] == "zero_based_half_open" and record["sequence_available"]\n'
          'assert open_ends["partial_start"] is True and open_ends["partial_end"] is True\n'
          'assert [(part["start"], part["end"]) for part in joined["segments"]] == [(34, 40), (44, 55)]\n'
          'assert joined["partial_start"] is False and joined["operator"] == "join"',
 'runs': 'python',
 'seen_in': (('acquisition/experimental_activity_evidence_acquisition.py',
              'the same reader; the tool of the experimental-activity Episode reads sequence snapshots with '
              'it'),
             ('acquisition/gene_context_evidence_acquisition.py', 'the same reader'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the same reader; ncbi_entrez_acquisition and the sequence tools import it from this copy'),
             ('acquisition/structural_homology_evidence_acquisition.py', 'the same reader'),
             ('tools/sequence_homology_evidence_tools.py',
              '_import for public.ncbi.sequence: one reference record per sequence, sequence kept only when '
              'available, features left in the source'),
             ('acquisition/ncbi_entrez_acquisition.py',
              'imports parse_genbank and SourceSnapshot from the sequence-homology copy')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               'what the snapshot of a sequence fetch keeps as its request, which whoever maps positions of '
               'a stretch back onto the whole record reads first'),
              ('readers/lessons/genbank_intake/native_value/an_annotated_record_is_projected_into_plain_entries_that_keep_every_class_every_uncertain_position_and_every_part_in_order_and_refuse_what_they_do_not_know.py',
               'the other reading of an annotated record, for a file read by an outside parser, which keeps '
               "each value's class and refuses a type it does not know"))}
