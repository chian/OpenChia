LESSON = {'topic': 'Decoding the original text models of the older format, keeping their integer scores as source data',
 'use_when': 'a text file of models of the older (version 2.0) format must be read so that its integer scores, '
             'null models and special transitions stay as written and nothing is converted to the newer model',
 'files': ('task.py',),
 'says': 'decode_hmmer2_ascii(content, occurrence=...) reads text models that begin with the signature HMMER2.0 '
         'and gives back {"records", "issues", "population"}. Each model keeps its headers in order, with line '
         'numbers, its match, insert and transition rows, and in a legacy part the null emissions, special '
         'transitions, null transitions, begin transitions, entry and exit scores, checksum and extreme-value '
         'calibration. Scores are kept as the integer tokens of the source with the probability each stands for '
         'worked out by a shared function; the conversion into the newer model, and any scientific calculation, is '
         'left to the shared calculators. A model ends at "//" or at the next signature line, so an interrupted '
         'model is kept as unterminated and the next one still reads. Another HMMER signature gives an issue '
         'revision_unsupported, and any other first word signature_invalid; an unreadable cell or token is an '
         'issue and the cell is kept. Reach it through the model reader, which validates the occurrence first.',
 'shows': 'from function_library.tools.hmmer_model_legacy import decode_hmmer2_ascii\n'
          'o = {"occurrence_id": "o1", "artifact_ref": "a1"}\n'
          'assert decode_hmmer2_ascii(b"", occurrence=o)["population"]["state"] == "decoded"\n'
          'r = decode_hmmer2_ascii(b"HMMER9.0\\n", occurrence=o)\n'
          'assert r["population"]["state"] == "unsupported" and r["issues"][0]["code"] == "revision_unsupported"',
 'runs': 'python'}
