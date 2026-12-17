LESSON = {'topic': 'The settings that make the hit metadata a data product',
 'use_when': 'a tool that names the hits of a search from a data service and must record exactly which service, '
             'fields and batching the names came from',
 'files': ('task.py',),
 'says': 'metadata_settings() gives the closed settings of the hit metadata: the data service, its base URL, the '
         'batch size and settling step of the naming, and the fields asked of each of the three collections '
         '(features, protein families, genomes). record_metadata_product stores them with the metadata, so a later '
         'reader can see how the hits were named. The batch size (100) and the settling step (0.01) are set in the '
         'naming tool and say how the data service is asked; no decision of an Episode turns on them.'}
