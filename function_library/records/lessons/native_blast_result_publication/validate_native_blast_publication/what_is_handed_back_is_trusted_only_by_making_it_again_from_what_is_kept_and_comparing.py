LESSON = {'topic': 'What is handed back is trusted only by making it again from what is kept and comparing: a '
          'returned publication rebuilt by the same code in a mode that writes nothing, and the same stance '
          'at every joint of keeping a result',
 'use_when': 'one step wrote records and handed back a description of them, or a saved selection, a retained '
             'grading, a claimed sequence or a stored record, and the step that receives it must know it is '
             'exactly what the kept, frozen facts give, without grading again, parsing the original files or '
             'believing a value because it was valid once',
 'files': ('task.py', 'messages/read_from_child.py'),
 'says': 'No step of keeping a result trusts a value because it was handed in or because it was valid when '
         'it was made: it makes again, from what the store keeps, what the value should be, and refuses '
         'unless the two are equal. The plainest and strongest form is validate_native_blast_publication: '
         'one builder serves both to publish and to check, and a returned publication is authenticated by '
         'building it again in a mode that writes nothing and comparing the two whole.\n'
         '\n'
         'How it works there. _publication(..., publish) does the custody checks, the choice of rows and the '
         'binding for both modes, and the modes differ in one place, _record: publishing puts the record and '
         "takes its id; checking computes the id the record would have from its kind, origin 'tool' and "
         'payload (identity) and requires the store to hold exactly that record '
         '(native_blast_frozen_record_mismatch), so a record the return names that is absent or differs is '
         'refused. The handed publication, copied through finite_json_copy, must then equal the built one '
         'exactly (native_blast_frozen_publication_mismatch): every value of every row, every failure, the '
         "order of the records. Its docstring: 'authenticate a frozen return without writes, parsing or "
         "recalculation'. It needs no recalculation because the build only copies from frozen rows "
         '(projected_measurements). The price, at every check, is a read of every complete row, of the kept '
         'sheet and scores, and of each held sequence.\n'
         '\n'
         'The same stance at each joint of the path.\n'
         '- The saved selection is chosen again (BLAST, _frozen_rows). Every complete row of the requested '
         'family is read in order; a name seen twice, or a name other than the one record_key makes from the '
         "bundle and the row's own search, family and ordinals, raises. Rows are chosen again by the "
         "selector's names or by its offset and limit over every row of the family, the selected form is "
         'made again (position, requested measures copied, a reason for each the row cannot give), and the '
         'saved selected rows must equal that list in order. The saved selection is compared, never used as '
         'the source of what is published. HMMER reads its saved selected rows directly and checks only that '
         'no record key comes twice, that each is of the version and family asked and that its measured and '
         'unavailable names together are exactly the measures asked.\n'
         '- The retained grading is checked against this request (both). Before any row, the source must be '
         'of provider episode.execution_result and origin tool, point at the bundle artifact the preparation '
         'was made for, and list the request-independent grading among its auxiliary artifacts; the '
         'request-dependent grading must be an envelope about the same provider and native artifact, record '
         "this bundle's digest and this selector, and name the same sheet, scores, selected rows and first "
         'grading as the prepared record. So rows cannot be published under a source that did not hold this '
         'grading, from another bundle, or for another selection. BLAST also requires the prepared record to '
         'have exactly the expected fields; the source to be of version native_blast_bundle, with the '
         "accession made from the digest of the bundle's identity and the bundle's finish time as its time "
         'of retrieval; the stored bundle to equal the one handed in; the request-dependent grading to carry '
         "the prepared record's failures and completeness and every field of the request-independent one "
         'unchanged; the kept sheet and scores still to agree '
         '(validate_native_blast_correspondence_collections); the captured files to pass custody again with '
         "no new failure; and each of them to be among the source's auxiliary artifacts.\n"
         '- A claimed sequence is hashed again (both). A row stands on a held subject only after the sha256 '
         'of the stored sequence, read now from the store, equals the digest of the sequence the program was '
         'given, and the length and the molecule or unit agree; within a scope, the subject must lie in it, '
         'each cited interval must be two whole numbers with 0 <= start < end <= length, and, when the '
         "subject has roots, the interval's footprint must be covered by the scope. The store is read in "
         "windows of 65536 symbols ('a window read never asks the store to hydrate a whole chromosome'); a "
         'feature is read segment by segment in its declared order and only then is its strand applied, so a '
         'minus-strand feature is read as the reverse complement (IUPAC table, T made U for RNA). BLAST '
         'takes the same reader (_subject_chunks) and checks twice: snapshots of the bound records taken at '
         'preparation are compared by the grading process with the captured inputs, and the stored subject '
         'is hashed again at publication. A supplied binding to a reference is checked, not believed: its '
         "accession must be the operand's, a profile must be bound to a family reference, a sequence passes "
         'the same hash test. A new BLAST reference is made only from the retained sequence text whose size '
         "and sha256 equal the operand's.\n"
         '- A stored record is tied to the row it came from (UniProt, bind_uniprot_publication). The parsed '
         'page is validated again at entry, so a page changed since it was read is refused; the artifact '
         "reference must be the page's own sha256, and the page must carry an effective request that its "
         "caller supplied; the stored reference's id, made again from its content, must equal the id it "
         'carries, so a record altered after it was named is refused; its sequence reference is made again '
         "from the row's own sequence text and its length compared with the length seen there. Each refusal "
         'is a ValueError that names the conflict, and the publication is deep-copied and checked against '
         'its closed form before it is returned.\n'
         '- A kept grading is qualified again (BV-BRC, requested_projection_failures). It reads the saved '
         'grading through the PublishedGrading form and runs the same check of the supplied inputs again '
         'from the saved grading, requiring the saved input bindings to equal the supplied ones, so a kept '
         'result is qualified against the inputs kept with it and not by a status saved beside it.\n'
         '\n'
         'When to build the full rebuild. Where a step hands back a description of records as plain data and '
         'the receiver must be sure it is exactly what the frozen facts give, write one builder with a flag '
         'that changes only how a record is made (put, or computed and required to be there), and check by '
         'building again and comparing whole. It holds only where the build copies from frozen data and '
         'recalculates nothing. The HMMER publication has no such counterpart in this library: its return is '
         'not rebuilt anywhere, so a designer who needs a returned HMMER publication authenticated builds '
         'this form for it and pays the same full read.\n'
         '\n'
         'Fixed numbers. The window of 65536 symbols is how much is read at a time and takes no decision '
         'from an Episode; there is no other.',
 'shows': 'import json, hashlib\n'
          'from function_library.tools.sequence_homology_evidence_uniprot_native import '
          'parse_uniprot_native\n'
          'from function_library.records.sequence_homology_evidence_domain import identity\n'
          'from function_library.records.uniprot_publication import bind_uniprot_publication\n'
          "body = json.dumps({'primaryAccession': 'P12345', 'sequence': {'value': 'MKV', 'length': "
          '3}}).encode()\n'
          "parsed = parse_uniprot_native(body, request={'operation': 'record', 'accession': 'P12345'}, "
          'response_headers={})\n'
          "source_ref = 'source_' + 'a' * 24\n"
          "record = {'reference_type': 'protein', 'source_ref': source_ref, 'accession': 'P12345', 'label': "
          "'P12345', 'sequence_ref': 'artifact_' + hashlib.sha256(b'MKV').hexdigest(), 'molecule': "
          "'protein', 'length': 3, 'term_refs': [], 'context_refs': []}\n"
          "stored = {'id': identity('reference', {'origin': 'external', 'record': record}), 'record_type': "
          "'reference', 'origin': 'external', **record}\n"
          "artifact = 'artifact_' + parsed['content_sha256']\n"
          'def attempt(**changes):\n'
          '    try:\n'
          '        bind_uniprot_publication(parsed, source_ref=source_ref, native_artifact_ref=artifact, '
          'references_by_ordinal={0: {**stored, **changes}})\n'
          '    except ValueError as error:\n'
          '        return str(error)\n'
          'assert attempt() is None\n'
          "assert attempt(accession='Q99999') == 'uniprot_publication_reference_binding_conflict'\n"
          "assert attempt(length=4) == 'uniprot_publication_reference_identity_conflict'",
 'runs': 'python',
 'seen_in': (('records/native_blast_result_publication.py',
              '_publication and _record: one builder with a publish flag that changes only how a record is '
              'made; validate_native_blast_publication compares the whole; _qualified_grading and '
              '_frozen_rows: the grading and the selection checked and chosen again; _validate_sequence and '
              '_reference: the stored subject hashed again and a new reference made only from a matching '
              'retained sequence'),
             ('records/native_hmmer_result_publication.py',
              'publish_selected_native_hmmer_rows: the pair of source and retained grading checked against '
              'this request, the saved rows checked against the measures asked; _subject_chunks and '
              '_validate_sequence_binding: the windowed hash of a stored sequence; _reference: a supplied '
              'binding checked, not believed; no rebuild of the return'),
             ('records/uniprot_publication.py',
              "bind_uniprot_publication: the page validated again, the reference's id and sequence reference "
              'made again from content and compared'),
             ('records/bvbrc_data_publication.py',
              'requested_projection_failures: the saved grading read through its form and the supplied '
              'inputs checked again against it'),
             ('jobs/native_blast_result_*.py',
              '_input_records: where the snapshots of bound records are compared with the captured inputs '
              'and a binding error is recorded for the operand'),
             ('readers/native_blast_hsp_views.py',
              'native_blast_pairwise_hsp: the reader that later rebuilds a published comparison from its '
              'marker and the frozen row'),
             ('records/sequence_homology_evidence_domain.py',
              'identity: the name made from content that both rebuilds compute'),
             ('forms/native_blast_contracts.py',
              'finite_json_copy: what the handed publication is copied through before it is compared')),
 'leads_to': (('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'the whole path whose joints these checks guard, and the four forms it is built in'),
              ('records/lessons/native_hmmer_result_publication/publish_selected_native_hmmer_rows/a_fault_of_the_request_raises_and_a_fault_found_in_the_material_stays_with_the_part_that_depends_on_it.py',
               'which of these refusals stop the whole publication and which faults stay with one row or one '
               'selected field'),
              ('readers/lessons/native_blast_hsp_views/native_blast_pairwise_hsp/a_stored_hit_is_shown_only_after_each_of_its_claims_is_derived_again_from_what_was_kept_when_it_was_made.py',
               'the same rebuild made later by the reader that shows one published hit, following the chain '
               'back to the frozen run'),
              ('records/lessons/sequence_homology_evidence_domain/identity/a_reference_is_made_from_the_content_so_the_same_content_is_the_same_reference_and_keeping_it_again_changes_nothing.py',
               "how a record's id is made from its content, which is why an id made again can be compared "
               'with the one a record carries'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the six steps of one local attempt, from its reservation to the graded facts, that these '
               'checks look back along: the publishing step reads only the kept rows and checks them against '
               'the kept source'))}
