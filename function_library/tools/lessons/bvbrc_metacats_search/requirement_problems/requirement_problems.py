LESSON = {'topic': "The problem a commission's alignment has as a data product",
 'use_when': 'refusing a commission, with a repairable reason, when the alignment it names is not held or is a '
             'product of another kind',
 'files': ('task.py',),
 'says': "requirement_problems(reader, commission) asks the data products whether commission['alignment_ref'] is "
         'held and of kind multiple_sequence_alignment, and returns a list of one choice-to-fix on the field '
         "alignment_ref carrying the product's problem code (data_product_not_held or data_product_kind_mismatch) "
         'and the kind needed, or an empty list. It returns the problem and does not raise, so the Episode that '
         'asked is told what to change.'}
