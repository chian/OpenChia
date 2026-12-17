LESSON = {'topic': 'Keeping the original response first and returning a receipt that says only whether it was fully and truly '
          'retrieved',
 'use_when': 'a retrieved response must be stored as it came, and the step must say whether the retrieval succeeded '
             'without judging whether the content is useful, enough or interesting',
 'files': ('task.py',),
 'says': 'publish_ncbi_entrez_request(registry, arguments, snapshot) first stores the actual response as a source in '
         'the registry, whatever it holds, and only then reads it against the request to give a receipt and the list '
         'of references the step delivers. The source is always delivered; the data file is delivered, and data_ref '
         'set, only when no failure was found, as an explicit delivery rather than something reachable through the '
         'source. The failures it names concern retrieval and identity alone: HTTP status unknown or not 2xx; a '
         'range response that was not asked for; an incomplete or inconsistent capture; a native error response; a '
         'body that cannot be read in the requested format; a response whose top container is not the one the '
         'database and operation call for (esearchresult or result in JSON; Entrezgene-Set, TaxaSet or '
         'EXPERIMENT_PACKAGE_SET in XML); for sra and snp, identifiers that are missing or conflict with the ones '
         'requested. A response that is empty, duplicated or partly qualified is not a failure: it is data. A '
         'snapshot that is not bytes gives the receipt ncbi_entrez_snapshot_conflict with no source. Use this split '
         'wherever an Episode could otherwise be told "retrieval worked" when the content merely looked plausible; '
         'the content is read by later steps. It needs a registry, so it is not shown here.'}
