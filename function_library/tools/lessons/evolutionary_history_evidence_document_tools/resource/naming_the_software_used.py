LESSON = {'topic': 'Naming an executable and fingerprinting it',
 'use_when': 'recording exactly which program a document operation ran, so that the result can be told from one made '
             'by another build',
 'files': ('task.py',),
 'says': 'resource(path) gives {"executable": absolute path, "executable_sha256": hash of the file} and, for None or '
         'for a path that is not a file, None for the missing part (the path is still given resolved when a path was '
         'given).',
 'shows': 'from function_library.tools.evolutionary_history_evidence_document_tools import resource\n'
          '\n'
          "assert resource(None) == {'executable': None, 'executable_sha256': None}\n"
          "assert resource('/bin/sh')['executable_sha256'] is not None",
 'runs': 'python'}
