LESSON = {'topic': 'The catalog of the registry by kind of work: what each group of tools reads, computes or fetches',
 'use_when': 'choosing which of these tools an Episode should be offered, or telling its model which one answers a '
             'question about sequences, reads, papers or public records',
 'files': ('task.py',),
 'says': 'Records and sources: state.query pages the typed records (by kind, or exact refs alone, which cannot be mixed '
         'with page selectors); source.read reads a UTF-8 byte window of a source (original, text, stdout or stderr, '
         'with no fallback from one to another); source.locate finds an exact quote; source.sequence.scan and '
         '.references and result.blast.hsp read a received source or a retained BLAST hit. Sequences: sequence.inspect '
         '(composition), sequence.view and sequence.translate (a view or translation under a code, interval and '
         'orientation the caller chooses), translation.codes, sequence.align (two registered sequences, local or '
         'global), sequence.sites (chosen positions of a retained alignment or placement). Reads and libraries: '
         'library.members, library.select and library.read page and freeze original reads; reads.inspect and '
         'reads.align work on exactly the chosen reads, and reads.map maps a chosen read selection onto chosen '
         'reference sequences with the native mapper and keeps every reported placement; no result threshold or '
         'consensus is applied. Materials: material.from_source, parse, annotations, members, member, header, read and '
         'errors. Documents: source.archive.members and .extract, source.xlsx.sheets and .rows, source.pdf.info, .text '
         'and .page, image.view. Public: pmc versions, files and asset; uniprot search and record; ncbi search, '
         'sequence and entrez; taxonomy; literature search, read and sequence_identity; the experimental-database '
         'tools; and public.blast.search and .collect, which submit a search, wait for it and read the native result '
         'as one action, or resume an existing job without resubmitting. execution.estimate appears only when '
         'timing statistics are configured. The descriptions say what a tool does not do: nothing is classified as to its biology, no taxon is given to the target, and a mapping that reports no placement means no placement under that recorded search, not absence in the organism.'}
