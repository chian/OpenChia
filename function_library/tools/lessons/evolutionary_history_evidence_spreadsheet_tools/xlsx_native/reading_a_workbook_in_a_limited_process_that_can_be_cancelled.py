LESSON = {'topic': 'xlsx_native reads a workbook in a separate, limited, cancellable process and gives back the JSON '
          'as a document output',
 'use_when': 'a workbook comes from outside and may be large or malformed, so reading it must be held to a '
             'memory and scratch limit and be stoppable',
 'files': ('task.py',),
 'says': 'xlsx_native(path, operation=, arguments=, job_limits=, cancel_event=None, statistics=None) writes '
         'the request to a temporary folder, runs read_workbook in a separate Python process through '
         'run_local_job under a LocalJobPolicy made from job_limits (memory_bytes and scratch_bytes), and '
         "reads the process's JSON answer back. It gives back a DocumentOutput whose content is that JSON "
         "(media type application/json), and whose metadata names the operation ('xlsx_sheets' or "
         "'xlsx_rows'), the selection asked for, the job limits and the local job's record, and says "
         'biological_interpretation was not performed: it reads, it interprets nothing. When the process '
         "fails it raises AcquisitionError with the process's own code (xlsx_source_or_selection_invalid "
         'when the file, the selection or the XML is bad, or xlsx_native_output_unavailable when it left no '
         'answer), the phase native_execution, and the return code, the exception type and the detail. The '
         "limits are the caller's to declare; the function fixes no number of its own, and the temporary "
         'folder is removed when it returns.',
 'seen_in': ('tools/sequence_homology_evidence_spreadsheet_tools.py',)}
