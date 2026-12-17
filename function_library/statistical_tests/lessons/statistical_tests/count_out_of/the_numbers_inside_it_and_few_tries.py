LESSON = {'topic': 'The fixed numbers inside count_out_of, and how sure a share from few tries reads',
 'use_when': 'a share counted out of a number tried is graded, and the question is how its range and its '
             'certainty move as more is tried',
 'files': ('task.py', 'credit.py'),
 'says': 'count_out_of gives the Wilson score range of the share at level, 0.95 unless the caller gives '
         'another; the sheet keeps the level under parameters. The docstring gives what the Wilson range '
         'brings: it always lies within 0 and 1. Two pieces of it are guards of arithmetic, and no decision '
         'of an Episode turns on either. A float that is a whole number is taken as that number because, in '
         'the code\'s words, \'a program that parsed "6 20" may hand over 6.0 and 20.0\'. The ends are held '
         'so that the range always holds the share and reaches 0 or 1 exactly at no hits or all, since the '
         'arithmetic would otherwise leave 1e-17, not 0, for no hits in 2. Read as certainty on a scale of '
         '1, 6 out of 20 gives about 0.63 and 60 out of 200 about 0.87, while 0 out of 2 has a range wider '
         'than half the scale and reads at the floor, as sure as one number: the same share firms up as more '
         'is tried. A count above the number tried, a negative, a boolean or a fraction raises ValueError; '
         'nothing tried gives a sheet with no value and missing says so. These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import SETTINGS, certainty, '
          'count_out_of\n'
          '\n'
          'few, more = certainty(count_out_of(6, 20), 1.0)["certainty"], certainty(count_out_of(60, 200), '
          '1.0)["certainty"]\n'
          'assert SETTINGS["single_measurement_certainty"] < few < more < 1.0\n'
          'no_hits = count_out_of(0, 2)\n'
          'assert no_hits["lower"] == 0.0 and certainty(no_hits, 1.0)["certainty"] == '
          'SETTINGS["single_measurement_certainty"]\n'
          'assert count_out_of(20, 20)["upper"] == 1.0\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/certainty/the_floor_of_one_measurement_and_the_numbers_of_the_reading.py',
               'why 0 out of 2 reads exactly at the floor: a range wider than half the scale reads as sure '
               'as one number, and what that floor is a setting of'),
              ('statistical_tests/lessons/statistical_tests/certainty/how_sure_a_sheet_is.py',
               'the rule that turns the Wilson range into the certainty given here, the same for every test, '
               'so this share can be combined with other measures'))}
