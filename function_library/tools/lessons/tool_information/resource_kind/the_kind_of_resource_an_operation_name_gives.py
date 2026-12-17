LESSON = {'topic': 'The kind of resource an operation name gives: api or local by its prefix, never hpc',
 'use_when': 'an operation is offered with no stated kind of resource and the kind must be read from its name; or a '
             'designer must know that a name alone never says hpc',
 'files': ('task.py',),
 'says': 'resource_kind(name) gives api for a name that starts with public. or api., and local for a name that '
         'starts with one of state., source., result., image., material., library., reads., rna., sequence., '
         'translation., genes., reference., execution., knowledge., episode., process. or homology.; any other name '
         'raises ValueError("scientific_tool_resource_kind_required:" + name). It never gives hpc: an operation that '
         'runs on an HPC resource must carry that kind in its own entry or be offered in the catalog of the hpc '
         'kind, and the catalog builder uses this function only for an entry that states neither. The prefix list is '
         'the set of kinds of operation the example Episodes use; a new family of operations needs its prefix added '
         'here or must state its kind. A table of names, not a decision of an Episode: it only reads a name that was '
         'already chosen.',
 'shows': 'from function_library.tools.tool_information import resource_kind\n'
          "assert resource_kind('public.literature.search') == 'api'\n"
          "assert resource_kind('homology.extract') == 'local'",
 'runs': 'python'}
