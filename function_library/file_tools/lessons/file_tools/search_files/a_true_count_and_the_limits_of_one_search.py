LESSON = {'topic': 'search_files: why its count is every matching line, and the limits of what one search brings back',
 'use_when': 'a go counts or finds where a pattern stands across many files, and needs to know whether the '
             'count is the whole or only part',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'The wrapped search tool gathers no more lines than the limit it is given, so its own count can '
         'never pass that limit. search_files therefore asks it again with twice the limit until it counts '
         'fewer lines than it was allowed, and only then answers: count is every line that holds the '
         'pattern, and matches is the first most of them. The loop has no fixed number of tries; it ends '
         'because a search finds a finite number of lines, and each try is a fresh call, so the wrapped '
         "tool's refusal of the same search asked again and again never comes into it. Twice is only how "
         'fast the limit grows: the count comes back whole whatever the factor, so no decision of the '
         'Episode turns on it. The 50 matches given when most is not named (MATCHES_AT_ONCE) is a page size: '
         'the go chooses another by passing most, and the count is whole whatever most is, so no decision of '
         'the Episode turns on it. The wrapped tool has limits of its own: each search may take 60 seconds, '
         'after which it stops and says so (then unfinished holds what it said, and count is only a lower '
         'bound), and the text of each match is cut to its first 500 characters, so read the line with '
         'read_file or read_text when the whole of it matters. It searches the lines of files, not their '
         'names: name only picks which files are searched, so a file none of whose lines holds the pattern '
         'is not found, however its name reads. Text that looks like a secret comes back replaced by a '
         'marker, as read_file gives it.',
 'leads_to': (('file_tools/lessons/file_tools/search_files/finding_lines_before_reading.py',
               'the fields search_files answers, what pattern, path, name and most each take, and searching '
               'before reading'),
              ('file_tools/lessons/file_tools/read_file/reading_a_long_file_in_parts.py',
               'reading a matching line past the 500 characters a match is cut to, by its line number with '
               'read_file, and the limits of that read, which shortens a line past 2000 characters'))}
