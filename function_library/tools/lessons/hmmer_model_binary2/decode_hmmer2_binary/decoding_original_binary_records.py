LESSON = {'topic': 'Decoding the original binary models of the older format as source data, not as a converted model',
 'use_when': 'a binary file of models of the older (version 2.0) format must be read so that its source slots '
             '(special transitions, null models, begin and end probabilities, calibration) stay as the source gave '
             'them',
 'files': ('task.py',),
 'says': 'decode_hmmer2_binary(content, occurrence=...) reads records that start with the older format\'s magic, '
         'in either byte order, and gives back {"records", "issues", "population"} like the newer binary decoder. '
         'The probabilities of the match, insert and transition rows go in the common fields, and the slots only '
         'the older format has (the eight special transitions, the null transition and null emissions, the begin '
         'transition, the begin and end probability of each position, the legacy checksum, the extreme-value '
         'calibration) are kept in the record\'s legacy part; nothing is converted to the newer model. The '
         'source\'s index-zero entry, exit and map slots are unused bytes, kept as such and never turned into '
         'observations or zeros. The format\'s code 2 is read as the four symbols ACGT and called "DNA": that '
         'names the symbols represented, and says nothing of whether the source was DNA or RNA. The magic does '
         'not establish who wrote the file or its byte layout beyond four-byte integers and binary32 floats. '
         'A magic that differs from the first record\'s order or is absent stops the stream with an issue '
         '(binary_stream_layout_changed after a record, binary_layout_unsupported before any); this decoder has '
         'no "unsupported" state, so its population is "decoded", "partial" or "invalid". Reach it through the '
         'model reader, which picks it when the file begins with this magic and checks the occurrence first.',
 'shows': 'from function_library.tools.hmmer_model_binary2 import decode_hmmer2_binary\n'
          'r = decode_hmmer2_binary(b"", occurrence={"occurrence_id": "o1", "artifact_ref": "a1"})\n'
          'assert r["records"] == [] and r["population"]["state"] == "decoded"\n'
          'r = decode_hmmer2_binary(b"abcd", occurrence={"occurrence_id": "o1", "artifact_ref": "a1"})\n'
          'assert r["population"]["state"] == "invalid" and r["issues"][0]["code"] == "binary_layout_unsupported"',
 'runs': 'python'}
