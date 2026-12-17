LESSON = {'topic': 'Constructor settings: the local programs, the job limits and the polling spacing the registry runs with',
 'use_when': 'building the settings of an Episode that runs native alignments, read mapping, PDF reading or BLAST '
             'through the registry, on a machine where some programs may be missing and the resources are limited',
 'files': ('task.py',),
 'says': 'minimap2_executable, minimap2_cpu and the required minimap2_cache_dir set the read mapper; pdfinfo_, pdftotext_ '
         'and pdftoppm_executable set the three Poppler programs, each a path or None, and a tool whose program is not '
         'set comes back "unavailable" while every other tool works. job_limits sets the local job policy, memory_bytes '
         'and scratch_bytes (any other key is refused as unknown_local_job_setting); native alignments, mapping, PDF and '
         'workbook reads all run as bounded local jobs under it, outside any open store transaction (they refuse '
         'otherwise), in scratch directories removed when the call ends. The limits are owned by the caller: '
         'an Episode cannot change them from the arguments of a tool, and the catalog shows each local tool with its '
         'limits and program so a commissioning Episode can see which tools are local. provider_poll_interval_seconds '
         '(5) is how often a remote search is polled while it is waited for: it trades load on the provider against how '
         'soon a result is seen. native_statistics (the library\'s OrdinaryExecutionStatistics, a record of earlier timings; any other type raises TypeError) turns on execution.estimate '
         'and timing statistics in the catalog; local_resources and knowledge_library_directory are recorded in '
         'resource_binding() for the run. These are settings of the machine and the willingness to wait or spend, set '
         'where the registry is built, so no number takes a decision from an Episode.'}
