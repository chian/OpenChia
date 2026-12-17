LESSON = {'files': ('task.py',),
 'runs': 'python',
 'says': 'validate_muscle_alignment_parameters(value) accepts a dict with exactly the six keys threads, randseed, '
         'perturb, perm, consiters and refineiters, and gives back a copy of it; any other shape, a missing or extra '
         'key, or a value out of range raises a ValueError whose text begins muscle_alignment_. threads and randseed '
         'are integers of at least 1; perturb, consiters and refineiters are integers of at least 0; all five are at '
         'most 4294967295, the largest unsigned number the program itself takes; a bool is not accepted as an '
         'integer; perm is one of none, abc, acb, bca. No default is filled in: an Episode (or the tool that builds '
         'the request for it) states every setting, so the settings that produced an alignment are always the ones '
         "on record. The upper bound is the program's own limit and takes no choice from an Episode.",
 'shows': 'from function_library.tools.muscle_alignment_driver import validate_muscle_alignment_parameters\n'
          '\n'
          "settings = dict(threads=2, randseed=1, perturb=0, perm='none', consiters=2, refineiters=100)\n"
          'assert validate_muscle_alignment_parameters(settings) == settings\n'
          'try:\n'
          '    validate_muscle_alignment_parameters(dict(settings, threads=0))\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'muscle_alignment_parameter_invalid_threads'",
 'topic': 'Checking the six explicit settings of a multiple-sequence-alignment run before it is spent',
 'use_when': 'a tool runs an external alignment program whose settings must be stated in full by the caller and '
             'checked before any process starts, so that a run cannot differ from what was asked'}
