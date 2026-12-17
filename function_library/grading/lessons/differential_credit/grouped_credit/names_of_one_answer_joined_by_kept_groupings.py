LESSON = {'topic': 'When several names are one answer: the credit read under the joinings of names the Episode keeps, '
          "entries paid by the names as found and each test's differential under the joining, the credit "
          'being the best joining held so making the scores honest earns and flipping back and forth earns '
          'nothing',
 'use_when': 'candidates that arrive under several names for one thing (spellings of one function, synonyms, '
             'duplicate labels), so that the two leading candidates may be two names of one answer; merging '
             'candidates after the fact without rewriting the evidence; an Episode whose way of reading its '
             'own results can change during a run and whose credit must reward a better reading once, never '
             'a change of reading by itself',
 'files': ('credit.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': 'Where candidates are named as they are found, one function arrives under several names; each '
         "name's score is the score of a spelling, not of the function, and the two leaders can be two "
         'spellings of one thing, so the separation a test is paid for is not of two answers. The Episode '
         "keeps joinings of names as records, and each target's credit is the HIGHEST of credit_under over "
         'the joinings held, reading as found being one of them (grouped_credit). In credit_under each '
         "candidate's entry is paid once by its name as found and does not change with a joining; only each "
         "test's one differential is taken from the table read under the joining. So an entry paid is never "
         'taken back when names are joined later (five spellings of one function earn five entries, for want '
         'of a more absolute measure). For a fixed joining credit_under never falls as tests are added (a '
         "held test's entries and differential depend only on the tests before it), and a joining once held "
         'stays held, so the highest never falls: the Episode keeps the joinings, never past credit values.\n'
         '\n'
         "Why: joining names is there to make the candidates' scores honest, and improving that honesty "
         'earns credit; the reading may flip back and forth as new evidence comes in, but flipping without '
         'new evidence is net neutral. A joining that makes the two leaders two different answers gives real '
         'differentials and raises the credit; holding a joining again, going back to one held, or one no '
         'better, adds nothing; splitting one answer in two earns about nothing, since the halves respond '
         'alike to the same test. The joining that earns is the one that separates the leaders best, so the '
         'choice and the credit agree. Two designs sit together here, each for its own circumstance: new '
         'evidence earns through the sum over tests, and a new reading of evidence already held earns only '
         'what it lifts the best reading so far.\n'
         '\n'
         "How a table is read under a joining. regrouped(measurements, groups) reads each member's "
         "measurements as the group's, under group_key (GROUP_PREFIX 'group:' followed by the members' keys "
         "sorted and joined by '|', the same for the same members in any order; a key with that prefix is a "
         'group, any other a candidate as found). The records stay as observed: only the candidate a '
         "measurement is read as changes. The members' measurements in one test become one candidate's "
         'replicates, so the group gets what the test would have given one name (for a database search, the '
         "claim of the group's hits together). A cluster test gives one measurement per candidate, so there "
         'the members are joined into one row: the share over all their sequences (the sum of '
         "'in_target_cluster' over the sum of 'size'), the summed size its evidence; a cluster row of a "
         "grouped candidate must carry both. member_key(member) is vocabulary + ':' + (identifier or name), "
         'the same key a measurement gets, so candidates of different vocabularies are never one; '
         'grouping_keys turns a kept grouping, whose members are named as the table returned them, into the '
         'lists of keys regrouped takes. held_groupings(reader) reads the JSON artifact of every held source '
         "of provider GROUPING_PROVIDER ('candidate_grouping'), in the order obtained; a joining that joined "
         'nothing is held as an empty list.\n'
         '\n'
         "What the table shows. candidate_table keeps the 'candidates' rows as found, by name, and gives "
         "each target's 'credit' as grouped_credit over the held joinings; with in_force (the latest "
         "joining, passed when it joins anything) each target also carries 'grouped_candidates', its "
         "candidates rescored under it (one entry per group or lone candidate with its 'members', 'score' "
         "and 'sheets', highest score first), and 'grouping_in_force'. The same readings carry into what is "
         "still to be earned: dataset_bests_under gives each dataset's best under one joining, and the max "
         'potentials add what one differential under a joining can add.\n'
         '\n'
         'Who makes the joining. It is made automatically, by one model call of a tool '
         '(annotation_settling), run by code after a unit changed the candidates whenever a name was not '
         "sorted by the latest joining, and kept as a source the table reads; not by the Episode's deciding "
         'model, because it needs no iterative decision. These functions only read under it. With no joining '
         "held the credit is the table's credit as found.",
 'shows': 'from function_library.grading.differential_credit import credit_under, group_key, grouped_credit, '
          'regrouped\n'
          '\n'
          "rows = [{'test': 'pairwise:blastp@s1', 'candidate': name, 'value': value}\n"
          "        for name, value in (('A1', 0.9), ('A2', 0.85), ('B', 0.5))]\n"
          "rows += [{'test': 'pairwise:blastp@s2', 'candidate': name, 'value': value}\n"
          "         for name, value in (('A1', 0.9), ('A2', 0.88), ('B', 0.1))]\n"
          '# As found the leaders are two spellings of one function: s2 earns only |0.9 - 0.88|.\n'
          'assert abs(credit_under(rows, ()) - (0.9 + 0.85 + 0.5 + 0.02)) < 1e-9\n'
          '# Joined, the leaders are the function and B: s2 earns |0.9 - 0.1|; the three entries stay as '
          'found.\n'
          "joined = [['A1', 'A2']]\n"
          'assert abs(credit_under(rows, joined) - (0.9 + 0.85 + 0.5 + 0.8)) < 1e-9\n'
          '# The credit is the best reading held: holding a joining again, or going back, adds nothing.\n'
          'best = grouped_credit(rows, [joined])\n'
          'assert best == credit_under(rows, joined) and grouped_credit(rows, [joined, [], joined]) == best\n'
          "# Read under the joining, a clustering's members become one group measured over all their "
          'sequences.\n'
          "cluster = [{'test': 'cluster:mcl@c1', 'candidate': 'A1', 'value': 1.0, 'size': 3, "
          "'in_target_cluster': 3},\n"
          "           {'test': 'cluster:mcl@c1', 'candidate': 'A2', 'value': 0.0, 'size': 1, "
          "'in_target_cluster': 0}]\n"
          '(row,) = regrouped(cluster, joined)\n'
          "assert row['candidate'] == group_key(['A2', 'A1']) and row['size'] == 4 and row['value'] == 0.75\n"
          "assert cluster[0]['candidate'] == 'A1'   # the records are not changed\n",
 'runs': 'python',
 'seen_in': (('grading/differential_credit.py',
              'grouped_credit (the highest over the joinings held), credit_under and _test_credits_under '
              '(entries as found, differentials under the joining), regrouped, group_key and GROUP_PREFIX, '
              'dataset_bests_under'),
             ('grading/candidate_measurements.py',
              'held_groupings, grouping_keys, member_key, _grouped and candidate_table (the credit over the '
              'joinings, the candidates rescored under the one in force), dataset_bests over the readings'),
             ('tools/annotation_settling.py',
              'the one automatic model call that sorts the names and keeps the joining as a source'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'grouping_in_force (the latest joining when it joins anything), real_groupings, '
              'grouping_room')),
 'leads_to': (('tools/lessons/annotation_settling/settle_annotations/settling_after_a_unit_changed_the_candidates.py',
               'who makes the joining: one model call run by code after a unit changed the candidates, and '
               'when a new joining is made'),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               'how the bounds of one more test stay proved when joinings are held'),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'the credit that is read here under each joining'))}
