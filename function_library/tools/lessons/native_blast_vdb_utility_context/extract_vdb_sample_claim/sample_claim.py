LESSON = {'topic': 'Reducing a record to the claim that a dataset is linked to a sample',
 'use_when': 'an Episode compares what a request states about the link between a dataset and a sample or '
             'biosample with what a retained document holds',
 'files': ('task.py',),
 'says': "extract_vdb_sample_claim(record) returns {'dataset_key', 'link'} where the link holds only "
         'sample_key, sample_identifier and biosample_identifier, copied. It raises ContractError '
         '(native_blast_utility_supplied_binding_conflict) when the record or its link is not an object or '
         'lacks one of those fields. Use it for both sides of a sample comparison; '
         'extract_vdb_dataset_sample_claim is the form that first picks one link out of a dataset record.'}
