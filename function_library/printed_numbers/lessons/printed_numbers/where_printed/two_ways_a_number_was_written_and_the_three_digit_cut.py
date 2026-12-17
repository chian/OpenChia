LESSON = {'topic': 'The two ways a printed number is found written in the command, and the three-digit cut between '
          'them',
 'use_when': 'a measuring command must print a number so that it counts as worked out; deciding how a script '
             'prints a score, an error or a count; reading why a printed number was refused as written in '
             'the command',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'where_printed calls a number on an output line written in the command, not worked out, in one of '
         'two ways, and says which. First, the line, with the space around it taken off, stands whole in the '
         "command's own text, not inside a longer word or number: an echo or a print of fixed words, as echo "
         '"count: 2". Second, the number as the line writes it has LONG (3) or more digits and the '
         "command's text holds it written the same way: a script that holds 0.142 and prints 0.142. "
         'Otherwise the command printed it. The writing must match: a text that holds 200.0 does not make a '
         'printed 200 written. A number matches at the precision it was written: 0.5 is shown by "0.5" and '
         '"0.50", not by "0.51" or "0.5123". A number inside the terminal\'s notice that it cut long output '
         'is not read. Every line is looked at, and the number counts when any one line shows it worked out. '
         'The fixed number LONG = 3: a one- or two-digit number turns up in the text of nearly any real '
         'script (an index, a rounding, a parameter), so its standing there shows nothing; a script that '
         'counts the values above 2.0 and prints "count above 2.0: 2" worked that 2 out, wherever else a 2 '
         'stands in it. LONG is a tolerance inside the automatic code that sorts a number as written or '
         'worked out; no choice of an Episode is made by it. What it passes over, as it is: a one- or '
         'two-digit number typed into a print whose line does not stand whole in the text counts as worked '
         'out, so print(\'accuracy\', 0.9) printing "accuracy 0.9" counts where echo "accuracy 0.9" does '
         'not. And a line that is nothing but the number stands whole in any text that holds that number on '
         'its own, so a measuring command prints each number with words beside it. These lines run as '
         'written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import where_printed\n'
          '\n'
          '\n'
          'def written(value, command, output):\n'
          '    lines = where_printed(value, [{"command": command, "exit_code": 0, "output": output}])\n'
          '    return [line["written_in_command"] for line in lines]\n'
          '\n'
          '\n'
          'assert written(0.142, "python3 -c \\"e = 0.142; print(\'bpe error\', e)\\"", "bpe error 0.142") '
          '== [True]\n'
          'assert written(2, "python3 count.py --above 2.0 --top 2", "count above 2.0: 2") == [False]\n'
          'assert written(200, "python3 -c \\"print(\'total\', int(200.0))\\"", "total 200") == [False]\n'
          'assert written(7, "python3 -c \\"n = 7; print(n)\\"", "7") == [True]\n'
          'assert written(0.5, "python3 measure.py", "a 0.50\\nb 0.51\\nc 0.5123") == [False]\n'
          'assert written(0.9, "python3 -c \\"print(\'accuracy\', 0.9)\\"", "accuracy 0.9") == [False]\n'
          'assert written(0.9, \'echo "accuracy 0.9"\', "accuracy 0.9") == [True]\n',
 'runs': 'python',
 'leads_to': (('commands/lessons/terminal_command/run_command/one_command_a_go.py',
               'how a program of several statements is handed to Python inside a command, which makes the '
               "program's text the command's own, so a number written in it is read against this rule"),
              ('printed_numbers/lessons/printed_numbers/where_printed/a_row_with_what_shows_it.py',
               'how a number that counts as worked out is reported up as a row with the command and the line '
               'that show it'),
              ('printed_numbers/lessons/printed_numbers/printed_in/a_reported_row_checked_from_its_own_shown_by.py',
               'the one sentence a refused number gets, which names the way it was written and ends with '
               'what would count, and what it says when the output was cut'))}
