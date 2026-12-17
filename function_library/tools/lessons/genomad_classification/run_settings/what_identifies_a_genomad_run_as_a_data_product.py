LESSON = {'topic': 'run_settings: the closed JSON that says which program and which database made a geNomad table',
 'use_when': 'the tables of a run are labelled as data products and a later reader must tell which program, database '
             'and database version made them',
 'files': ('task.py',),
 'says': "run_settings(manifest, splits) gives {'program': 'genomad', 'database': name, 'database_version': "
         'version}. splits is accepted and not recorded, because the number of splits changes how the database is '
         'searched and not what the search finds. The same value is written into the recorded request and into each '
         'labelled table.'}
