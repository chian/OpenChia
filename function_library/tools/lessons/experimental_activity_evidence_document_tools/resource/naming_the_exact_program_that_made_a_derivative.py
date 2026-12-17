LESSON = {'topic': 'resource(path) gives the full path of a program and the SHA-256 of its bytes, to be recorded with what it '
          'produced',
 'use_when': 'a derivative (text from a PDF, an image of a page) must be traceable to the exact executable that made '
             'it',
 'files': ('task.py',),
 'says': "resource(path) resolves the path (home and relative parts expanded) and gives back {'executable': the "
         "resolved path, 'executable_sha256': the hash of the file's bytes}. A path of None gives both as None, and "
         'a path that is not a file gives the hash as None, so it never raises for a program that is not there; '
         'pdf_native then refuses it with a named error.'}
