LESSON = {'topic': 'An identifier built from several parts escapes each part separately, so two different sets of '
          'parts can never give the same identifier',
 'use_when': 'naming a population, a result or a record by joining the ids of the things it is made of with '
             'a separator, where an id may itself hold the separator or the escape character',
 'files': ('messages/final_to_parent.py',),
 'says': 'scope(*segments) checks that every segment is a non-empty string, escapes each segment on its own '
         '(the percent sign first, becoming %25, and then the slash, becoming %2F) and joins them after the '
         'prefix phylogeny/ with slashes. Because the escape is applied to each part before the join, a '
         "slash inside a part can never look like the separator between two parts, so ('a/b', 'c') and ('a', "
         "'b/c') give different identifiers. The percent sign is escaped first and is itself escaped, so an "
         'id that already holds the text %2F is not read back as a slash.\n'
         '\n'
         'When to build it so: an identifier is made of ids that come from outside (names of files, members, '
         'trees) and is later compared for equality or used as a key; a plain join would let two different '
         'scopes alias one another and share a record.\n'
         '\n'
         'Fixed numbers: none; the prefix and the two escapes are the format of the identifier.',
 'shows': 'from function_library.calculations import phylogeny_calculation_contracts as c\n'
          "assert c.scope('a/b', 'c') != c.scope('a', 'b/c')\n"
          "assert c.scope('a%2Fb') != c.scope('a/b')\n"
          "print(c.scope('a/b', 'c'))",
 'runs': 'python'}
