LESSON = {'topic': 'A static reading of an Episode folder: where its files are broken, read without running any of '
          'them',
 'use_when': 'a folder of Episode files has been written and is to be checked for what stops it loading, a '
             'wrong name, a missing import or a part not written as the runner calls it',
 'files': ('episode.py', 'task.py'),
 'with': ('folder_reads_clean',),
 'says': 'static_reading(path) reads every Python file of the Episode folder at path from its text, '
         'importing and running nothing of it, and answers {"problems", "clean", "cannot_read", '
         '"files_read", "share_clean"}. problems is by file, each {"line", "what", "text"}; line and text '
         'are None when the problem is of the whole file, a part that is missing included. It finds a file '
         'that does not compile, a name used that nothing defines, an import that cannot be found, a part '
         'that does not define what the runner needs of it or is not written to take the arguments the '
         'runner calls it with, and a tool task.py takes that TOOLS in episode.py does not bind (taken as '
         'tools.get("x") always, as tools["x"] only when the folder cannot load anyway). The files of child '
         'Episode folders and of a tests folder are not read. share_clean is the share of files read clean, '
         'a part not yet written counting against it, and a path that is not a folder reads 0.0. A folder '
         'can pass this and still not work, so a clean reading is no evidence the Episode does well. '
         'folder_reads_clean(path) is the same reading in a check\'s form: {"passed", "tried", "seen", '
         '"reason"}, passed when no file has a problem, the reason naming each problem with its file and '
         'line. It is a check run on a folder, not a step a go takes.',
 'leads_to': (('file_tools/lessons/episode_folder_static/static_reading/what_a_clean_reading_is_worth.py',
               'what a clean reading is worth: little as evidence the folder works, so share_clean goes in '
               "at the lowest level of a designer's credit and the problems by file go into what it is "
               'shown'),
              ('file_tools/lessons/episode_folder_static/static_reading/what_it_leaves_to_others_and_passes_over.py',
               'the cases the reading says only once, leaves to another check or passes over, such as '
               'tools["x"] in a folder that loads, a guarded import, a star import, and which def is read '
               'when a part is defined twice'),
              ('file_tools/lessons/episode_folder_static/static_reading_of_file/is_this_one_python_file_sound.py',
               "the same reading of one Python file outside any folder, with no runner's contract read of "
               'it, and why a module this Python does not find is no problem there'))}
