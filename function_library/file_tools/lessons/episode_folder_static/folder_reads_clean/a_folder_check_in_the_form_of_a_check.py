LESSON = {'topic': 'folder_reads_clean: the static reading of an Episode folder as a check that passes or fails',
 'use_when': 'a check of an Episode folder has to say whether every Python file of it reads clean, with a '
             'reason that names each problem',
 'files': ('episode.py',),
 'says': 'folder_reads_clean(path) makes the static reading of the folder at path (see static_reading, which '
         'teaches what is read) and answers it in a check\'s form: {"passed", "tried", "seen", "reason"}. '
         'passed is True when no file has a problem; tried says how the folder was read; seen is the whole '
         'static_reading answer; reason says how many Python files read clean and, when some did not, names '
         'every problem with its file and line, then what could not be read. It is a check made on a built '
         'folder, not a step a go takes; a go that wants to know whether a file it wrote is sound gets that '
         'from the tested part of what write_file and patch_file answer.',
 'leads_to': (('file_tools/lessons/episode_folder_static/static_reading/reading_a_folder_without_running_it.py',
               'what the reading behind this check finds in a folder: a file that does not compile, an '
               'undefined name, an import not found, a part not written as the runner calls it, a tool TOOLS '
               'does not bind, and how share_clean is counted'),
              ('file_tools/lessons/episode_folder_static/static_reading/what_it_leaves_to_others_and_passes_over.py',
               'why a folder can pass this check with a tool it takes as tools["x"] unbound or a guarded '
               'import unsaid, and why a star import is said only under cannot_read: what the reading says '
               'only once, leaves to a check of the loaded folder, or passes over'),
              ('file_tools/lessons/episode_folder_static/static_reading_of_file/the_test_that_comes_with_every_edit.py',
               'what a go gets in place of this check: the reading of one Python file, given back as tested '
               'with every .py file write_file or patch_file writes, so the next go chooses with it'))}
