LESSON = {'topic': 'Declaring the Poppler programs and the local job limits the PDF tools run with',
 'use_when': 'building the settings of an Episode that reads PDFs, where the machine may lack some of the programs '
             'and the Episode must still run and be told which tool is missing',
 'files': ('task.py',),
 'says': 'The constructor takes the three Poppler programs (pdfinfo, pdftotext, pdftoppm) each as a path or None, '
         'and job_limits, the settings of the local native job policy. None declares that program not installed: '
         'that one tool comes back "unavailable" while every other tool of the registry works. The catalog lists '
         'each PDF tool with the program that it runs and the job limits, so a commissioning parent can see which '
         'tools are local programs and which only call a provider (the freeze step marks a tool "local" when its '
         'catalog entry carries a configuration, otherwise "api"). The job limits are a setting of the machine and '
         'the willingness to wait, set per case where the registry is built, never a decision of the Episode. The '
         'registry runs the native program as a cancellable local job, outside any open store transaction (it '
         'refuses with native_document_work_requires_no_active_store_transaction), and reads the source from a file '
         'it copies into a scratch directory that is removed when the call ends.'}
