LESSON = {'topic': 'The result of a document operation: metadata plus the bytes it made',
 'use_when': 'a tool reads an archive or a PDF and must give back both what it did and what it produced, without '
             'touching the record store',
 'files': ('task.py',),
 'says': 'DocumentOutput is a frozen record of metadata (a dict saying the operation, the version of the adapter, '
         'the software, the selection made and the transformation), content (bytes or None), media_type, stdout and '
         'stderr. The functions of the module return it and never touch a store and never infer anything from the '
         'document; the caller keeps the content and the metadata as it sees fit.'}
