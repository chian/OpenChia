LESSON = {'topic': 'Decoding the bytes of binary profile-model files into records that keep every native field',
 'use_when': 'a supplied binary file of profile models (several models back to back, either byte order) must be '
             'read into records without converting or completing anything, so that a later calculation can check '
             'each number against its own bytes',
 'files': ('task.py',),
 'says': 'decode_hmmer3_binary(content, occurrence=...) reads the bytes of a binary profile-model file in the '
         'original revisions a to f and gives back {"records", "issues", "population"}. Each model becomes a record '
         'with its headers, alphabet, match, insert and transition cells, annotations, cutoffs and calibration, and '
         'a list of native fields, each with its byte span, raw hex, value and state, so every value can be '
         're-checked against the bytes it came from. It converts nothing, makes up no consensus and expands no '
         'older calibration: the scientific calculations belong to the shared calculator. Use it through the '
         'model reader, which checks the occurrence, size and digest first and sends the file here when its first '
         'bytes are not the older format\'s magic; called directly it checks none of that, and needs an occurrence '
         'with an occurrence_id and an artifact_ref. The first model fixes the revision and byte order, and a later '
         'model in another layout stops the stream with an issue. The format\'s own constants (the magic numbers, '
         'four-byte fields, the known flag bits, the alphabet codes) are the format and no decision of an Episode. '
         'Nothing is allocated from the declared length: only bytes actually met create rows and cells, so a '
         'damaged length cannot make it build something huge.',
 'shows': 'from function_library.tools.hmmer_model_binary import decode_hmmer3_binary\n'
          'r = decode_hmmer3_binary(b"", occurrence={"occurrence_id": "o1", "artifact_ref": "a1"})\n'
          'assert r["records"] == [] and r["population"]["state"] == "decoded"\n'
          'r = decode_hmmer3_binary(b"\\x01\\x02\\x03\\x04", occurrence={"occurrence_id": "o1", "artifact_ref": "a1"})\n'
          'assert r["population"]["state"] == "unsupported" and r["issues"][0]["code"] == "binary_layout_unsupported"',
 'runs': 'python'}
