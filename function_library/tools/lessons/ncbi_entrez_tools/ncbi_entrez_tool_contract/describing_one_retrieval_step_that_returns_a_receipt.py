LESSON = {'topic': 'The description of a retrieval step that fetches one NCBI Entrez response and returns only a receipt',
 'use_when': 'an Episode must retrieve one explicitly chosen record set from a public molecular database so that '
             'later steps analyse it, and the retrieval itself must decide nothing',
 'files': ('task.py',),
 'says': 'ncbi_entrez_tool_contract() gives the registration of the tool: the resource it needs ("api"), a '
         'description, the input schema (a search by literal query, a summary or a fetch of ordered IDs, over the '
         'databases protein, nuccore, gene, taxonomy, assembly, gds, sra and snp, with an explicit native format, '
         'search window and byte limit) and the instructions the Episode that runs it is given. The design is a '
         'step, not a search: it executes the one request it was handed, with no redirects, retries, page traversal '
         'or follow-up request, and keeps the original response bytes with their source record. It returns only a '
         'receipt (acquired, source_ref, data_ref, failure_code) and no answer: an empty successful query is data, '
         'native duplicates and odd numbers stay in the data and are not thresholds, and a revised query is a '
         'separate request chosen by the caller. Use it where retrieval and judgement are kept apart, so that what '
         'was asked and what came back stay inspectable and the choice of the next query stays with the Episode that '
         'knows the situation. For snp only search and summary are offered. The limits on ids and bytes are the '
         "schema's own bounds on one request and take no decision from the Episode.",
 'shows': 'from function_library.tools.ncbi_entrez_tools import ncbi_entrez_tool_contract\n'
          'c = ncbi_entrez_tool_contract()\n'
          "assert c['resources'] == 'api' and 'input_schema' in c and 'instructions' in c",
 'runs': 'python'}
