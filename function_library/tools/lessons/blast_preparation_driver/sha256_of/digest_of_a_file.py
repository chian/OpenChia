LESSON = {'topic': 'The sha256 digest of a file, read in blocks',
 'use_when': "a file's identity must be recorded or checked on the resource where the file is, without "
             'loading it whole',
 'files': ('task.py',),
 'says': 'sha256_of(path) returns the hex sha256 of the file at path, read in blocks of one megabyte so a '
         'large file never has to fit in memory; the block size is only a reading unit and does not change '
         'the digest.'}
