LESSON = {'topic': 'DocumentOutput is the one result form of the archive and PDF tools: metadata, content bytes, media type, '
          'stdout and stderr',
 'use_when': 'a tool that transforms a source file (lists an archive, extracts a member, turns a PDF page into text '
             'or an image) has to hand back both the bytes it made and a full account of how it made them',
 'files': ('task.py',),
 'says': 'DocumentOutput is a frozen record of metadata (a dict), content (bytes or None), media_type, stdout and '
         'stderr (bytes, empty by default). The tools of this file all return one, with the operation, the adapter '
         "version, and a 'transformation' that says what the content is (selected uncompressed member bytes, a text "
         'derivative of the PDF, a rasterized page) so that what comes back is never taken for the source itself. '
         'Because it is frozen, a caller adds to the record by dataclasses.replace(output, '
         'metadata={**output.metadata, ...}) and does not edit it in place. Native programs that fail do not raise '
         'here: the failing return code is in metadata and the stdout and stderr are kept, so the caller decides '
         'what a failure means.'}
