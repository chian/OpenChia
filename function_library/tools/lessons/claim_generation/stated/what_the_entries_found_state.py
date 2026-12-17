LESSON = {'topic': 'Reading what protein database entries state, each kind of statement once',
 'use_when': 'giving a model or an evidence head the database statements about a protein (functions, subunit '
             'statements, catalytic activities, cofactors, interaction partners, complexes) as plain data',
 'files': ('task.py',),
 'says': 'stated(rows) takes UniProt entries as the search returns them and gives back a dict: entries_found, names '
         '(gene and protein names), functions, subunit_statements, catalytic_activities (reaction with its EC number '
         'when given), cofactors, interaction_partners (by gene name, never the entry itself) and complexes '
         '(ComplexPortal references). Each kind of statement appears once, in the order first met. It reads and '
         'interprets nothing, so what a model does with it is its own decision. Use it on the entries of_annotation '
         'kept.',
 'shows': 'from function_library.tools.claim_generation import stated\n'
          '\n'
          "rows = [{'primaryAccession': 'P1', 'genes': [{'geneName': {'value': 'parB'}}],\n"
          "         'comments': [{'commentType': 'FUNCTION', 'texts': [{'value': 'Binds DNA.'}]},\n"
          "                      {'commentType': 'COFACTOR', 'cofactors': [{'name': 'Mg(2+)'}]}]}]\n"
          'found = stated(rows)\n'
          "assert found['entries_found'] == 1 and found['names'] == ['parB']\n"
          "assert found['functions'] == ['Binds DNA.'] and found['cofactors'] == [{'name': 'Mg(2+)'}]",
 'runs': 'python'}
