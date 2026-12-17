LESSON = {'topic': 'The closed form of a retrieval receipt: acquired, the source, the data and a failure code',
 'use_when': 'the result of a one-request retrieval step must be a short record that says whether data was obtained '
             'and where it is, without carrying any analysis',
 'files': ('task.py',),
 'says': 'ncbi_entrez_receipt_schema() gives a JSON schema of an object with exactly four required fields and no '
         'others: acquired (boolean), source_ref (a source reference or null), data_ref (an artifact reference or '
         "null) and failure_code (a string or null). The references are shaped as the registry's own handles, so the "
         'receipt can only point to what the registry holds. Use it as the output form of a step that fetches and '
         'keeps bytes: success is data_ref set and failure_code null; failure is data_ref null with the failure '
         'code, and source_ref may still be set when a response was actually captured, so that the captured prefix '
         'can be read to see why it failed.',
 'shows': 'from function_library.tools.ncbi_entrez_tools import ncbi_entrez_receipt_schema\n'
          's = ncbi_entrez_receipt_schema()\n'
          "assert sorted(s['required']) == ['acquired', 'data_ref', 'failure_code', 'source_ref'] and "
          "s['additionalProperties'] is False",
 'runs': 'python'}
