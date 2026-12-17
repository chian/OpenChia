LESSON = {'topic': 'Reading the bytes of one archive member, only if it is the member that was listed',
 'use_when': 'reading a member an Episode chose from an inventory, where the archive must not be unpacked onto the '
             'host and the member read must be the one listed',
 'files': ('task.py',),
 'says': 'archive_extract(path, member) reads the bytes of one regular-file member as a stream: it never follows '
         'paths or symlinks and never writes a member-supplied name into the filesystem. member is the listing entry '
         "plus archive_format. The member's name, size, CRC and header offset (tar: name, size, offset) are checked "
         'against the archive at its ordinal, so an archive that changed since it was listed raises ContractError '
         '("archive_member_identity_mismatch"); a member that is not a regular file raises '
         '"archive_member_not_regular_file". Zip CRC is validated on read. The metadata gives the sha256 of the '
         'bytes and the transformation "selected_uncompressed_member_bytes"; the media type is '
         'application/octet-stream, as the bytes are not interpreted.'}
