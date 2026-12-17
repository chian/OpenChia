LESSON = {'topic': 'Listing the members of a zip or tar file a page at a time',
 'use_when': 'an Episode must see what an archive holds before choosing a member to read, and the archive may be '
             'large',
 'files': ('task.py',),
 'says': 'archive_inventory(path, offset=0, limit=50) lists members offset to offset+limit of a zip or tar file, '
         'each with its ordinal, name, size, compressed size and CRC (zip), header offset and entry type (file, '
         'directory, symlink, hardlink or other), and gives the total and next_offset (None at the end) in the '
         'metadata. Other files raise ContractError ("supported_zip_or_tar_source_required"). The default of 50 is a '
         'page size: it takes no decision from an Episode, which pages on with next_offset. The member a caller then '
         'passes to archive_extract must also say the archive_format ("zip" or "tar"), which the inventory gives '
         'once in its metadata and not in each member.',
 'shows': 'import tempfile, zipfile, pathlib\n'
          'from function_library.tools.evolutionary_history_evidence_document_tools import archive_inventory, '
          'archive_extract\n'
          '\n'
          "path = pathlib.Path(tempfile.mkdtemp()) / 'a.zip'\n"
          "with zipfile.ZipFile(path, 'w') as archive:\n"
          "    archive.writestr('x.txt', 'hello')\n"
          'listed = archive_inventory(path)\n'
          "assert listed.metadata['total'] == 1 and listed.metadata['next_offset'] is None\n"
          "member = {**listed.metadata['members'][0], 'archive_format': listed.metadata['archive_format']}\n"
          "assert archive_extract(path, member).content == b'hello'",
 'runs': 'python'}
