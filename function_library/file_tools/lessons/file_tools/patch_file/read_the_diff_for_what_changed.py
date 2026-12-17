LESSON = {'topic': 'patch_file finds old by close matches too, so the diff, not old, says what changed',
 'use_when': 'a go patches a file and the next go must know which lines were really changed, or a patch '
             'keeps failing to find its text',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'patch_file(path, old, new) hands old and new to the wrapped tool, which looks for old through a '
         "chain of ever looser matches: the text exactly first, then with each line's ends trimmed, with "
         'runs of spaces and tabs made one, with the indent ignored, with written escapes read as the '
         'characters, with only the first and last lines trimmed, with typographic quotes, dashes and spaces '
         'made plain, and last by blocks whose first and last lines agree and whose other lines are alike '
         'enough. So old copied with a slightly different indent or quote can still land, and the change '
         'made is what "diff" shows, which is what a summary keeps rather than old. Whatever the match, it '
         'must be found in one place only: when it stands in more than one place nothing changes and error '
         'names the places, and a longer old with lines around it makes it unique. Nothing changes either '
         'when old is empty or only white space, or when no match is found; error then says which, and for a '
         'miss can show the closest lines of the file. When new (eight characters or more) already stands in '
         'the file and old does not, the wrapped tool takes the edit as made already: changed is True, diff '
         'is empty and nothing was written, so changed True with an empty diff means the file was already as '
         'asked. tested is given only when changed is True. To replace a whole file, or text that cannot be '
         'told apart from its like, write_file writes the whole of it.',
 'leads_to': (('file_tools/lessons/file_tools/write_file/what_the_tested_reading_is_worth.py',
               'what the tested reading given with a changed .py file tells and does not tell, and how much '
               'credit it is worth'),
              ('file_tools/lessons/file_tools/write_file/writing_a_whole_file_and_reading_the_test.py',
               'writing the whole file in one step, for text that cannot be told apart from its like, with '
               'the fields write_file answers'),
              ('file_tools/lessons/file_tools/read_file/a_step_of_the_go_not_a_loop_inside_it.py',
               'the path a patch is one step of: write, run, read the error and patch the line, each a go, '
               'with what patch_file answered carried in the summary the next go chooses from'))}
