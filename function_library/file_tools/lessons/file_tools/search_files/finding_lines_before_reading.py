LESSON = {'topic': 'search_files: finding the lines that hold a pattern in the files under a folder',
 'use_when': 'a go has to find where something is in a folder of files, or which part of a long file to '
             'read, before reading it',
 'files': ('task.py',),
 'says': 'search_files(pattern, path, name, most) answers {"pattern", "matches", "count", "error", '
         '"unfinished"}. pattern is a regular expression; path is the folder searched (the working folder '
         'when left out); name, when given, is a glob the file names must fit, such as "*.py"; most is how '
         'many matches come back (50 when left out). Each match is {"path": the file\'s absolute path, '
         '"line": its number, "text"}. count is how many lines hold the pattern, all of them, so a count '
         'above the matches brought back says how many were left out; ask again with a larger most or a '
         'narrower pattern. error says why a search failed, such as a pattern that is no regular expression. '
         'unfinished is None when every file was searched; when the search was stopped early (it timed out) '
         'it holds what was said of that, and count is then only a lower bound, not a measure of the whole. '
         'Search first, then read the part found with read_file from the line number.',
 'leads_to': (('file_tools/lessons/file_tools/search_files/a_true_count_and_the_limits_of_one_search.py',
               'why count is every matching line whatever most is, the time limit after which it is only a '
               "lower bound, the cut of each match's text, and that names only pick the files searched"),
              ('file_tools/lessons/file_tools/read_file/reading_a_long_file_in_parts.py',
               'reading the part found with read_file from its line number, and reading on from where a read '
               'stopped'))}
