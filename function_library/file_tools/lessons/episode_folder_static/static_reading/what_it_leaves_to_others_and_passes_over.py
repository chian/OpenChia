LESSON = {'topic': 'What the static reading says only once, leaves to another check, or passes over, as the code has '
          'it',
 'use_when': 'reading what a static reading of a folder or a file reported, or why it reported nothing about '
             'a tool, a guarded import or a star import',
 'files': ('episode.py', 'task.py'),
 'with': ('static_reading_of_file',),
 'says': 'A tool task.py takes as tools["x"] that TOOLS in episode.py does not bind is said by '
         'static_reading only when it finds the folder cannot load anyway (a part missing or not as the '
         'runner calls it, or a problem in a file the load runs); for a folder that loads it is left to a '
         "check made of the loaded folder, so that, in the module's own words, the same fact is never said "
         'twice. tools.get("x") of a tool TOOLS does not bind is always said, since it quietly gets None. '
         'TOOLS that is not a dict written with constant names, or that a call such as TOOLS.update changes, '
         'is said under cannot_read and its tools are not checked. An import inside a try whose except '
         'catches ImportError, ModuleNotFoundError, Exception or BaseException, or has a bare except, is '
         'taken as meant to be able to fail and is not said. A file that imports * from a module has its '
         'names left unchecked, said under cannot_read, since what it defines cannot be told without '
         'importing it. Where a part defines its function more than once, the arguments of its last def in '
         'the file are read, as a later def binds the name over an earlier one; a function part bound by '
         'anything but a def has its arguments said under cannot_read. Annotations are not read for '
         'names.The files of child Episode folders, and those under a tests folder ("an Episode\'s own test '
         'files try it and are no part of it"), are not read. An absolute import is looked for first in the '
         "folder's own repository, by reading its files (the directory above the topmost package the folder "
         'is in, and the nearest directory above holding .git, pyproject.toml or setup.py), and then through '
         "the running Python's own finders one package at a time, so nothing is imported, and a folder kept "
         "in another repository whose packages share a name with this one's is read against its own. Of one "
         'file read by static_reading_of_file, a module this Python does not find is said under cannot_read, '
         'not as a problem, since the file may run under another Python.',
 'shows': 'import tempfile\n'
          'from pathlib import Path\n'
          'from function_library.file_tools.episode_folder_static import static_reading_of_file\n'
          '\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    guarded = Path(folder) / "guarded.py"\n'
          '    guarded.write_text("try:\\n    import no_such_module_here\\nexcept ImportError:\\n    '
          'pass\\n", encoding="utf-8")\n'
          '    seen = static_reading_of_file(guarded)\n'
          '    assert seen["clean"] is True and seen["cannot_read"] == []\n'
          '    starred = Path(folder) / "starred.py"\n'
          '    starred.write_text("from json import *\\nprint(dumps(1))\\n", encoding="utf-8")\n'
          '    seen = static_reading_of_file(starred)\n'
          '    assert seen["clean"] is True and seen["cannot_read"]',
 'runs': 'python',
 'leads_to': (('file_tools/lessons/episode_folder_static/static_reading/reading_a_folder_without_running_it.py',
               'the reading itself: the problems it finds, the fields of its answer and how share_clean is '
               "counted, which this lesson's exceptions qualify"),
              ('file_tools/lessons/episode_folder_static/static_reading_of_file/is_this_one_python_file_sound.py',
               'the reading of one Python file, where a module this Python does not find goes under '
               'cannot_read: its answer fields and how to call it'))}
