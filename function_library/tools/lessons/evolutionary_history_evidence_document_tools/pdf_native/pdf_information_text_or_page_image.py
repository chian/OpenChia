LESSON = {'topic': 'Running poppler on a PDF for its information, a range of its text, or one page as an image',
 'use_when': 'an Episode needs a PDF source as text or as a rendered page, with the exact software, command and '
             'limits recorded, and no interpretation of the document',
 'files': ('task.py',),
 'says': 'pdf_native(path, *, operation, executables, first_page, last_page, page, layout, dpi, job_limits, '
         'cancel_event) runs one of pdfinfo ("info"), pdftotext ("text", pages first_page to last_page, one-based '
         'physical pages, layout reading_order, "layout" or raw) or pdftoppm ("page", one page as PNG at dpi, '
         'default 150), the executable being the one named for that tool in executables. It first runs the tool with '
         '-v to record its version, then the work, each as a local job under the limits of job_limits, in a '
         'temporary directory removed afterwards. It raises AcquisitionError when the tool is not configured or its '
         'file is missing, and ContractError when the text range is reversed. The result is a DocumentOutput whose '
         'content is the text (text/plain) or the PNG, with metadata recording the software, version, executable '
         'hash, command, limits, return code, times and what the output is not ("not PDF byte coordinates", "not an '
         'interpretation"); info also gives page_count. The first_page and last_page must be given for "text" and '
         'page for "page". A nonzero return code is recorded in the metadata and not raised.'}
