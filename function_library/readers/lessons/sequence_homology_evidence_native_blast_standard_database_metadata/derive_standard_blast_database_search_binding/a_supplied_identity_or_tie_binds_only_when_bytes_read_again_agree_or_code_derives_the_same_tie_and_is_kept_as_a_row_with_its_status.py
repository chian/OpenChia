LESSON = {'topic': 'A tie between something captured and an identity someone supplied (which subject a query is, '
          'which whole sequence a hit is, which database and stage a search belongs to, which prepared query '
          'a report was run on) is made only when bytes read again agree or code derives the same tie from '
          "the job; the thing is kept either way, with the tie's status, a supplier can confirm a tie that "
          'code derives and never change it, and the two readers differ in when a tie is proven and how much '
          'it must match',
 'use_when': "attaching an identity to an input or a result of an outside program's run (which sequence a "
             'query record is, which full reference sequence a hit matched, which database a report was '
             'searched against, which of several queries a report was run on) when the identity is supplied '
             'by someone else or could be guessed, a later calculation will rely on it, and later steps must '
             'know whether each tie was proven, could not be looked at, or was found wrong',
 'files': ('task.py',),
 'says': 'The point. A tie is never asserted into the record. It binds only when one of two things holds: '
         'the bytes it names are read again from the capture and agree in every stated respect (symbols, '
         'molecule, length, sha256), or code derives the same tie from the job and the proven custody of '
         'what was searched. Whatever happens, the thing being tied is kept, read from the bytes that were '
         "really read, beside a status: 'available' (bound), 'unavailable' (nothing was supplied, or, except "
         "for a supplied proof, the bytes to check it were not there) or 'incompatible' (two candidates, or "
         'a check failed), with an issue naming the failed check. One exception, in the reader of every '
         'kind: where code derives no search-to-database tie, a single supplied tie is used as it was given '
         '(see the variation). Every tie requires exactly one candidate: two relations, two snapshots, two '
         "proofs or two matching queries give none. Later steps use only an 'available' tie.\n"
         '\n'
         "Four ties, in the two readers of a database search's inputs.\n"
         '\n'
         '(1) A query record to the subject it is said to be. Each record of the captured query file (each '
         'FASTA record, the master of each saved profile, and in the reader of every kind also the master of '
         'an alignment) becomes a query record: its text, molecule, length, sha256, the interval a '
         "'-query_loc' option selects (stored half open: a stated 1-based start and end become start minus "
         'one and end) and a binding status. Supplied full-sequence snapshots are checked first (ASCII, '
         'upper case, the stated length and sha256, inside the alphabet of the stated molecule) and one that '
         "fails is dropped with an issue. The record is 'available' only when exactly one supplied relation "
         'names it and exactly one snapshot of the subject that relation names has the same symbols, '
         "molecule, length and sha256 (for a master, the relation's own sha256 must equal it too). It still "
         'becomes an operand of the search when it is unbound, only with no subject. A record that cannot be '
         'used at all (a master that is not complete, a symbol outside the alphabet of its molecule, a '
         'selected interval ending past the full length; in the one-database reader also a profile master '
         'whose column map does not send each column to the position of the same number) makes no operand. A '
         'relation that names a record the query file does not have, or a relation of another input or '
         "another query kind, is reported ('query_record_address_unresolved').\n"
         '\n'
         '(2) A hit to a full reference sequence. A sequence-database payload may say: for this hit of this '
         'report, the whole sequence has this sha256, length and molecule and is at this pointer of this '
         'source; and beside it a proof that names the declared document holding the sequence. The binding '
         "is accepted only when exactly one proof names it, the proof's document is declared and is the "
         "binding's own source, proof and binding agree in digest, length and molecule, the symbols are read "
         "again (at a JSON pointer that is the binding's pointer or inside it, or from the numbered record "
         "of a FASTA file, where in the kinds that locate a record inside a file the binding's record "
         "locator must name that same record, qualified first against the file's records, and otherwise the "
         "binding pointer must be empty), they are in the alphabet of the molecule with the proof's length "
         'and sha256, and the hit exists once in the search with that length when the report states one. In '
         'the one-database reader, and in the located kinds of the other, the molecule must also be the '
         "reference unit of the program that was run and the sequence group must be 'sha256:' followed by "
         'the digest. The module states that proofs are full supplied sequences, not fragments of an '
         'alignment, and that lengths are in full original coordinates. A proof whose binding index names no '
         'binding is an issue of its own. The archive kind of the reader of every kind carries the same '
         'bindings and proofs, for nucleotide members only, and they are checked the same way.\n'
         '\n'
         '(3) A search to its database and stage. In the one-database reader code derives it from what was '
         'captured, and a supplied tie is accepted only as a confirmation. '
         'derive_standard_blast_database_search_binding returns {binding, status, origin, input_pointers, '
         "issues}. It binds only when the search's original report is the captured primary report with the "
         "digest it was read from, the same request, address and completion facts; the search's program "
         "context equals the context resolved again from the job's program and what the report states; the "
         "custody relation of the one database is 'available'; and the database the report names, when it "
         "names one, is the identity's value or the native paths joined by a space. A tabular report with no "
         "header still binds: the code's comment says it still has the explicitly selected invocation and "
         'capture. A supplied binding must be the only one for the search, carry a provenance and equal the '
         "derived one in every field but provenance; it is then used, with the supplier's provenance and the "
         "origin 'supplied'; otherwise the result is 'incompatible' "
         "('supplied_derived_search_binding_conflict'). When the report names the database by its path and "
         "not by the identity's value, the binding is made and an issue is kept saying that the path's "
         "meaning is not proven equal to the identity's population (the population module states that it "
         'keeps what a source asserts and derives no equality from a database path or name). When the query '
         "is one profile, the binding also carries that profile's key. Where the job fixes exactly one "
         "database and one stage, the answer to 'which database was this' is already in the job.\n"
         '\n'
         '(4) A report to the prepared query it was run on, and through it the organism of the query. A '
         'search proposes one of the prepared operands. _query_binding of the one-database reader gives the '
         'tie only when the original report is available, the proposed operand is a prepared one, and '
         "exactly one prepared operand matches what the report says of its query (the report's id or title "
         'is one of its names; titles equal when both give one; ids equal when both give one, except that an '
         "id of the form 'Query_' and a number, which the program generates beside the supplied title, is "
         'not held against a recorded id not of that form; a stated length equal to the full length or the '
         "selected interval's length) and it is the proposed one. The organism of the query (taxon, lineage, "
         'whether it is independent of the search, and its source) is attached to the search only when '
         'exactly one supplied target row names the search and the query tie exists; two rows are a conflict '
         "('target_query_relation_ambiguous') and a row with no query tie is unresolved "
         "('target_query_operand_unresolved'); the rest of the search's facts stand.\n"
         '\n'
         'The variation: what was adjusted in the reader of a search of one prepared database, and when a '
         'designer wants it.\n'
         "- When a proof is proven. The reader of every kind checks a hit's proof at the moment it populates "
         'the sheet and keeps only the accepted bindings, a failed one being an issue (a conflict when a '
         'proof was given, unresolved when none was). The one-database reader proves every binding once, at '
         "preparation, and writes a row for each, accepted or not: the payload, the search, the binding's "
         "original address, the proof chosen, the document, the symbols read, the status ('unavailable' with "
         "no proof or when a located record cannot be found, 'incompatible' when a proof fails, the bytes of "
         'its document not handed in included) and the issues. Its qualifying step reads no bytes: it keeps '
         "a binding only when exactly one row at the binding's original address is 'available' and holds "
         'that same binding, for this search, report and molecule. Choose rows where the proof must be '
         'checkable again later from the saved record (its validator checks each row against the binding, '
         'the proof and the symbols it holds) and the step that uses the tie should read nothing.\n'
         '- What a database tie needs. The reader of every kind derives the stage only for psiblast '
         "('sequence_database') and for rpsblast and rpstblastn ('domain_database'), with exactly one target "
         'database of the right kind, and only when the report itself states its program, its version and a '
         "database equal to the identity's value or the native paths, the custody relation is 'available' "
         "and the captured manifest equals the job's. Where no tie is derived (every other program, or a "
         'report that does not state those facts), a single supplied tie is used as given. Where a supplied '
         'tie and the derived one differ in stage or database, both are kept, an issue '
         "'supplied_derived_stage_conflict' is written, and with two ties left the search is treated as "
         'having none. The one-database reader derives the tie for every one of its programs, also from a '
         'report that states nothing of itself, because its job admits exactly one database and one stage. '
         'Choose derivation where the job fixes the tie; where several stages or databases are possible the '
         'tie must be supplied, and it is held against a derived tie wherever code can derive one.\n'
         '- How a report is tied to its query. The reader of every kind takes the operand the search '
         "proposes and finds its one query record, without matching the report's own names. The one-database "
         "reader also requires the report's id, title and length to single out that operand. Choose the "
         'match where one run may have several queries and the report names its query in its own way, so '
         'that a fact about a query reaches the search run on it and no other.\n'
         '- What is said of an unbound query. The one-database reader writes an issue for every query record '
         "that is not 'available' ('explicit_subject_identity_unavailable' or 'query_identity_conflict') and "
         'keeps every snapshot as a source relation with its status; the reader of every kind keeps the '
         'status on the record. With two target rows for a search the one-database reader writes '
         "'target_query_relation_ambiguous'; the reader of every kind leaves the target out with no issue of "
         'its own.\n'
         '- The reference unit. The one-database reader takes it from the program (amino acids for blastp '
         'and blastx, nucleotides for blastn, tblastn and tblastx). In the reader of every kind the located '
         'kinds of payload require amino acids, which is the unit of psiblast and deltablast, the only '
         'programs whose sheets take those kinds.\n'
         '\n'
         'The copies made for the three kinds of evidence are the same code in each module and differ only '
         'in import lines.\n'
         '\n'
         'Fixed values: the alphabets are the letter sets of protein, DNA and RNA; the half-open interval is '
         "the definition of a stated range; 'sequence_database' and 'domain_database' are the stages the "
         "programs have; the 'Query_<number>' form is the code's own pattern for an id that is not held "
         'against a different recorded one. No decision of an Episode turns on them.',
 'with': ('prepare_standard_blast_database_inputs', 'qualify_standard_blast_sequence_metadata'),
 'seen_in': (('readers/sequence_homology_evidence_native_blast_standard_database_metadata.py',
              'the plainest place: _prepare_queries ties each query record to its subject and writes its '
              'status; _prepare_proofs writes a row for every full-sequence binding; '
              'derive_standard_blast_database_search_binding derives the database tie and lets a supplier '
              'only confirm it; _query_binding ties a report to one prepared query by name and length; '
              'qualify_standard_blast_sequence_metadata uses only available rows and attaches the organism '
              'of the query'),
             ('readers/gene_context_evidence_native_blast_standard_database_metadata.py',
              'the same code; only the imports differ'),
             ('readers/evolutionary_history_evidence_native_blast_standard_database_metadata.py',
              'the same code; only the imports differ'),
             ('readers/sequence_homology_evidence_native_blast_database_metadata.py',
              'the reader of every kind: add_record inside prepare_native_blast_database_inputs ties a query '
              "record to its subject; _proof_bindings proves a hit's full sequence at population and keeps "
              'only the accepted ones; _derive_binding derives the stage for three programs from what the '
              "report states; _query_binding takes the proposed operand without matching the report's names; "
              'populate_native_blast_database_sheets keeps both ties when supplied and derived differ'),
             ('readers/gene_context_evidence_native_blast_database_metadata.py',
              'the same code as the reader of every kind; only the imports differ'),
             ('readers/evolutionary_history_evidence_native_blast_database_metadata.py',
              'the same code as the reader of every kind; only the imports differ'),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'the job form admits exactly one database, which makes the tie derivable; '
              "standard_blast_database_program_spec gives each program's reference unit"),
             ('forms/blast_program_context.py',
              "resolve_blast_program_context gives the context the search's own must equal"),
             ('readers/blast_pssm_master_inputs.py',
              'extract_blast_pssm_master_metadata gives the master sequence of a profile query and whether '
              'it is complete'),
             ('records/*_evidence_blast_fasta_record_identity.py',
              'blast_record_identity names a record of a file by source, pointer and locator; the record a '
              'proof reads')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'The whole path these ties are steps of in the reader of every kind: the table of kinds, the '
               'closed shape, lowering addresses to captured bytes, and the merge that drops both sides of a '
               'disagreement.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_binding_result/a_saved_result_that_may_say_unavailable_is_held_to_one_closed_shape_and_to_what_its_status_requires_and_refuses_with_one_named_error.py',
               'The check that a saved tie result holds a binding and an origin exactly when its status says '
               "'available', and refuses a malformed one with one named error."),
              ('readers/lessons/sequence_homology_evidence_native_blast_standard_database_metadata/validate_standard_blast_database_prepared_inputs/a_saved_record_is_accepted_only_when_every_row_in_it_is_shown_to_come_from_the_originals_it_also_holds_with_nothing_read_and_nothing_rebuilt.py',
               'How each query record and proof row written at preparation is checked again later from the '
               'originals the saved record holds, with nothing read and nothing rebuilt.'),
              ('forms/lessons/blast_program_context/resolve_blast_program_context/the_program_run_the_program_reported_and_the_geometry_come_from_one_closed_table_of_what_each_program_takes_and_reports_in.py',
               'The closed table of what each program takes and reports in, whose resolved context the '
               "search's own must equal before a database tie is made."))}
