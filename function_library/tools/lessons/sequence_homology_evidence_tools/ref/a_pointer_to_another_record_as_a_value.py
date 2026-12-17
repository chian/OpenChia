LESSON = {'topic': 'ref: a pointer to another record held as a measurement value',
 'use_when': 'an observation a tool publishes must say which reference sequence, profile or other record the numbers '
             'are about, so the comparison can be followed back to that record',
 'files': ('task.py',),
 'says': "ref(value) gives {'type': 'reference', 'ref': value}, where value is the id of a record the store holds. The "
         'tools that publish a comparison put it first, as measurements(reference_ref=ref(reference_id), ...), so '
         'every score in the observation is tied to the record it was measured against. Whether the id names a '
         'record that exists is checked by the store when the observation is saved, not by ref.'}
