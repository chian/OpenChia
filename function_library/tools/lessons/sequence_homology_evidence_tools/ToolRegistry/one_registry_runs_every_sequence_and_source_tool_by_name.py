LESSON = {'topic': 'ToolRegistry: one registry that runs the sequence, read-mapping, source, document and public-database '
          'tools by name over the run store',
 'use_when': 'an Episode that investigates sequences must run a tool its commission selected (an alignment, a read '
             'mapping, a BLAST search, a PDF or archive read, a public database lookup) as one step of a go, with the '
             'result kept as records in the store and the outcome told back',
 'files': ('task.py',),
 'says': 'ToolRegistry(store, ..., minimap2_cache_dir=) is built where the step runs, over the run\'s one store, '
         "with the keyword settings of the Episode (the sequence homology Episode builds it from its 'tool_registry' "
         'setting). catalog(scope) gives, for each tool name, a description and an input schema; execute_async(name, '
         'args, scope=, operation_key=, permitted_record_refs=) checks the arguments against that schema, runs the '
         'one tool, and gives back one outcome record (status, operation_ref, record_refs, result, feedback). A tool '
         'is one call, never a loop that chooses its own steps: it reads or fetches or computes once and publishes '
         'sources, observations, references and derivatives as records. The Episode\'s model picks the tool and its '
         'arguments; the registry assigns nothing to the target itself, and the descriptions say what each call does '
         'not do (no organism, orthology or function is assigned by an alignment or a search; a source is evidence, not '
         'an annotation). execute is the same call for code that is not inside a running event loop and raises when '
         'one is running. Use a registry when many tools share one store and one outcome form; a single-purpose '
         'tool that no other tool shares is simpler as its own function.'}
