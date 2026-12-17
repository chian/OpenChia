LESSON = {'topic': 'Whether one command printed a number worked out, with the reason in one sentence',
 'use_when': 'the code that reads a report has the one command a number is said to come from and needs a yes '
             'or the reason it does not count, in its own words for what would count',
 'files': ('messages/read_from_child.py',),
 'says': 'printed_in(value, command, called, then=WHAT_COUNTS) takes one command {"command", "exit_code", '
         '"output"}, the words that name it in a reason ("command 2 of go 3"), and the sentence that says '
         'what would count, which ends the reason. It returns {"printed": True, "line"} with the first line '
         'that shows the number worked out, or {"printed": False, "why"}: the command did not print it, '
         "printed it only where it was written in its own text (the line stands whole in the command's text, "
         'or a number of three or more digits is held there written the same way), or its output was cut and '
         'the middle left out. A value that is no finite number gives printed False. It is the rule that '
         "printed_by and the root's enter both answer through, so every caller says the same thing; a "
         'designer who wants an answer for a go calls printed_by, which finds the command, and calls '
         'printed_in only for a command already in hand. The fuller lesson is of printed_by.',
 'leads_to': (('printed_numbers/lessons/printed_numbers/printed_by/did_a_command_of_this_go_print_it.py',
               'the fuller lesson: how the command of a given go is found and every reason a number of that '
               'go was not printed, so a designer with a go in hand calls it instead'),
              ('printed_numbers/lessons/printed_numbers/printed_in/a_reported_row_checked_from_its_own_shown_by.py',
               'where calling this on one command is the right thing: a number checked from the command and '
               'line its report names, with the then that says what would count'),
              ('printed_numbers/lessons/printed_numbers/where_printed/two_ways_a_number_was_written_and_the_three_digit_cut.py',
               "the two ways a printed number is found only written in the command's own text, and the "
               'three-digit cut between them'))}
