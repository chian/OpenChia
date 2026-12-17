LESSON = {'topic': 'The closed record of how a scan was made, kept on its data products',
 'use_when': 'the table and report of a family scan are kept as data products and a later reader must know which '
             'program, database, cut-off and database size they came from',
 'files': ('task.py',),
 'says': 'scan_settings(manifest, length) gives {program, database name, database version, cutoff, mode, '
         "z_megabases}: the program's name, the manifest's name and version, the cut-off option and the two mode "
         'options of the command, and the database size used for this query. It is recorded on both products of one '
         "scan (the table and the program's report), so what they are can be read without the command. It reads the "
         'same option list as job_argv, so the record and the command cannot disagree.'}
