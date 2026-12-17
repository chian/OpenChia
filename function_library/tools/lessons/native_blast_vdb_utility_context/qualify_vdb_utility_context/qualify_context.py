LESSON = {'topic': 'Building the context of a sequence-archive job from a capture and a request, supplying claims '
          'without authenticating them',
 'use_when': 'an Episode needs the context that later steps read (database bindings, operation inputs, and '
             'the claims about datasets, entries, members, samples and dependencies, each with where it came '
             'from), and the bytes of the retained documents are not at hand',
 'files': ('task.py',),
 'says': 'qualify_vdb_utility_context(capture, base_context=) validates the request, then adds to a copy of '
         'the base context one database binding per database (the first becomes database_binding and the '
         'rest dependency_database_bindings; the molecule is protein for a protein sequence database and dna '
         'for a nucleotide one or a sequence archive, unknown otherwise; the inventory is complete only when '
         "the manifest says so and every expected file was captured), the operation's input occurrences, and "
         "a vdb_context holding the request's claims with each claim's source replaced by the source "
         'reference and pointer it came from. It validates the result and returns it. It is pure: it reads '
         'no document and no file, so what it gives are claims, not authentication; '
         'authenticate_vdb_utility_context is what reads the original bytes and shows the claims true. It '
         'raises ContractError (input_population_unavailable) when an input the operation names, or a '
         "selected list, is not among the capture's occurrences."}
