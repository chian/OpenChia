LESSON = {'topic': 'Writing a record as one fixed text so that equal records are equal bytes',
 'use_when': 'keeping or hashing a record (a plan, a manifest, a forecast, a source reading) so that the '
             'same content always gives the same text and the same hash, and so that a number that is not a '
             'number never gets into a kept record',
 'files': ('task.py',),
 'says': 'canonical(value) is the JSON text of a record with its keys sorted, no spaces, and non-finite '
         'numbers refused (allow_nan=False raises). Two records with the same content give the same text '
         'whatever order they were built in, which is what makes a hash of the text (see digest) an '
         'identity: the same job asked for twice is recognised as the same job, and a changed record is '
         'recognised as changed. Refusing NaN and infinity at the moment of writing means a record that was '
         'kept can always be read back and compared; a value that cannot be written is a fault found where '
         'it is made, not later where it is read.\n'
         '\n'
         'Use it wherever a record is to be identified, compared or checked for change: here it is behind '
         'the plan identity and manifest hash of build_plan, behind the hashes of the sources a queue '
         'snapshot was read from, and behind the model hash of a forecast. The allocation runner that '
         "carries out the plan holds its own copy of the same two functions and recomputes the manifest's "
         'hash before it starts. A record that holds a value JSON cannot hold (a set, a tuple used as a key) '
         'raises; make it into lists and strings first.',
 'seen_in': (('jobs/hpc_campaign.py', 'build_plan hashes the manifest and the plan identity through it'),
             ('jobs/hpc/hpc_allocation.py',
              'the runner holds the same two functions and checks the manifest hash before it starts')),
 'leads_to': (('jobs/lessons/hpc_queue/digest/a_record_is_known_by_the_hash_of_its_text.py',
               'what the text is hashed for: a plan, a queue reading and a forecast model known by their '
               'content, so a repeat finds the original'),
              ('jobs/lessons/fluorescence_execution_common/same/records_are_compared_and_fingerprinted_by_one_byte_form.py',
               'the variation: a byte form that writes non-ASCII letters as themselves, with same and unique '
               'built on it to compare records and strip repeats, and why a digest is compared only with one '
               'made by the same form'))}
