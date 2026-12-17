LESSON = {'topic': 'Bounded previews and default page sizes: each tool returns a page and keeps the whole result as records',
 'use_when': 'an Episode runs a tool that can return many rows (reads, alignments, sites, archive members, pages of '
             'records) and must be shown a short answer while the full one stays reachable',
 'files': ('task.py',),
 'says': 'Tools that act on many things at once (reads.align, reads.inspect, sequence.sites and the like) return a '
         'preview of the first 12 rows with count, preview_limit and more_records_available_through_state_query; '
         'every row is already published as a record, so the Episode reads the rest with state.query. Defaults for pages '
         'are state.query 100 records, public.search.jobs 100, source.archive.members 50, library.read 12000 symbols, a '
         'BLAST hit list 50, a PDF page rendered at 150 dpi; result.blast.hsp reads at most 4096 alignment columns '
         'a call and public.uniprot.search at most 500 rows a page. Results of paged tools carry the next offset or '
         'next_query for the following page. Each of these is a page size or a default the Episode can override in '
         'its arguments, or a limit of the thing read, and the whole result is kept: none takes a decision from the '
         'Episode.'}
