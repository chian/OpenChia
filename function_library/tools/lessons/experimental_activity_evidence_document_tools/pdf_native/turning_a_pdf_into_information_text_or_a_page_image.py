LESSON = {'topic': "pdf_native runs Poppler's pdfinfo, pdftotext or pdftoppm on a PDF in a limited process and records "
          'exactly what was run',
 'use_when': 'the text or a picture of a page of a PDF, or its page count, is needed as evidence, with the software, '
             'version and command kept beside the result',
 'files': ('task.py',),
 'says': "pdf_native(path, operation=, executables=, first_page=, last_page=, page=, layout='reading_order', "
         "dpi=150, job_limits, cancel_event) runs one native program: 'info' (pdfinfo; the page count is added to "
         "the metadata), 'text' (pdftotext for first_page to last_page, UTF-8, unix line ends, layout "
         "'reading_order', 'layout' or any other value meaning raw order) or 'page' (pdftoppm, one page as a PNG at "
         'dpi). Page numbers are one-based physical pages. Before the program does its work it is run once with -v, '
         'so the software version is read and recorded; each command runs through run_local_job under the job limits '
         'and can be cancelled, in a temporary folder removed afterwards. The metadata keeps the command, the '
         'resource (path and hash), the version output, the return code, the times and the selection, and names the '
         'transformation as a derivative of the PDF and not its bytes or coordinates. A program that is not set in '
         "executables, or whose file is missing, raises AcquisitionError('<tool>_not_configured' or "
         "'<tool>_executable_missing') in the phase local_preflight before anything runs; a text range with "
         "first_page after last_page raises ContractError('pdf_page_range_reversed'); a native failure comes back as "
         'a non-zero returncode in the metadata with its stdout and stderr, and is not raised. dpi 150 is only the '
         'default render resolution, and the caller passes the one it needs. This copy takes job_limits as a '
         'required argument and looks the program up as executables[tool], so a tool left out raises KeyError, and '
         'the limits must declare both memory_bytes and scratch_bytes (the policy raises when either is missing).'}
