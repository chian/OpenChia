LESSON = {'topic': 'The one check of an all_vs_all_blast call',
 'use_when': "validating a model's request to run a search against a database that an earlier tool must have kept, "
             'naming exactly what is missing',
 'files': ('task.py',),
 'says': 'check_blast(call, *, reader, resources, blast_directory, python) returns the problems of the call, an '
         'empty list when it can run: the resource is not bound or not local; database_ref is not a held product '
         '(data_product_not_held) or is a held product of another kind (data_product_kind_mismatch), reported on the '
         'field database_ref; blastp is not executable in the BLAST directory; the interpreter is missing. So a '
         'search cannot pass the check before a database is held: the database must be named as a held product of '
         'its kind. Use the same form for any tool that requires the product of an earlier tool.'}
