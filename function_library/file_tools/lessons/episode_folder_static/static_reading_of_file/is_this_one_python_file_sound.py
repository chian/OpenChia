LESSON = {'topic': 'The static reading of one Python file, wherever it is, with no contract read of it',
 'use_when': 'one Python file, such as a script a go wrote, is to be told whether it compiles, uses no '
             'undefined name and imports what can be found, without running it',
 'files': ('task.py',),
 'says': 'static_reading_of_file(path) reads the one Python file at path from its text, importing and '
         'running nothing, and answers {"problems", "cannot_read", "clean"}: problems by line, each {"line", '
         '"what", "text"} (line and text None when the problem is of the whole file, or when the path is not '
         'a file); what could not be read in it, and why; and clean, True when there is no problem. No '
         'contract is read of it: it is not asked to be a part of an Episode. Which Python will run the file '
         'cannot be known, so a module this Python does not find is said under cannot_read and is not a '
         'problem; what fails whichever Python runs it is a problem, such as a relative import of a file '
         'that is not there, or a name asked of a module of the library or one beside the file that its '
         'source does not bind. The file tools give this answer back as "tested" with every .py file they '
         'write or patch, so a go rarely calls it on its own.',
 'shows': 'import tempfile\n'
          'from pathlib import Path\n'
          'from function_library.file_tools.episode_folder_static import static_reading_of_file\n'
          '\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    good = Path(folder) / "good.py"\n'
          '    good.write_text("x = 1\\nprint(x)\\n", encoding="utf-8")\n'
          '    assert static_reading_of_file(good)["clean"] is True\n'
          '    bad = Path(folder) / "bad.py"\n'
          '    bad.write_text("x = y\\n", encoding="utf-8")\n'
          '    seen = static_reading_of_file(bad)\n'
          '    assert seen["clean"] is False\n'
          '    assert seen["problems"][0]["line"] == 1\n'
          '    assert static_reading_of_file(Path(folder) / "none.py")["clean"] is False\n',
 'runs': 'python',
 'leads_to': (('file_tools/lessons/episode_folder_static/static_reading_of_file/the_test_that_comes_with_every_edit.py',
               'why this reading is given back as tested with every write and patch of a .py file, so a go '
               'rarely calls it itself, and what comes back when the terminal is not local'),
              ('file_tools/lessons/episode_folder_static/static_reading/reading_a_folder_without_running_it.py',
               "the reading of a whole Episode folder, which adds the runner's contract: the part files, "
               'what each must define, the arguments it is called with, and the tools TOOLS binds'),
              ('file_tools/lessons/episode_folder_static/static_reading/what_it_leaves_to_others_and_passes_over.py',
               'what the reading passes over without a word, such as an import guarded by try and except '
               'ImportError, and what it puts under cannot_read, such as a star import'))}
