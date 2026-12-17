LESSON = {'topic': "The settings a profile scan's results are labelled with",
 'use_when': 'labelling the output of a profile-family scan as a data product so that two scans with the same '
             'program, database and cut-off can be told to be the same',
 'says': "scan_settings(manifest) gives back a closed JSON object: the program ('hmmscan'), the profile database's "
         "name and version from its manifest, and the cut-off option ('--cut_ga'). The CPU count is left out of it "
         'on purpose, because it does not change the result, so a scan run on more CPUs would still carry the same '
         'settings. It reads only the manifest and is used by record_scan_product; a design that scans with another '
         'cut-off or program builds its own settings from the same three facts.',
 'files': ('task.py',)}
