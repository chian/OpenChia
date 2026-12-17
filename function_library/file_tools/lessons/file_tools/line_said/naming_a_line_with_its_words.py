LESSON = {'topic': 'Saying a line of a file with its words when a message names the line',
 'use_when': 'a message, report or check names a line of a file (task.py line 160) and the reader has no '
             'line numbers to find it by',
 'files': ('messages/final_to_parent.py', 'messages/internal_summary.py'),
 'says': 'line_said(path, number) answers a string, not a dict: " (that line reads: <the line>)" with the '
         'line whole and its indent left off, to be put straight after the words that name the line. It '
         'answers an empty string when the file cannot be read, when the number is outside the file, or when '
         'that line is blank, so the caller can add the result without testing it. It is plumbing for text '
         "that points at a file: an Episode's own tools that read a file for a go are read_file and "
         'search_files, not this.',
 'shows': 'import tempfile\n'
          'from pathlib import Path\n'
          'from function_library.file_tools.file_tools import line_said\n'
          '\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    file = Path(folder) / "task.py"\n'
          '    file.write_text("import os\\n\\n    x = 1\\n", encoding="utf-8")\n'
          '    assert line_said(file, 3) == " (that line reads: x = 1)"\n'
          '    assert line_said(file, 2) == ""\n'
          '    assert line_said(file, 9) == ""\n'
          '    assert line_said(Path(folder) / "none.py", 1) == ""\n',
 'runs': 'python',
 'leads_to': (('file_tools/lessons/file_tools/line_said/why_a_named_line_carries_its_words.py',
               'why a message that names a line says the line too, and where it is used: the checks of an '
               'Episode folder saying where a go of the folder raised'),
              ('file_tools/lessons/file_tools/patch_file/changing_exact_text_in_a_file.py',
               "patch_file, which the reader can give the line's words as the old text it replaces: what it "
               'answers, and why that text must stand once in the file'))}
