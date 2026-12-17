LESSON = {'topic': 'Comparing, fingerprinting and de-duplicating control records by one fixed byte form, and naming a '
          'file by the hash of its bytes',
 'use_when': 'contracts between steps of a job (a plan, a capture, a result, a list of failures or inputs) '
             'must be compared for equality, hashed into an identity, or stripped of repeats, and the answer '
             'must not depend on the order keys were built in or on how the values were typed',
 'files': ('task.py',),
 'says': 'canonical(value) is the JSON text of a record as UTF-8 bytes with keys sorted, no spaces, '
         'non-ASCII letters written as themselves and NaN and infinity refused (a ValueError). digest, same '
         "and unique are built on that one form. digest(value) is the SHA-256 of it, so a record's identity "
         'is its content and a recorded digest can later be recomputed and compared. same(left, right) is '
         'equality of the two byte forms, so key order never matters, while a value of another type does: 1 '
         'and 1.0 are not the same and neither are True and 1, which keeps a contract from accepting a '
         'number typed differently from the one it recorded. unique(rows) returns a copy of a list without '
         'its repeats, keeping the first of each by the same comparison and the original order; a value that '
         'is not a list is refused. identity(raw, format=) names a file by its bytes: artifact_<sha256>, the '
         'sha256, the size and the format, which must be a non-empty text with no control character; the '
         'same bytes are always the same artifact whatever they are called (no other file of the library '
         'calls it yet). Use these wherever two steps hand each other records they must be able to check: '
         'the digest of a plan stored in a capture is recomputed from the plan the Episode selected (a '
         'changed plan is seen to be changed), a list of failures or of issues is required equal to its own '
         'unique(), and a file is known by its content. The module keeps this form on purpose apart from the '
         'one used for the numerical artifacts of the same job, which writes non-ASCII letters escaped: the '
         'digest of a control record and the digest of a numerical artifact are both stable and are not '
         'interchangeable, so a digest is compared only with one made by the same form. A record that holds '
         'a value JSON cannot hold (a set, a tuple as a key) raises: make it into lists and text first. No '
         'number is involved.',
 'seen_in': (('forms/native_fluorescence_contracts.py',
              'digest of the original plan stored in a capture and checked again; same and unique on the '
              'rows of a capture'),
             ('forms/fluorescence_result_contracts.py',
              'same and unique on the failures and issues of a result'),
             ('forms/native_fluorescence_prepared_contracts.py',
              'same on the channels, labels and units that must be kept from the original to the prepared '
              'data'),
             ('jobs/hpc_queue.py',
              "canonical and digest for plans and forecasts: the same idea, with the JSON module's own "
              'escaping of non-ASCII letters')),
 'shows': 'import hashlib\n'
          'from function_library.jobs.fluorescence_execution_common import canonical, digest, same, unique, '
          'identity\n'
          "a = {'file': 'events.csv', 'rows': [1, 2]}\n"
          "b = {'rows': [1, 2], 'file': 'events.csv'}\n"
          'assert digest(a) == digest(b) and same(a, b)\n'
          'assert not same(1, 1.0) and not same(True, 1)\n'
          "assert b'\\\\u' not in canonical({'name': 'caf\\u00e9'})\n"
          "assert unique([a, b, {'x': 1}]) == [a, {'x': 1}]\n"
          "assert identity(b'abc', format='csv')['artifact_ref'] == 'artifact_' + "
          "hashlib.sha256(b'abc').hexdigest()",
 'runs': 'python',
 'leads_to': (('forms/lessons/native_fluorescence_contracts/validate_fluorescence_native_capture/the_record_of_files_kept_from_a_run_answers_file_by_file_to_what_the_plan_says_the_run_should_leave.py',
               'where the digest of a plan kept in the record of a run is computed again and compared, and '
               'kept files are named by their digest'),
              ('jobs/lessons/sequence_homology_evidence_homology_jobs/ref/a_thing_is_named_by_the_hash_of_a_fixed_form_of_what_identifies_it.py',
               'what goes into an identity and what is left out, a short name with the kind in front, and '
               'files pinned by a digest checked again before each use'),
              ('jobs/lessons/native_blast_utility_worker_context/failure/how_a_job_ended_and_what_went_wrong_cross_as_closed_values_and_free_text_stays_beside_them.py',
               'the closed failure rows these functions compare and strip of repeats, and why no free text '
               'sits in a row to make two equal failures differ'))}
