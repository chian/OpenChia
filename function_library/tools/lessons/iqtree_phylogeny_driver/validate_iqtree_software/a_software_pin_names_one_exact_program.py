LESSON = {'topic': 'The software pin: an absolute path, the sha256 and the size of the exact IQ-TREE program',
 'use_when': 'a request must say which exact program ran, so that a result can be tied to the bytes of the software '
             'and a later change of the program is seen',
 'files': ('task.py',),
 'says': 'validate_iqtree_software(value) checks the shape of a pin alone: exactly path, sha256 and size_bytes, the '
         'path absolute with no ".." part, no backslash, no line break or null and not "/" or starting "//", sha256 '
         '64 lowercase hex characters, size a non-negative integer. It opens nothing and runs nothing, so a pin that '
         'passes may still name a program that is not there; run_iqtree_native compares the pin with the file on '
         'disk before and after the run. Gives back a copy. Use it to refuse a request that names software loosely '
         '(a bare name found on a search path, a relative path) before any run is begun.',
 'shows': 'from function_library.tools.iqtree_phylogeny_driver import validate_iqtree_software\n'
          'pin = {"path": "/opt/iqtree/bin/iqtree", "sha256": "a" * 64, "size_bytes": 10}\n'
          'assert validate_iqtree_software(pin) == pin\n'
          'try:\n'
          '    validate_iqtree_software({**pin, "path": "iqtree"})\n'
          'except ValueError as error:\n'
          '    assert str(error) == "iqtree_phylogeny_path_invalid"\n'
          'else:\n'
          '    raise AssertionError',
 'runs': 'python'}
