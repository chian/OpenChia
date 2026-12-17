LESSON = {'topic': 'The Source of a kept run is named by the original attempt (its identity, its sealed record, the '
          'time it finished), lists every file kept from it, and is stored only after the record and every '
          'file it cites have been checked against the store',
 'use_when': 'a run made here (not fetched from an address) must be given a record that later grading and '
             'reporting cite as where a result came from, the same attempt may be captured, replayed or '
             'published more than once, and the record must be the same whichever time it is built and must '
             'never point at anything gone or changed',
 'files': ('task.py',),
 'says': "The point. original_source_payload(bundle=, capture=, prepared=) builds the Source's body and "
         "stores nothing; it refuses unless the capture's record was validated and the bundle is this "
         "program's record. Every field comes from the original attempt: provider "
         "'episode.execution_result'; accession a prefix plus the digest of the attempt's identity (run, "
         'Episode, resource, execution, attempt, operation key, request digest), so the same attempt always '
         "has the same name and another attempt another; artifact_ref the kept record; version the record's "
         'version; retrieved_at the time the run finished, which is when the result existed and not when it '
         'was captured; uri, text_ref and request_ref none, since there is no address to fetch from. '
         'auxiliary_artifact_refs are the references of every kept file, those that matched and those that '
         "did not, plus the grading artifact of 'prepared' when it names one, sorted and listed once. "
         'Building it again for the same attempt gives the same payload, and a result built from a replay '
         'cites the attempt, not the replay. Invalid files are cited beside valid ones: the Source says what '
         "is held, and whether each file matches stays in the capture's own lists.\n"
         'publish_original_source(store, bundle=, capture=, prepared=) builds that payload and then, before '
         'anything is put in the store, checks what it cites: the record kept in the store must have the '
         "same digest as the record the caller holds, the capture's rows are matched again against that "
         'record by the same row check a replay makes, and every auxiliary reference must still be held. '
         "Only then is the Source stored (kind 'source', origin 'tool') and its id returned; any "
         'disagreement raises and nothing is stored. The record that others cite is the last thing written, '
         'after everything it mentions was checked at that moment, so a Source that exists is one whose '
         'files were there and matched when it was made. The record itself is not validated against the plan '
         'again here; that was done when the capture was taken, and what the call proves is that the caller '
         'holds the kept record and not another.\n'
         'Because accession and time come from the record alone, a later step can compute them again and '
         'compare; for the paired-search Source, records/native_blast_result_publication.py '
         '_qualified_grading refuses a Source whose provider, origin, version, record reference, accession, '
         'retrieved_at or listed grading artifact differs from what it derives. The other kind of Source, '
         'for something fetched from a public service (acquisition/api_bvbrc.py), carries its address and a '
         'request reference instead of none.\n'
         "The variation. The paired-search copy takes 'prepared' as a required argument that may be none, "
         "loads the kept record's text and compares digests without measuring its bytes, and checks kept "
         "files by their stored length. The database-preparation copy takes 'prepared' as optional, requires "
         'it to be a dict when given and every cited reference to be non-empty text, measures the kept '
         "record's bytes again before reading it, refuses a record whose text repeats a key, and re-hashes "
         'every cited file as it checks it. Want the stricter one when the store may be damaged between '
         'capture and publication, since a cited file is then measured at the moment of citing.\n'
         'Fixed numbers: the provider and version strings and the accession prefix are the names records of '
         'this kind carry; no decision of an Episode turns on them.',
 'with': ['publish_original_source'],
 'seen_in': (('acquisition/native_blast_acquisition.py',
              'original_source_payload and publish_original_source: the plain variant; the kept record '
              'compared by digest of its parsed text, files measured by length'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              "original_source_payload and publish_original_source: the same fields, with 'prepared' "
              'optional and checked, and every cited object measured again by its bytes'),
             ('records/native_record_identity.py',
              'native_record_digest: the digest the accession is made from'),
             ('records/native_blast_result_publication.py',
              '_qualified_grading: reads the Source back and computes its accession and time again to '
              'compare'),
             ('acquisition/api_bvbrc.py',
              'a Source for fetched data, which carries its address and request reference')),
 'leads_to': [('acquisition/lessons/native_blast_acquisition/capture_local_bundle/custody_of_a_finished_run_is_taken_once_into_the_store_and_every_later_reading_is_a_check_of_what_was_kept.py',
               'the capture this Source is made from, with its lists of matching and invalid files'),
              ('records/lessons/native_record_identity/native_record_digest/a_record_is_named_by_the_digest_of_one_fixed_json_text_so_the_same_content_is_the_same_name_and_keeping_it_again_changes_nothing.py',
               'why an attempt is named by the digest of one fixed text of what it is, so the same attempt '
               'always has the same name'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'the later step that reads this Source back and makes it again from what is kept before it '
               'trusts it'),
              ('jobs/lessons/native_blast_local/prepare_local_blast/pathway_one_attempt_from_its_reservation_to_graded_facts.py',
               'the whole path of one attempt this Source is made in, from its reservation through the '
               'sealed record and its custody to the graded facts')]}
