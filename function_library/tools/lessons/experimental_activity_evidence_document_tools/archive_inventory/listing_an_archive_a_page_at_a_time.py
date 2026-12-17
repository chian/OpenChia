LESSON = {'topic': 'archive_inventory lists the members of a zip or tar file, a page at a time, without reading their '
          'contents',
 'use_when': 'a source arrives as an archive and the Episode must see what is in it, and pick a member, before '
             'anything is extracted',
 'files': ('task.py',),
 'says': 'archive_inventory(path, offset=0, limit=50) detects zip or tar (compressed tar included) and gives back a '
         'DocumentOutput whose metadata has the archive_format, the total number of members, the page of members '
         'from offset (each with ordinal, name, size, compressed_size, crc32, header_offset and entry_type: file, '
         'directory, symlink, and for tar also hardlink or other), and next_offset, which is None on the last page. '
         "A file that is neither raises ContractError('supported_zip_or_tar_source_required'). Nothing is extracted "
         'and no name from the archive is used as a path. The page size of 50 is only the default of a paging tool: '
         'the caller passes the page it wants, and an Episode that wants every member loops on next_offset. The '
         'archive_format is reported once for the archive, so a caller that keeps a member for archive_extract adds '
         "it to the member's record, as the tools that call this do."}
