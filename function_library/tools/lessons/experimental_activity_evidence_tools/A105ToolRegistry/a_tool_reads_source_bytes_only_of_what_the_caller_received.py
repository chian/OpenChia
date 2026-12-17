LESSON = {'topic': 'permitted_record_refs: a reader of source bytes may open only sources the caller names as received',
 'use_when': 'an Episode must be given a tool that reads or locates text in sources, but may read only the sources '
             'it was handed and not every source the run happens to hold',
 'files': ('task.py',),
 'says': 'execute_async takes permitted_record_refs, either None or an explicit list or tuple of non-empty record '
         'ids (anything else raises explicit_permitted_record_refs_required). For source.read, source.locate, '
         'source.sequence.references, source.archive.members and source.pdf.info, .text and .page, the named source '
         'must be a source record, its representation must exist (source.read asks for text, original, stdout or '
         "stderr and does not fall back from one to another), and when permitted_record_refs is given the source's "
         'id must be among them or the call is refused with source_bytes_not_received. None leaves it open. An '
         'Episode that is to read only what was handed to it passes the ids it holds (the experimental evidence '
         'Episode passes everything its own store holds when it runs source.locate and None for the other tools). '
         'source.locate takes arguments that must be plain JSON; a quote is located literally, each occurrence is '
         'separate, and no match means only that the quote is not in the bytes examined: nothing is normalized or '
         'interpreted and no evidence credit comes of it. state.query on a subject, feature, product or input record '
         'checks that it is within the assigned scope.'}
