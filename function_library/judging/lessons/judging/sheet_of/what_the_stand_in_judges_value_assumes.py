LESSON = {'topic': "What the stand-in judge's value assumes, and the numbers the sheet carries",
 'use_when': 'reading or reporting a score a model made by standing in for a hidden judge, and deciding how '
             'far to trust it against a score the task itself returns',
 'files': ('credit.py', 'task.py', 'messages/internal_summary.py'),
 'says': 'sheet_of carries with every value what it assumes, so whoever reads the number reads its limits '
         'with it: the versions come from one model, asked once, so they agree with each other more than '
         'with the real judge, and the value runs high and is less certain than its range says; a question '
         'the stand-in wrote may not be one the real judge asks, and the real judge may ask what no version '
         'asks; every question counts the same, where the real judge may weigh them otherwise; a yes is the '
         "model's reading of the file, checked against no source; and the versions' scores are taken as "
         'drawn independently from one normal distribution, so with few versions the range holds the mean '
         'less often than its level says. When there are two or more versions and every one gives the same '
         'score, one more assumption is added: the range has no size, and the true uncertainty is larger '
         'than it says. The value is an estimate of the hidden score, not that score, and an estimate that '
         'runs high is systematically off. Its numbers: the range is that of scores_over_splits at its '
         "default level, 0.95, the standard error of the mean of the versions' scores times Student's t "
         'quantile; it is not held between 0 and 1, so with two versions that differ it can reach well '
         'outside them (with one degree of freedom the quantile is about 12.7). measured holds, for each '
         'version, its number of questions, its yes and its share, the spread, standard error, degrees of '
         'freedom and quantile, and what answers_to said of the reading (answer_asks, file_windows, how). '
         'read is taken and not used: nothing of what read_whole said reaches the sheet.',
 'shows': 'from function_library.judging.judging import ASSUMPTIONS, sheet_of\n'
          '\n'
          'versions = [{"questions": ["a?", "b?"]}, {"questions": ["c?", "d?"]}]\n'
          'agree = sheet_of(versions, [[True, False], [False, True]], {})\n'
          'assert agree["lower"] == agree["upper"] == 0.5 and len(agree["assumptions"]) == len(ASSUMPTIONS) '
          '+ 1\n'
          'apart = sheet_of(versions, [[True, True], [True, False]], {}, {"answer_asks": 1, "file_windows": '
          '1})\n'
          'assert apart["lower"] < 0 and apart["upper"] > 1\n'
          'assert apart["measured"]["file_windows"] == 1 and apart["level"] == 0.95',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/scores_over_splits/splits_of_one_data_set_or_runs_with_fresh_randomness.py',
               'the test whose range this sheet uses, and why scores that share what they were made from '
               'agree more than independent ones and give a range on the narrow side'),
              ('judging/lessons/judging/certainty_of_judging/one_certainty_read_as_every_test_reads_it.py',
               'how the range becomes a certainty, and why versions that agree exactly read as fully certain '
               'though these assumptions say the true uncertainty is larger'),
              ('judging/lessons/judging/versions_of/versions_in_one_reply_as_many_as_judges_differ.py',
               'why the versions come from one reply of one model, the source of the first assumption, and '
               'what keeps their number honest'))}
