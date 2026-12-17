LESSON = {'topic': 'Credit for gathered things: a fixed amount for each distinct usable record, nothing for repeats, '
          'failures or what the parent already held',
 'use_when': "an Episode's work is to produce things that each add to what is held (a built database, a "
             'prepared input) and its credit must pay each new useful thing once, so that building the same '
             'thing again or failing earns nothing',
 'files': ('credit.py',),
 'says': 'prepared_credit(reader, unit, *, known_keys=()) returns unit times the number of distinct '
         'data_keys among the usable rows the reader holds, leaving out the keys in known_keys. Each part of '
         'that is the rule:\n'
         '- usable only: a row that is failed or incomplete earns nothing, however much work it took. '
         'Recording it is still right (the row says why it failed), but the credit pays progress, and a '
         'build that is not usable is not yet something the next step can use.\n'
         '- distinct keys: the key is made from the input digest, the kind and every option, so building the '
         'same thing a second time (a repeat of a held key) gives the same key and earns nothing; the same '
         'input with a different option is a different key and earns.\n'
         '- known_keys: the keys the parent already held, which the caller passes in; a key in it earns '
         'nothing.\n'
         '- the unit comes from the commission (it is the argument, not a number in the function): what one '
         'new usable record is worth is set where the Episode is commissioned.\n'
         '\n'
         'This is credit as progress where the work gathers things that each add to what is held: each new '
         'thing is progress. The count is taken from the rows held now: a row is never deleted, but writing '
         'its key again with other values makes the next revision, and a key rewritten as not usable, or '
         'withdrawn, no longer counts. The task that judges whether the built data served the work (a later '
         'search that used it) is scored elsewhere and is not part of this credit.\n'
         '\n'
         'Circumstance: use this where each product is a step toward a later use and a repeat is a waste. '
         'Where the work improves one answer, the credit is the rise of the best task score instead; where '
         'an Episode must be paid for exploring before anything is usable, this design pays nothing until '
         'the first usable record.',
 'shows': 'from function_library.records.prepared_data import prepared_credit\n'
          '\n'
          'class Table:\n'
          '    def select(self, where=None):\n'
          "        rows = [{'data_key': 'a', 'usable': True}, {'data_key': 'a', 'usable': True},\n"
          "                {'data_key': 'b', 'usable': True}, {'data_key': 'c', 'usable': False}]\n"
          '        return [r for r in rows if where is None or all(r[k] == v for k, v in where.items())]\n'
          'class Reader:\n'
          '    def table(self, declaration):\n'
          '        return Table()\n'
          '\n'
          'assert prepared_credit(Reader(), 2.0) == 4.0\n'
          "assert prepared_credit(Reader(), 2.0, known_keys=['a']) == 2.0",
 'runs': 'python',
 'seen_in': (('records/prepared_data.py', 'prepared_rows: the usable rows this credit counts'),
             ('jobs/blast_preparation_run.py',
              'establish_prepared and acquire_prepared_data: every ended job writes its row, usable or not; '
              'the credit counts only the usable')),
 'leads_to': (('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'the same credit beside the form adjusted for findings that are restated and corrected, and '
               'the stop rule that fits a credit of this kind'),
              ('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'why a failed or incomplete build is still written as a row though it earns nothing'))}
