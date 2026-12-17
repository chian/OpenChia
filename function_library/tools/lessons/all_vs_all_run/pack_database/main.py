LESSON = {'topic': 'Packing the files of a built database into one archive that is the same bytes every time',
 'use_when': 'handing a multi-file product (a search database) from one job to another, or keeping it as one stored '
             'artifact, so that the same content is recognised as the same product',
 'files': ('task.py',),
 'says': 'pack_database(files, store) takes the result files of the build job, keeps those under db/, and writes '
         'them in name order into one TAR with fixed metadata (the PAX format, modification time 0, mode 0644), '
         'returning (the archive bytes, the names packed). Because order and metadata are fixed, the same database '
         'is always the same bytes and so the same stored artifact. The fixed time and mode are only there for that '
         'sameness; no decision of an Episode turns on them. Use it when a later job must receive a whole database '
         'as one input: the driver of the search job unpacks the archive on the resource.'}
