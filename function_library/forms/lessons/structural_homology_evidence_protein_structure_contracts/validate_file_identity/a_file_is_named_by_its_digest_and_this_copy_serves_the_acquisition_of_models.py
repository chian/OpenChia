LESSON = {'topic': 'A retained file is named by its digest, length and format, and the reference to it must be its '
          'digest; this copy of the contracts is the one the acquisitions of structure files bind',
 'use_when': 'a file is fetched from a public source and kept as it came, and everything later (a parse, a '
             'selection, a result) must be able to say exactly which bytes it was made from, and a reference '
             'that does not match its bytes must be refused',
 'files': ('messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'A FileIdentity has four fields: artifact_ref, sha256, byte_length and format. '
         "validate_file_identity refuses it unless the format is one of the form's closed list (structure "
         'text of the PDB or mmCIF kind, an ascii protein sequence, a residue map, metadata, a native '
         'alignment result, a grading artifact, a comparison sheet, components, a projection table, a native '
         'bundle or run plan, plain text), the digest is 64 lowercase hex digits, the length is a '
         "non-negative integer, and artifact_ref is exactly 'artifact_' followed by the digest "
         '(input_digest_mismatch otherwise). A reference to a file is therefore its content address, and '
         'every record of the comparison names its files by this identity, never by a path.\n'
         'What this copy is for. The code of this file and of its twin in the evolutionary-history family is '
         "the same; only the sibling modules they import differ (the family's own execution contracts for "
         "the canonical form and digest, and the family's own pairwise grader for rebuilding an alignment "
         'sheet). This copy is the one that the acquisition of structure files binds: the acquisition of an '
         'RCSB entry file and of an AlphaFold model file each build the identity from the bytes they hold '
         '(the digest of the content, its length, the requested format), check with this function that it is '
         'a valid identity, and check that the reference they were given is the digest of the content they '
         "hold; the result validators check again that the identity's format is the requested format and its "
         'length is the number of bytes retained. The twin is the one the readers, the local execution '
         'contracts and the report boundary of the evolutionary-history family bind. For the lessons on what '
         'the contracts are and how they are built, see the lessons of the twin; they hold for this copy as '
         'written.',
 'shows': 'from function_library.forms.structural_homology_evidence_protein_structure_contracts import '
          'validate_file_identity\n'
          'import hashlib\n'
          "content = b'ATOM      1  CA  ALA A   1       0.000   0.000   0.000  1.00  0.00           C\\n'\n"
          'digest = hashlib.sha256(content).hexdigest()\n'
          "file = {'artifact_ref': 'artifact_' + digest, 'sha256': digest, 'byte_length': len(content), "
          "'format': 'pdb_3x_text'}\n"
          'print(validate_file_identity(file) == file)\n'
          "file['artifact_ref'] = 'artifact_' + 'f' * 64\n"
          'try:\n'
          '    validate_file_identity(file)\n'
          'except ValueError as error:\n'
          '    print(error)\n',
 'runs': 'python',
 'seen_in': (('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'the same code; its _check_snapshot imports the evolutionary-history pairwise grader where '
              'this copy imports the structural-homology one, and canonical and digest come from the '
              'evolutionary-history execution contracts'),
             ('acquisition/rcsb_acquisition.py',
              'rcsb_file_result builds the identity of the retained file and validates it; '
              'validate_rcsb_file_result validates it again and compares format and length with the request '
              'and the response'),
             ('acquisition/alphafold_acquisition.py',
              'alphafold_file_result builds and validates the identity in the same way; '
              'validate_alphafold_file_result validates it again')),
 'leads_to': (('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               'what the contracts are and how they are built'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/validate_parsed_structure/what_is_read_from_a_file_keeps_its_place_in_the_file_and_a_rewrite_keeps_the_original_beside_it.py',
               'what is made of the file once its identity is fixed'),
              ('acquisition/lessons/alphafold_acquisition/resolve_alphafold_file_selection/ask_only_for_what_a_kept_reply_advertised_and_keep_a_fetched_file_by_its_bytes_unread.py',
               'where this copy is used: a fetched structure file kept by its reference, digest, length and '
               'format without being opened, and an AlphaFold file tied to the reply that advertised it'))}
