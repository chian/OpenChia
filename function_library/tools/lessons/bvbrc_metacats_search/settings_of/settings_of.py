LESSON = {'topic': 'The settings that identify a MetaCATS report: application, p-value and the candidates',
 'use_when': "keeping the identity of an analysis so that the same alignment's groups at the same significance are "
             'recognised as already done',
 'files': ('task.py',),
 'says': "settings_of(products) returns {'application': 'MetaCATS', 'p_value': P_VALUE, 'groups': sorted(products)} "
         "for the product candidates the groups stand for. It is both the settings recorded on the report's data "
         'product and half of the key by which a second identical analysis is found and refused; the candidates are '
         'sorted so that the order they were listed in does not change the key. The p-value is the one fixed value '
         'of the module because the model is given no choice of it: it is a setting of the analysis, not a decision '
         'of an Episode.'}
