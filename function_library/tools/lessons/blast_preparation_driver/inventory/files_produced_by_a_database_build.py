LESSON = {'topic': 'Listing every regular file under a folder with its size and digest',
 'use_when': 'a database build wrote many files and the record of the build must name each one with its size '
             'and sha256',
 'files': ('task.py',),
 'says': "inventory(root) walks root and returns, sorted by name, one entry {'name', 'bytes', 'sha256'} for "
         'each regular file; symbolic links are left out, and names are written relative to the current '
         "folder with forward slashes. The driver uses it on the folder holding the database's output "
         'prefix.'}
