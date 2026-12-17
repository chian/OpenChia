LESSON = {'topic': "A sequence is normalized by one parser before it is counted, hashed or compared, and a file's "
          'records are read apart so one bad record renumbers no other',
 'use_when': 'turning supplied sequence text into the sequence a job runs on, a digest to compare with what '
             'an outside service returned, or an address of each record of a multi-record file, where the '
             'molecule may not be known yet',
 'files': ('task.py',),
 'says': 'What the parser does (cleaning, the issues it names beside a record, what it refuses) is taught by '
         'the lesson on the reader that holds the same function (leads_to below). This lesson is about how '
         'the callers use it, which is the pattern: the sequence is cleaned once, by this parser, and every '
         'later number is taken from the cleaned sequence.\n'
         'A job takes its query from it: the BV-BRC route reads the query file (raw or FASTA by its first '
         'character), requires exactly one record (bvbrc_blast_job_requires_a_single_query_sequence), and '
         'builds the query FASTA, the length and the digest sequence_sha256 from the normalized sequence and '
         "not from the file's text; an alignment route requires two or more sequences (feature identifiers "
         'given beside count) with distinct names. A remote answer is checked against that digest: the '
         'provider route parses the input the service reports as protein and, if it cannot be read, is not '
         "exactly one sequence or has a normalized sequence whose sha-256 differs from the request's "
         'sequence_sha256, refuses with remote_identity_conflict_input. So what was sent and what the '
         'service says it received are compared as the same cleaned thing, whatever whitespace or case the '
         'text carried.\n'
         "A file's records are read apart. In the FASTA source-record address each header slot is cut by its "
         'byte span in the original bytes and parsed by itself with the molecule left unspecified (the '
         "module's docstring: it never opens a file, infers a molecule, translates symbols or interprets a "
         'title); a slot that cannot be read gets its status and its code, and the others keep their '
         'ordinals, spans and digests, which the module states as the reason: an invalid sibling cannot '
         'renumber a later record. The file keeps one digest of its original bytes and each slot one of its '
         'normalized symbols; the module states that these measure different representations. The material '
         "reader does the same record by record, taking the name from the header's first word and counting "
         'repeats itself.\n'
         'The molecule is left unspecified where it is not yet known and is declared where it is; a declared '
         'molecule only adds issues to the record, it refuses nothing. SequenceRecord is the frozen record '
         '(name, sequence, description, occurrence, issues, with to_dict). parse_fasta (not in the '
         'experimental-activity copy) is parse_sequences on FASTA with the molecule dna, or protein when '
         'protein=True; it defaults to dna, so protein text read without the flag is reported with issues '
         'and not refused. No file of this library calls it.\n'
         'Fixed numbers: none; the alphabets are the definition of each declared molecule.',
 'shows': 'import hashlib\n'
          'from function_library.records.sequence_homology_evidence_domain import parse_sequences\n'
          "sent = parse_sequences('>q first\\nacgt\\nac\\n', format='fasta', molecule='unspecified')\n"
          "received = parse_sequences('ACGTAC', format='raw', molecule='unspecified')\n"
          'assert len(sent) == 1 and len(received) == 1\n'
          'digest = lambda records: hashlib.sha256(records[0].sequence.encode()).hexdigest()\n'
          'assert digest(sent) == digest(received)',
 'runs': 'python',
 'with': ('SequenceRecord', 'parse_fasta'),
 'seen_in': (('records/*_evidence_domain.py',
              'the parser is the same in the five copies; parse_fasta is in all but the '
              'experimental-activity copy'),
             ('jobs/bvbrc_job_route.py',
              '_blast_prepare reads the single query and takes length and sequence_sha256 from the '
              'normalized sequence; _msa_prepare requires two or more sequences with distinct names'),
             ('jobs/provider_jobs.py',
              'the check that the sequence a remote service reports has the digest the request carried '
              '(remote_identity_conflict_input); the BLAST route requires a single query'),
             ('records/sequence_homology_evidence_blast_fasta_record_identity.py',
              'parse_blast_fasta_source_records: each header slot parsed apart with the molecule '
              'unspecified; per-slot status, codes and digests'),
             ('readers/material_parsing.py',
              "_record: each record's sequence normalized by a raw parse named by the header's first word"),
             ('readers/sequence_input_reader.py',
              'the same parser and record kept for the masking reader of one kind of evidence')),
 'leads_to': (('readers/lessons/sequence_input_reader/parse_sequences/one_normalizer_cleans_a_sequence_names_what_is_odd_beside_it_and_refuses_only_what_cannot_be_a_sequence_and_each_reader_calls_it_on_what_it_has_already_cut_out.py',
               'what the parser cleans, names and refuses, and why a refusal stops its whole input'),
              ('records/lessons/sequence_homology_evidence_blast_fasta_record_identity/parse_blast_fasta_source_records/a_record_of_a_supplied_sequence_file_is_addressed_by_its_header_slot_under_one_closed_key_and_a_missing_record_is_told_from_a_bad_one.py',
               'the reader that cuts each header slot by its byte span and parses it alone, and the closed '
               'key under which every statement about one record meets'))}
