LESSON = {'topic': 'Checking a profile scan request against what the Episode holds before anything runs',
 'use_when': "an Episode's model fills in a request for a protein-family (profile) scan of one of its sequences and "
             'the request is to be refused with the fields to fix, instead of failing after a job was started',
 'says': 'check_profile_scan_request(request, *, sequences, scope_subjects, resources) returns a list of problems, '
         'one for each field at fault, each with the field, a code and the values to choose from; an empty list '
         "means the request can run, and the Episode's action rejects a request with problems so that no unit is "
         "made. It tests three things: the query is a subject of the Episode's scope "
         "('query_is_not_a_sequence_of_the_scope'), the query is a protein ('profile_scan_takes_a_protein_query', "
         "because the profiles are protein families), and the resource is a local one ('resource_is_not_local'). It "
         "takes the request's three fields (query_ref, database, resource_id) as already bound by the caller's "
         'schema to the sets that exist, so it does not check that they exist. Use it in front of '
         'hmmer_profile_scan, so the model gets back what to choose instead of a failed job; it chooses nothing for '
         'the model.',
 'files': ('task.py',)}
