LESSON = {'files': ('task.py',),
 'runs': 'python',
 'says': 'A job that runs one command to prepare material for later searches (convert or inspect an '
         'identifier list, make a subset alias or an aggregate of databases or of volumes, build a search '
         'index or list its filters, build a profile database) is a closed request in which the operation, '
         'already chosen, is the one account of what the command does. Everything else in the job is derived '
         'from it and must equal the derivation: the inputs, the databases, the outputs, the list files to '
         'be rewritten and the databases to be copied into the attempt. The command line is then compiled by '
         'code from the closed fields, for exactly the paths the job implies, and the sealed record of the '
         'run must tell the job again, receipt by receipt and file by file. What the filler of the job adds '
         "of its own is the real files each key is bound to (path, size and digest, and a database's "
         'manifest and paths), the executable, the environment, and where each staged file and each output '
         'stream is kept (relative paths); a disagreement anywhere raises a code that names it '
         "('native_blast_utility_<code>'), and nothing is read, found or repaired. The module says so of "
         'itself: no file reads, processes, discovery, scoring or input repair; the supplied list reader '
         'owns list syntax, these functions own the exact selected joins.\n'
         '\n'
         'The path through the file, by function.\n'
         '\n'
         '1. The job (validate_preparation_job). The shape is closed and the operation is one of the nine '
         "preparation program and mode pairs. The inputs are exactly the operation's input occurrences in "
         'its order, each key once, and a role takes only its formats; each mode then requires the role and '
         'format of what it uses (an identifier list to inspect is the binary seqid list while one to '
         'convert is text; a subset alias takes the format its restriction states; a profile database takes '
         "a text profile list, one profile input per entry in the operation's format, and a text taxonomy "
         'map when one is named). The databases are exactly those the operation names: its own database key, '
         'the databases of its volume entries and of the entries of each list it aggregates (a list of '
         'ordinary databases may name only ordinary ones, a list of the other kind only that kind, and each '
         "entry's path index lies inside that database's paths); an ordinary database is a sequence database "
         "of the operation's molecule. The names the attempt sets for itself (temporary and cache places, "
         'PYTHONPATH, PYTHONHOME, PYTHONDONTWRITEBYTECODE) cannot be set by the job.\n'
         '\n'
         '2. What is staged (_lists and the materialization check). Which lists are rewritten is fixed by '
         'the mode: for an aggregate of databases, each of its two lists that is given as a file (a list '
         'given inline goes onto the command line and has no file); for a profile database, its profile '
         'list. Each entry (ordinal, line, place on the line, original name, and what it must point to: an '
         "input, or one path of a database) is derived from the operation, and the job's list files must "
         'equal that derivation exactly; the job adds only the relative path each rewritten list is kept at. '
         'A database is copied in exactly two modes, an aggregate of volumes (each database a volume entry '
         'names) and a search index that is not the old style (its source database), and in no other. A copy '
         "carries the whole closure its manifest lists, each source once, its native paths in the database's "
         'order, and each file keeps the part of its name after its source prefix under a new prefix, so the '
         'database moves as one; no two staged files lie on or inside each other. A database whose files '
         "include an alias file (.nal, .pal, .nvl, .pvl) is refused: the code's own comment says there is no "
         'contract for relocating the names inside an alias file. For volumes, each copy is named at the '
         "output prefix, a dot and the volume's ordinal in two digits (see step 3).\n"
         '\n'
         '3. Outputs against everything read. The outputs are exactly what the mode makes (none beyond the '
         'two streams for inspecting a list or listing filters; the identifier list at the output path for a '
         'conversion; a statistics file only when asked for and the index family for an index; one database '
         'family at the output prefix for every other mode), and no output lies on or inside another. Three '
         'rules together keep the command from writing over what it reads, each guarding a different place: '
         "the job's check refuses an output on or inside a rewritten list or a copied file; the compile "
         'refuses an output at the executable, an original input or an original database file, or a family '
         "whose prefix one of those begins with; and 'inputs', 'tmp', 'cache', 'bundle.json' and "
         "'owner.json' are first parts no destination may take, and no part of one may begin with a dot, so "
         'the staged inputs are out of reach. The one overlap allowed is an output family at the prefix the '
         "copies were moved under: the volume aggregate's family, and the new-style index family, whose "
         "population says it sits among a copied database's files and names that database. This is what the "
         'code shows of why those two modes copy: in both, the files the command reads and the files it '
         'writes share names. For volumes, the command is given no volume path, only the output prefix and '
         'how many volumes there are (-num_volumes), and the copy of each volume must sit at that prefix, a '
         'dot and its two-digit ordinal; for the new-style index, the index family is declared at the '
         'prefixes of the copied database itself. Every output of the job lies inside the attempt, so the '
         'database whose names the outputs share is copied there too.\n'
         '\n'
         '4. The paths (preparation_path_maps). Computed from the job and the attempt directory alone: each '
         'input staged under the attempt at a name made from its key, each database left where it is unless '
         "the job copies it, a copied database at its copies' paths, and a rewritten list in place of its "
         "input's staged path.\n"
         '\n'
         '5. The bytes (realize_blast_utility_materializations, realize_selected_list). The caller supplies '
         'the bytes of every list the job rewrites; this code reads no file. The bytes must be the declared '
         "original by size and digest. They are read with the shared list reader under the job's grammar, "
         'which must find no failure and exactly as many entries as the job selected, each equal in ordinal, '
         'line, place and text; so a list holding an entry the operation did not select is refused. Each '
         "entry's new name is its target's path from step 4 (a name with white space is refused; the reader "
         'says a profile list is split on spaces and tabs); the new bytes are the original cut at each '
         "entry's first and last byte with the new name put in the gap, so spacing, blank lines and line "
         'ends stay as they were. The result is the path maps, the rewritten bytes by relative path, and a '
         'plan of receipts: an input copy for every input, a database copy for every copied file, each with '
         'the identity expected and the staged and final measurements left empty, then a list rewrite for '
         "each list holding the original's digest, the result's digest and size, the grammar and each entry "
         'with its original and realized name.\n'
         '\n'
         "6. The command (compile_preparation_job). The caller's two path maps must be exactly the ones the "
         "job implies (selected_realized_path_conflict): with output directory '.', the job's own paths, "
         'which is how the saved request is compiled, so its command names the original list; with an '
         'attempt directory, the maps of step 4, so the command that runs names the rewritten list and the '
         'copies. In the standard family of utilities the caller may give any absolute paths for the keys; '
         "here there is none: with an attempt directory the maps are the very ones the rewritten list's "
         'names were made from (preparation_path_maps), so the command and the list name the same files. '
         "Each mode has its program's form; a parameter left unset gets no flag, so the program's own "
         'default holds; booleans are written true or false; an inline list of databases is one argument '
         'joined by spaces, each name without white space; an argument holding a NUL is refused. The command '
         'is a list of arguments, not a shell string.\n'
         '\n'
         '7. The record (validate_preparation_bundle_tail, with output_member_kind, '
         'validate_materialization_failure and copied_relative_paths), run last by the sealed-record check '
         'of every family. The receipts are recomputed with the same functions that made the plan in step 5 '
         "and must be that plan with measurements: the input copies in the job's order with the measurements "
         "of the record's own input rows; then the database copies in the plan's order, each staged as "
         "expected unless the run never started and a failure for that file says why, and with a 'changed' "
         "failure exactly when staged and final differ; then the list rewrites in the job's order, whose "
         'names must be the realized ones recomputed from the maps. A list rewrite may be missing only when '
         'the run never started and a failure says its binding was invalid; once the run started, no failure '
         'of this stage may stand but a file changed afterwards. A failure of this stage must name a list or '
         "a copied file the job selected. The rewritten list's own digest and size cannot be recomputed "
         'here, since no bytes are held; the captured record reads them back as the measurement of the '
         "rewritten list. The outputs are the declared files in the job's order, then the members of each "
         'family in path order, each with the role and format its suffix and program give '
         '(output_member_kind: alias and metadata suffixes, the index and profile suffixes of their own '
         'programs, identifier list suffixes, then a database file in binary only for the known writer '
         "components and of format 'unknown' for any other suffix; for the index program every suffix it "
         "does not know is an index file of format 'unknown'. Such a file is recorded and not refused). The "
         "copied files are never listed as outputs even where they sit under an output family's prefix; that "
         'is what keeps what the command read apart from what it wrote in the two modes of step 3.\n'
         '\n'
         'Use this design where an Episode binds an operation already chosen to real files, the command '
         'reads lists that name other files or writes beside a database, and what was run must be provable '
         'from the record: the selection is a derived account and not a second opinion, so a wrong binding '
         'is refused before anything runs, and a later reader can compare every name the job selected with '
         'the name the program saw. Where a command reads only the inputs it is given and writes only places '
         'of its own, the staging section is empty and the plainer standard form is the design (see '
         'leads_to).\n'
         '\n'
         'Fixed values: the nine program and mode pairs, the formats each role takes, the reserved '
         'environment names and first path parts, the two-digit volume suffix and the tables of suffixes are '
         "the programs' own naming and the layout the attempt owns; none takes a decision from an Episode "
         'that knows its case.',
 'seen_in': (('records/native_blast_utility_materializations.py',
              'the whole path: validate_preparation_job with _lists and _validate_materialization_selection '
              '(step 1 and 2), _validate_outputs (step 3), preparation_path_maps (step 4), '
              'realize_blast_utility_materializations and realize_selected_list with input_receipt_plan and '
              'copy_receipt_plan (step 5), compile_preparation_job (step 6), '
              'validate_preparation_bundle_tail with output_member_kind, validate_materialization_failure '
              'and copied_relative_paths (step 7)'),
             ('forms/native_blast_utility_contracts.py',
              'the entries that hand a job of the preparation version to this file '
              '(validate_native_blast_utility_job, compile_native_blast_utility_job, realized_path_maps, '
              'realize_blast_utility_materializations, validate_native_blast_utility_bundle); '
              'PREPARATION_MODES and MATERIALIZATIONS_SCHEMA are the closed shape; staged_relative names '
              'each staged input; requested_job_from_native_blast_utility compiles the saved request with '
              "'.', and validate_native_blast_utility_requested_job refuses a saved request whose command is "
              'not that recompilation; the sealed-record check of the standard family labels every family '
              'member but .njs and .pjs a binary database file, without the table of known suffixes that '
              "output_member_kind keeps and its format 'unknown'"),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'validate_preparation_operation and OPERATION_PARAMETERS: the operation and the fields each '
              "mode's flags are made from; MATERIALIZATION_ENTRY_SCHEMA and MATERIALIZATION_RECEIPT_SCHEMA: "
              'the entry the job derives and the receipt that repeats it with the realized name'),
             ('readers/blast_preparation_inputs.py',
              "parse_blast_preparation_list: the reader of step 5, which gives each entry's text and its "
              'first and last byte'),
             ('forms/native_blast_utility_capture_contracts.py',
              "_materialized_files: the captured record reads the receipts back, taking a rewritten list's "
              'digest and size from its receipt and calling a copy original only where expected, staged and '
              'final agree')),
 'shows': 'import hashlib\n'
          'from copy import deepcopy\n'
          'from function_library.forms import native_blast_utility_contracts as c\n'
          'from function_library.records.native_blast_utility_materializations import output_member_kind, '
          'validate_materialization_failure\n'
          '\n'
          'def refused(job, code, call=c.validate_native_blast_utility_job):\n'
          '    try:\n'
          '        call(job)\n'
          '    except ValueError as error:\n'
          "        assert str(error) == 'native_blast_utility_' + code, str(error)\n"
          '    else:\n'
          "        raise AssertionError('not refused')\n"
          '\n'
          '# A profile database made from a list that names one profile file.\n'
          "raw = b'p1.smp\\n'\n"
          "plist = {'input_key': 'plist', 'role': 'profile_list', 'path': '/data/list.txt', 'format': "
          "'text',\n"
          "         'sha256': hashlib.sha256(raw).hexdigest(), 'size_bytes': len(raw), 'artifact_ref': "
          'None}\n'
          "prof = {'input_key': 'prof1', 'role': 'profile_input', 'path': '/data/p1.smp', 'format': "
          "'pssm_asn1_text',\n"
          "        'sha256': 'a' * 64, 'size_bytes': 10, 'artifact_ref': None}\n"
          "params = {'profile_list_occurrence_id': 'plist',\n"
          "  'profile_entries': [{'ordinal': 0, 'input_occurrence_id': 'prof1', 'native_reference': "
          "'p1.smp',\n"
          "                       'line_number': 1, 'token_ordinal': 0}],\n"
          "  'profile_type': 'rps', 'input_format': 'pssm_asn1_text', 'output_prefix': 'out/db', 'title': "
          "'t',\n"
          "  'database_format_version': 5, 'max_smp_per_volume': 100, 'create_sequence_indexes': True,\n"
          "  'word_score_threshold': 9.82, 'force_threshold': False, 'gap_open': None, 'gap_extend': None,\n"
          "  'scale': 100.0, 'matrix': 'BLOSUM62', 'observations_threshold': 6.0, 'exclude_invalid': False,\n"
          "  'taxid': None, 'taxid_map_occurrence_id': None}\n"
          "op = {'version': 'blast_preparation_operation', 'program': 'makeprofiledb', 'mode': "
          "'create_profile_database',\n"
          "      'input_occurrence_ids': ['plist', 'prof1'], 'database_key': None, 'molecule': 'protein', "
          "'parameters': params}\n"
          "out = lambda k, role, kind, path, fmt, pop: {'output_key': k, 'role': role, 'path_kind': kind,\n"
          "      'relative_path': path, 'format': fmt, 'population': pop, 'database_key': None}\n"
          "entry = {'ordinal': 0, 'line_number': 1, 'token_ordinal': 0, 'original_token': 'p1.smp',\n"
          "         'target': {'kind': 'input', 'input_key': 'prof1'}}\n"
          "job = {'version': c.PREPARATION_JOB_VERSION, 'operation': op,\n"
          "  'software': {'executable': '/usr/bin/makeprofiledb', 'sha256': 'a' * 64, 'engine_version': "
          "None}, 'environment': {},\n"
          "  'inputs': [plist, prof], 'databases': [],\n"
          "  'outputs': [out('o', 'stdout', 'file', 'stdout.txt', 'text', 'file'),\n"
          "              out('e', 'stderr', 'file', 'stderr.txt', 'text', 'file'),\n"
          "              out('f', 'database_family', 'prefix', 'out/db', 'blastdb_family', "
          "'prefix_members')],\n"
          "  'materializations': {'database_copies': [], 'list_files': [{'input_key': 'plist',\n"
          "      'relative_path': 'lists/p.txt', 'grammar': 'profile_whitespace_tokens', 'entries': "
          '[entry]}]}}\n'
          'assert c.validate_native_blast_utility_job(job) == job\n'
          '\n'
          '# 1. Every list of the job must equal what the operation implies; the filler adds only where a '
          'rewritten list is kept.\n'
          "bad = deepcopy(job); bad['inputs'].reverse(); refused(bad, 'input_selection_conflict')\n"
          "bad = deepcopy(job); bad['materializations']['list_files'][0]['entries'][0]['original_token'] = "
          "'other.smp'\n"
          "refused(bad, 'materialized_list_selection_conflict')\n"
          "bad = deepcopy(job); bad['materializations']['list_files'][0]['relative_path'] = 'out/db.txt'\n"
          "refused(bad, 'output_overlaps_materialized_list')\n"
          '\n'
          "# 2. The caller supplies the list's bytes; only the selected entry is replaced, and the receipt "
          'keeps both names.\n'
          "root = '/w/attempt'\n"
          "result = c.realize_blast_utility_materializations(job, input_contents={'plist': raw}, "
          'attempt_directory=root)\n'
          "staged = result['input_paths']['prof1']\n"
          "assert staged.startswith(root + '/inputs/') and result['input_paths']['plist'] == root + "
          "'/lists/p.txt'\n"
          "assert result['list_bytes'] == {'lists/p.txt': staged.encode() + b'\\n'}\n"
          "assert [row['kind'] for row in result['materialization_plan']] == ['input_copy', 'input_copy', "
          "'list_rewrite']\n"
          "assert result['materialization_plan'][-1]['entries'][0]['realized_token'] == staged\n"
          "refused(job, 'list_original_identity_mismatch', lambda j: "
          'c.realize_blast_utility_materializations(\n'
          "    j, input_contents={'plist': b'other\\n'}, attempt_directory=root))\n"
          '\n'
          '# 3. The command is compiled from closed fields, only for the paths the job implies.\n'
          "argv = c.compile_native_blast_utility_job(job, input_paths=result['input_paths'],\n"
          "                                          database_paths=result['database_paths'], "
          'output_directory=root)\n'
          "assert argv[:5] == ['/usr/bin/makeprofiledb', '-in', root + '/lists/p.txt', '-out', root + "
          "'/out/db']\n"
          "assert argv[argv.index('-index') + 1] == 'true' and '-binary' not in argv and '-gapopen' not in "
          'argv\n'
          "request = c.compile_native_blast_utility_job(job, input_paths={'plist': '/data/list.txt', "
          "'prof1': '/data/p1.smp'},\n"
          "                                             database_paths={}, output_directory='.')\n"
          "assert request[2] == '/data/list.txt' and request[4] == 'out/db'\n"
          "refused(job, 'selected_realized_path_conflict', lambda j: c.compile_native_blast_utility_job(\n"
          "    j, input_paths={'plist': '/data/list.txt', 'prof1': '/data/p1.smp'}, database_paths={}, "
          'output_directory=root))\n'
          '\n'
          '# 4. What the record may say afterwards follows from the job too.\n'
          "assert output_member_kind(job, 'out/db.rps') == ('profile_file', 'blastdb_binary')\n"
          "assert output_member_kind(job, 'out/db.aux') == ('profile_file', 'blast_profile_aux_text')\n"
          "assert output_member_kind(job, 'out/db.xyz') == ('database_file', 'unknown')\n"
          "validate_materialization_failure({'input_key': 'plist', 'database_key': None, 'relative_path': "
          "'lists/p.txt'}, job)\n"
          "refused(job, 'materialization_failure_association', lambda j: validate_materialization_failure(\n"
          "    {'input_key': 'plist', 'database_key': None, 'relative_path': 'lists/other.txt'}, j))\n",
 'topic': 'A job that prepares material for later searches is a closed request whose inputs, databases, '
          'outputs, rewritten lists and copied databases all follow from its operation; its command is '
          'compiled by code for exactly the paths the job implies, and its sealed record must tell the job '
          'again',
 'use_when': 'binding an already chosen operation of a database utility (a subset or aggregate of databases, '
             'a conversion of an identifier list, a search index, a profile database) to real files, when '
             'the command reads a list that names other files or writes beside a database, so files must be '
             'staged and rewritten into a folder of the run, the command made from closed fields, and the '
             'record of the run proved against the request alone',
 'with': ('preparation_path_maps',
          'copy_receipt_plan',
          'realize_blast_utility_materializations',
          'input_receipt_plan',
          'realize_selected_list',
          'compile_preparation_job',
          'output_member_kind',
          'copied_relative_paths',
          'validate_materialization_failure',
          'validate_preparation_bundle_tail'),
 'leads_to': (('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_utility_command_is_declared_as_a_job_and_the_request_the_plan_the_sealed_record_and_the_capture_are_each_held_to_it.py',
               'the path of records (request, plan, sealed record, capture) that this job is the first step '
               'of, each held to the job and not to its own account'),
              ('forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py',
               'the same design in its general form: a job for an outside program closed on every side, the '
               'files it reads and writes following a table by program and mode, and its inputs exactly '
               'those its request needs'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'the check of the operation everything here is derived from: its closed shape first, then its '
               'inputs held to exactly what its parameters read'),
              ('readers/lessons/blast_preparation_inputs/parse_blast_alias_document/small_files_read_by_their_own_layout.py',
               'how the list reader keeps the byte offsets of each entry that the rewrite cuts at, so every '
               'other byte of the list stays as it was'))}
