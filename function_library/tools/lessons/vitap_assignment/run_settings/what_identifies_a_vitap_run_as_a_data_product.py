LESSON = {'topic': 'run_settings: the closed JSON that says which program and which database made a VITAP table',
 'use_when': 'the tables of a run are labelled as data products and a later reader must tell which program, database '
             'and database version made them',
 'files': ('task.py',),
 'says': "run_settings(manifest) gives {'program': 'VITAP', 'database': name, 'database_version': version} from the "
         "database's manifest. The same value is written into the recorded request and into each labelled table."}
