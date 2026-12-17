LESSON = {'topic': 'PDFs, archives and PMC files: each result is a new source tied to its parent, with the original bytes '
          'kept',
 'use_when': 'an Episode must read a paper that is a PDF or an archive, or choose among the files of an open-access '
             'article, and must be able to point back to the exact bytes each piece of text or image came from',
 'files': ('task.py',),
 'says': 'source.archive.members lists one page of a ZIP or TAR (default limit 50, offset 0, an Episode may ask for '
         'another page size) and records each member with its ordinal, so duplicate names stay distinct; '
         'source.archive.extract extracts one inventoried regular member and never follows a host path or link. '
         'source.pdf.info gives the native information and the physical page count; source.pdf.text extracts one '
         'page or an inclusive range (layout reading_order, layout or raw; the default is reading_order) as a UTF-8 '
         'text derivative whose byte offsets belong to the derivative and not the PDF; source.pdf.page renders one '
         'physical page as a PNG (dpi 150 unless set) and does not itself show an image to a model. Each derivative '
         'is published as a source with its parent source, a material registered as evidence, and a '
         'source_derivative record naming the transformation and the coordinate system, and the result says that no '
         'biological interpretation was performed. A native program that exits non-zero fails the step with its '
         'stdout, stderr and any partial output kept. For PMC, public.pmc.versions lists versions and chooses none '
         '("version_preference: not_assigned": versions differ in manuscript status and can change in place); '
         "public.pmc.files reads the chosen version's listing and its metadata and records each file and each "
         'advertised asset, and a metadata that cannot be read leaves the listed files and is reported as partial; '
         'public.pmc.asset acquires one asset and compares its md5 with the advertised one, keeping the actual bytes '
         'and reporting provenance feedback when they differ. Use page lists and the next_query each result carries '
         'to continue. The 50, 100 and 150 are defaults an Episode can override in its arguments, so none takes a '
         'decision from it.'}
