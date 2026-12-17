LESSON = {'topic': 'Using a client someone else installed for a source without copying or editing it: run it as it '
          'is, watch its one HTTP exchange from outside, and keep the whole entity it received instead of '
          'its summary',
 'use_when': 'a vetted client for a public service is installed and its protocol should not be copied or '
             'rewritten, but the evidence must be the real reply with its headers (for example the Link '
             'header that names the next page) and not the compact result the client prints',
 'files': ('task.py',),
 'says': '_skill runs one installed client script (a file of the installed skill, found in the folder the '
         'caller configured as skill_root, or else in the default folder of installed skills under the home '
         'folder, taking the highest version-numbered one) in a separate Python process, sending it a '
         'payload plus a request to save its raw output to a temporary file. UniProt is asked this way, by '
         'uniprot_search and uniprot_record. With capture_headers the process is started through a small '
         "program that patches the HTTP session's request call, writes the status, the final address, every "
         'header (names in lower case) and the request method to one file and the bytes of the reply entity '
         "to another, and then runs the installed script unchanged. The reason is in the code: the client's "
         'compact summary leaves out the Link header, which would make later pages of a search invisible, '
         'and a compact preview is never parsed as the full data. What the snapshot holds is therefore the '
         "entity bytes the client itself received, with the script's path and the response facts in its "
         'transport record; the next-page cursor is read later from the Link header (see the lesson on '
         'uniprot_pagination). A failure keeps what arrived: when the client reports failure but its HTTP '
         'entity was observed, the bytes become the snapshot of the raised error, with '
         "provider_http_<status> for a status of 400 or above, or else the client's own error code or "
         "provider_error, and the client's error and the script path in the diagnostic. A client that times "
         'out (provider_client_timeout) or prints something that is not JSON '
         '(provider_client_invalid_response) is raised the same way, with no snapshot when nothing was '
         'observed. A missing client is a coded refusal (configured_skill_client_missing when skill_root '
         'names a place without it, skill_client_not_installed when none is installed). The code states why '
         'the client is not copied: no copyrighted client is silently copied or imported from another '
         'project, and other sources use their documented public HTTP interfaces directly. Use this where a '
         'source is reached through a client you do not own; where the interface is plain HTTP, send it '
         'directly through the one transport (see the lesson on reading under a limit). The file also holds '
         'a second observer for a byte limit (max_bytes together with capture_headers): it forbids '
         'redirects, reads the entity in blocks written to the file as they come and rewrites the metadata '
         'after each block, so that a client that fails mid-way leaves the bytes it had. No lookup of this '
         'file asks for it; the request of the experimental database acquisition does, for the stores it '
         'reaches through an installed client (8 MiB unless the arguments name another max_bytes). Fixed '
         'numbers: the 90 second timeout is passed to the client as its own timeout and bounds the process; '
         'nothing else is fixed.',
 'shows': 'import tempfile\n'
          'from pathlib import Path\n'
          'from function_library.acquisition.evolutionary_history_evidence_acquisition import '
          'AcquisitionError, PublicClients\n'
          '\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    try:\n'
          '        PublicClients(skill_root=Path(folder)).uniprot_record("P00000")\n'
          '    except AcquisitionError as error:\n'
          '        assert error.code == "configured_skill_client_missing" and error.snapshot is None\n'
          '    else:\n'
          '        raise AssertionError("no client is installed there")',
 'runs': 'python',
 'seen_in': (('acquisition/experimental_activity_evidence_acquisition.py',
              'the same installed-client call, with the observer texts written out on single lines'),
             ('acquisition/gene_context_evidence_acquisition.py', 'the same'),
             ('acquisition/sequence_homology_evidence_acquisition.py', 'the same'),
             ('acquisition/structural_homology_evidence_acquisition.py', 'the same'),
             ('literature/literature_subject_resolution.py',
              'asks uniprot_record and uniprot_search and reads the entity bytes of the snapshot'),
             ('tools/sequence_homology_evidence_tools.py',
              '_uniprot_page: before reading a UniProt snapshot it checks that the recorded request, status '
              'and method are those of the question being answered')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/uniprot_pagination/the_next_page_is_taken_from_the_headers_of_the_page_that_was_kept_and_checked_against_the_question.py',
               'where the kept Link header is read to give the next page of a search'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               'the direct way for a source with a plain HTTP interface: one transport and a bounded read '
               'whose completeness is recorded'))}
