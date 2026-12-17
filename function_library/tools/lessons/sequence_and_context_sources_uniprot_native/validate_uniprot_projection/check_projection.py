LESSON = {'topic': 'Checking that a parsed protein-database page agrees with itself, before anything is built on it',
 'use_when': 'accepting a projection of a protein-database answer that some other part produced or stored, and '
             'refusing it when its fields, pointers, counts, intervals or issues do not fit one another',
 'files': ('task.py',),
 'says': "validate_uniprot_projection(parsed) returns None, or raises ValueError('uniprot_projection_<reason>'). It "
         'first checks the closed shape against the contract schema, then every relation the reader itself '
         "guarantees: a field's state matches whether it has a value; pointers are those of the native layout and "
         'ordinals are increasing; the counts, extent, request verification, projection state, whole_query_complete '
         "and next-page fields are what the page's own contents give; each feature's sequence binding and its "
         'interval are what its positions and the sequence length give; sequence length relation, evidence owners, '
         'cross-reference properties and source_fields pointers fit; issues are filed on the page or on the record '
         'they belong to. parse_uniprot_native runs it on its own result and uniprot_source_records runs it again on '
         'what it is given. It cannot prove the values against the bytes, which it is not given: that is done by the '
         'digest check of uniprot_source_records. Use it on a stored projection before trusting it; it is a '
         'consistency check and does not rank or interpret anything.'}
