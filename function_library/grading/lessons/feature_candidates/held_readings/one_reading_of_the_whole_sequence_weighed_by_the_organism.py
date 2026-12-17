LESSON = {'topic': 'Readings of the whole object are alternatives: one value is held, the tests under the others are '
          "set aside, and what is known of the object's source (its organism) weighs each test by a share, "
          'so the object alone overturns it only by a clear margin',
 'use_when': "a property that holds for the whole object and cannot take two values at once (a genome's "
             'genetic code, like its organism), where tests made under different values must not add up; '
             'letting what is known of the source of an object set an expectation for such a property that '
             'tests on the object can still overturn, but only with strong evidence and by the same margin '
             "whatever the object's size",
 'files': ('credit.py', 'task.py', 'messages/internal_summary.py'),
 'says': 'Some properties hold for a sequence as a whole and cannot be two at once: a genome cannot shift '
         'codes or hold two, as a sequence cannot be of two organisms, so credit is gained under one code or '
         'another, never under both. A test made under such a reading says so (its converter enters in '
         'ALTERNATIVES: the dimension, the value it was made under, the support it states for it, and the '
         'values it stands for). held_readings(tests, expected) gives, per dimension, the value held, the '
         "one its tests state the most support for, each test's support counted at its reading share (the "
         "first made on a tie), with every value's support; the tests set aside, made under another value; "
         "and each such test's share. In target_table a test set aside states nothing: it stays held and "
         'listed, and adds to no score and no credit. Tests under the held value add as usual, so running '
         'another value can gain only by being the better one. Since everything is settled again from all '
         'the records held, a later test that makes another value the better supported sets aside the tests '
         'of the value held before, and what they had earned is no longer counted.\n'
         '\n'
         "What a test states for its value is its converter's own measure of how well the whole sequence "
         'reads under it, which the number of statements cannot raise: for the gene finder the sum of its '
         "own scores of the genes it called, because under a code that is not the sequence's genes break "
         'into pieces each called with confidence, so the number of genes and their summed confidence can '
         'rise under a wrong code.\n'
         '\n'
         "The organism's pull. expected_readings(reader, scope) reads, from the sheet of candidate taxa over "
         'every source held (taxon_candidates.taxon_table), the code the taxonomy gives the leading '
         "candidate taxon, with that candidate's score, and the code of its leading rival, with the rival's "
         'score (the higher when both have one code); a sequence with no candidate taxon gets {}. '
         'reading_share(outside, stands_for) is (1 + s) / (1 + m), s the highest support held from outside '
         "the tests of any value the test stands for, m the highest of any value: 1 under the organism's "
         'code, 1 for every test when nothing is held, a half under another code when the leading taxon has '
         'score 1 (one classification of typical strength). target_table multiplies by it both what a test '
         'states for its value and the bit of every statement the test makes, so another code needs 1 + m '
         "times the support the sequence gives the organism's code to be held, whatever the sequence's "
         'length and the number of its genes, and the calls of a code held against the organism carry the '
         "share into their scores. Why: the genetic code is the organism's; it should not be easy to "
         'overturn it on the sequence alone, and the margin should be alike whatever the genome size, so the '
         'penalty for moving away from the organism scales with the number of protein features. A test '
         'stands for its own value and for the values it cannot take that read the sequence the same way, as '
         'its converter states (the gene finder on a short sequence takes codes 4 and 11 only, and under 11 '
         'stands for the standard code 1 as well). The 1 above and below makes the share 1 when nothing is '
         "held and keeps it finite; a larger number there would weaken the organism's pull. It is a setting "
         'inside the scoring, not a choice taken from an Episode.\n'
         '\n'
         'What reads the reading held: feature_table states coding ends at the stop codons of the held code; '
         'the step that keeps feature records translates coding calls under it; the feature calling '
         "Episode's task.py orders the codes it offers by the same share (code_share) and names the code "
         'that counts for most to its model, its credit.py prices a gene finding at that share, and its '
         'internal summary shows the readings. In the gene annotation example the root passes the organism '
         "Episode's records to the feature calling Episode, which is how the candidate taxa are held there.",
 'shows': 'from function_library.grading.feature_candidates import held_readings, reading_share\n'
          '\n'
          "organism = {'11': 1.0}            # the leading candidate taxon (score 1) gives code 11\n"
          "assert reading_share(organism, ['11']) == 1.0 and reading_share(organism, ['4']) == 0.5\n"
          "assert reading_share({}, ['4']) == 1.0          # nothing held of the organism: every code counts "
          'whole\n'
          '\n'
          'def finding(name, code, support):\n'
          "    return {'test': name, 'alternative': {'dimension': 'genetic_code', 'value': code, 'support': "
          'support,\n'
          "                                          'stands_for': [code]}}\n"
          "tests = [finding('sequence_signal:prodigal:11:single@a', '11', 100.0),\n"
          "         finding('sequence_signal:prodigal:4:single@b', '4', 180.0)]\n"
          "readings, aside, shares = held_readings(tests, {'genetic_code': organism})\n"
          '# Code 4 states more of the sequence (180 against 100) but counts at half: 90. Code 11 is held; '
          'the other is set aside.\n'
          "assert readings['genetic_code']['held'] == '11' and aside == "
          "['sequence_signal:prodigal:4:single@b']\n"
          '# Without the organism the sequence alone decides.\n'
          "assert held_readings(tests, {})[0]['genetic_code']['held'] == '4'\n",
 'runs': 'python',
 'seen_in': (('grading/feature_candidates.py',
              'ALTERNATIVES, held_readings, expected_readings, reading_share; target_table setting tests '
              'aside and weighing the others by their share; feature_table reading stop codons under the '
              'code held'),
             ('grading/taxon_candidates.py', 'taxon_table, whose leader and rival give the codes expected'),
             ('grading/ncbi_taxonomy.py', 'the genetic code the prepared taxonomy gives every taxon'),
             ('grading/prodigal_calls.py',
              "the converter that states a gene finding's code, its support and the codes it stands for"),
             ('episodes/gene_annotation/feature_calling/task.py',
              'code_share: the codes offered in the order of their share'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "a gene finding's max potential at its code's share"),
             ('tools/feature_record_keeping.py', 'coding calls translated under the code held')),
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/simple_coherence_with_the_organism_and_with_parts.py',
               'the Episode in which the genetic code is held against the organism, with every code offered '
               'and its share shown'),
              ('grading/lessons/prodigal_calls/prodigal_call_sheet/one_genetic_code_per_sequence_compared_by_summed_score.py',
               "how the gene finder's converter states the support of a code and the codes it stands for"),
              ('grading/lessons/feature_candidates/same_slot/one_candidate_nested_or_rivals_from_located_statements.py',
               "how a coding call's end is moved over the stop codon of the code held, so a protein "
               "alignment's claim and a gene finder's call meet"),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'the credit of feature calls, which can step down when another reading comes to be held'),
              ('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'where this share sits among the kinds of coherence: why a part is multiplied by its '
               'agreement, and when the factor is a floor, a pure multiple, a share or an offset product'),
              ('episodes/lessons/choose_columns/criteria_that_change_during_a_run_are_pulled_to_where_they_started.py',
               'The same pull toward what is held, put on criteria an Episode may change.'))}
