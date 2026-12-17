LESSON = {'topic': 'archive_extract reads one regular file out of an archive, and only if it is still exactly the member the '
          'inventory listed',
 'use_when': 'one member chosen from an inventory has to be turned into bytes of its own, safely, as a new source',
 'files': ('task.py',),
 'says': 'archive_extract(path, member) takes a member as archive_inventory listed it, with its archive_format '
         "added, and gives back a DocumentOutput whose content is that member's bytes, media type "
         'application/octet-stream, with the member and the SHA-256 of the output in the metadata. It raises '
         "ContractError when the entry is not a regular file ('archive_member_not_regular_file'), or when the "
         'ordinal is past the archive or the member at that ordinal no longer has the same name, size, header offset '
         "(and for zip the crc32) ('archive_member_identity_mismatch'), so a member picked from one archive can "
         'never be read out of a different one. The member is read as a stream into memory: nothing is written to '
         "the host's disk under a name the archive supplied, and links are not followed. A zip member's CRC is "
         'checked by the read itself.'}
