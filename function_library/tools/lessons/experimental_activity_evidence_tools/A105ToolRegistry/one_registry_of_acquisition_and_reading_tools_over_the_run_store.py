LESSON = {'topic': "A registry of source-reading, document, literature and database tools over the run's one store, run by "
          'name',
 'use_when': 'an Episode that gathers experimental evidence must read held records, read the bytes of sources it '
             'received, open PDFs and archives, or acquire public literature, sequence and assay records, each as '
             'one step of a go with its outcome kept in the store',
 'files': ('task.py',),
 'says': 'A105ToolRegistry(store, pdfinfo_executable=, pdftotext_executable=, pdftoppm_executable=, job_limits=) is '
         "built per Episode over the run's one shared store; its catalog() gives, for each tool name, a description "
         'and an input schema (the three PDF tools also carry the program they run and the local job limits), and '
         'execute_async(name, args, scope=, operation_key=, permitted_record_refs=) runs one tool and gives back one '
         'outcome record: status, operation_ref, record_refs, result, feedback. A tool is one step of a go: it is a '
         'single call that reads or fetches and publishes what it got as records (sources, materials, derivatives, '
         'references), never a loop that chooses its own steps. The tools are the store and source reads '
         '(state.query, source.read, source.locate, source.sequence.references, source.experimental.records), '
         'documents (source.archive.members and .extract, source.pdf.info, .text and .page), public acquisition '
         '(public.pmc.versions, .files and .asset; public.ncbi.search and .sequence; public.taxonomy; '
         'public.literature.search, .read and .sequence_identity) and every experimental-database operation. An '
         'Episode offers its model the subset its role needs, and runs the rest by name through this registry; an '
         'Episode that only reads records it already holds offers state.query alone. The tool descriptions say what '
         'the call does not do: a source is evidence and is never assigned to the target, a taxon retrieved is not a '
         'taxon given to the target, a PDF text is extracted with no OCR and no interpretation.'}
