LESSON = {'topic': 'IQ-TREE parameters: the model is LG and the bootstrap is 1000, and only the thread count and seed are '
          'free',
 'use_when': 'a form or a request that names how a protein tree is to be built must be checked before it is stored '
             'or run, with the method fixed and only the machine setting and the seed open',
 'files': ('task.py',),
 'says': 'validate_iqtree_parameters(value) takes a dict with exactly the fields model, bootstrap_replicates, '
         'threads and seed, raises a ValueError starting iqtree_phylogeny_ when it is not, and gives back a copy. '
         'model must be the string "LG" and bootstrap_replicates must be the integer 1000: the docstring says the '
         'selected model and bootstrap method have no inferred alternatives, so the driver runs this one method and '
         'an input naming another is refused instead of being adjusted. threads and seed must be integers from 1 to '
         "2147483647 (INT_MAX, the largest 32-bit integer); they are the run's settings and nothing else about the "
         'method. A bool or a numeric string does not pass, because the types are tested exactly. Use it where a '
         'result form carries the parameters (the phylogeny context does) so that a stored result always says which '
         'method made it. If a design needs another model or another bootstrap, this driver is not the tool; it does '
         'not take the choice away from a design, it does not make one.',
 'shows': 'from function_library.tools.iqtree_phylogeny_driver import validate_iqtree_parameters\n'
          'ok = {"model": "LG", "bootstrap_replicates": 1000, "threads": 4, "seed": 7}\n'
          'assert validate_iqtree_parameters(ok) == ok\n'
          'for bad in ({**ok, "model": "WAG"}, {**ok, "threads": 0}, {**ok, "seed": True}, {"model": "LG"}):\n'
          '    try:\n'
          '        validate_iqtree_parameters(bad)\n'
          '    except ValueError as error:\n'
          '        assert str(error).startswith("iqtree_phylogeny_")\n'
          '    else:\n'
          '        raise AssertionError(bad)',
 'runs': 'python'}
