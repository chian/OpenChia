LESSON = {'topic': "Why a message that names a line of an Episode's file says the line too",
 'use_when': 'a check, a test or a report tells an Episode that something is wrong at a line of a file it '
             'wrote, such as where a run of its folder raised',
 'files': ('messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': 'Whoever wrote a file is often shown it without line numbers, so "task.py line 160" alone sends it '
         'searching for it. Put line_said(path, number) straight after the words that name the line, as in '
         'f"{file} line {number}{line_said(path, number)}", and the reader is given the line\'s own words, '
         'which it can find by search_files or use as the old text of patch_file. This is how the checks of '
         "an Episode folder say where a go of the folder raised: the file and the line of the folder's own "
         'code, and what that line reads. It reads the file from this machine, at the path given, so the '
         'path must be one this process can open; it adds nothing (an empty string) when it cannot, and it '
         'changes nothing in the file.',
 'leads_to': (('file_tools/lessons/file_tools/line_said/naming_a_line_with_its_words.py',
               'exactly what line_said answers: the line whole with its indent left off, and the empty '
               'string it gives when the file cannot be read, the number is outside the file or the line is '
               'blank'),
              ('file_tools/lessons/file_tools/patch_file/changing_exact_text_in_a_file.py',
               'how the reader then changes that line with patch_file, giving old text long enough to stand '
               'once in the file, and what comes back when it does not'),
              ('file_tools/lessons/file_tools/search_files/finding_lines_before_reading.py',
               'how the reader finds the named line by its words with search_files when it does not know '
               'which file, and reads around it from the line number found'))}
