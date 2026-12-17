LESSON = {'topic': 'Taking one sample link out of a dataset record by its position, as a sample claim',
 'use_when': "an Episode's request points at the n-th sample link of a dataset record in a retained "
             'document, and the claim to compare is that one link',
 'files': ('task.py',),
 'says': 'extract_vdb_dataset_sample_claim(record, sample_index=) returns extract_vdb_sample_claim of the '
         "dataset's key and its sample_links[sample_index]. The record must be an object with a dataset_key "
         'and a list sample_links, and the index an integer inside that list; otherwise it raises '
         "ContractError (native_blast_utility_supplied_binding_conflict). The request's 'dataset_sample' "
         'origin is resolved with it: its dataset pointer finds the record and its sample index picks the '
         'link.',
 'shows': 'from function_library.tools.native_blast_vdb_utility_context import '
          'extract_vdb_dataset_sample_claim\n'
          "record = {'dataset_key': 'd', 'sample_links': [{'sample_key': 's0', 'sample_identifier': 'x', "
          "'biosample_identifier': 'y'}, {'sample_key': 's1', 'sample_identifier': 'x1', "
          "'biosample_identifier': 'y1'}]}\n"
          'claim = extract_vdb_dataset_sample_claim(record, sample_index=1)\n'
          "assert claim == {'dataset_key': 'd', 'link': {'sample_key': 's1', 'sample_identifier': 'x1', "
          "'biosample_identifier': 'y1'}}",
 'runs': 'python'}
