LESSON = {'topic': "Using a prepared database: it is known by a manifest of its files' identities and of how it was "
          'made, checked against itself and never against the files; an operand repeats four facts of it; '
          'its files are listed from it without opening any; the forms differ only in the kinds of database '
          'they admit, and a binary whose layout depends on its writer is used only with a declared producer '
          'contract',
 'use_when': 'a job of an Episode searches or inspects data prepared earlier (by another run, a publisher, '
             'or by hand), and must say in itself exactly which files are that data, how it was made and '
             'that nothing is missing, so that the files can be measured against the record at the run, '
             'while the check of the job reads no file',
 'files': ('task.py',),
 'says': 'How it works, the same in every form. A prepared database is one closed manifest: its key and '
         'kind; its identity (namespace, value, version, release, scope, a preparation type, and a source '
         'with a pointer); its native paths, what the program is given; the inventory of its files, each '
         'path, sha256 and size; how it was made (method, preparation type, the software, the command or '
         'null, the source, the input manifest or null, and a receipt that is itself a file identity); the '
         'identities of its metadata manifests; how it is reached (prepared_local, with an offline '
         'configuration or null); and inventory_complete. It holds at least one native path and one file. '
         'The validator returns a detached copy or raises a coded ValueError. It checks the manifest against '
         'itself only: the preparation type agrees with the kind; inventory_complete must be true (an '
         'admitted partial inventory is refused, not searched); paths are absolute and normalized and a '
         'native path holds no whitespace; no path is in the inventory twice; every native path is found in '
         'the inventory (for a prefix, some file is the prefix and a dot); and every other file identity it '
         'names (receipt, metadata manifests, input manifest, offline configuration, and in an operand the '
         "manifest's own file) carries the inventory's digest and size where its path is in the inventory, "
         'one path never with two identities (database_file_identity_conflict). A source pointer is empty or '
         'a JSON pointer using only the ~0 and ~1 escapes. It opens no file and establishes no compatibility '
         'or deployment (both modules say a valid record proves no deployment): the files are measured at '
         'the run, one row for each, in the sealed record of the attempt, and this manifest is what they are '
         'measured against.\n'
         'In a job the database is an operand: the manifest, the identity of the file the manifest was kept '
         'in, and four facts repeated from it (database_key, kind, identity, native_paths), which must be '
         "equal to the manifest's (database_manifest_operand_mismatch:<field>). The four are what the "
         'command and the plan read (a search compiler requires the database paths it is given to equal '
         'them, and writes -db as the native paths joined by one space); the manifest is what proves them; '
         'the request is self-contained. database_file_selections(job) lists, from the manifest alone and in '
         'this order, the manifest file, the database files, the receipt, the metadata manifests, the input '
         'manifest and the offline configuration, each with its expected digest and size, skipping what is '
         'null and listing a file once per database and role; for an archive job the databases of its '
         'context request are listed too (utility_database_operands). That one closure is what every later '
         "step holds to: each form's plan refuses a path of the attempt that overlaps any file of it, the "
         'utility compiler refuses an output that would land on a database file, the sealed record measures '
         'each file of it before and after the run with a failure for any missing or changed, and the '
         'archive wrapper mounts these files read only.\n'
         'Where a manifest is made from what a preparation produced (tools/makeblastdb_artifacts.py), a '
         'preparation that did not succeed, an output inventory that is not complete, or an incompatible '
         'format is projected as unavailable with coded failures; and a manifest that fails either validator '
         'becomes an unavailable projection coded supplied_binding_conflict, so what could not be '
         'established is reported and nothing is guessed.\n'
         'What was adjusted, and when a designer wants it. (a) The standard form (this file, and the same '
         'code in the gene context and evolutionary history copies) is for a plain sequence search: kind '
         'blast_protein_sequence or blast_nucleotide_sequence, preparation type always sequence_database, '
         'method makeblastdb, publisher_package or other_recorded, one database per job in the role target, '
         'and several native paths allowed, each a prefix that must match files, searched together. (b) The '
         'general form (native_blast_database_contracts) admits profile and archive databases: kinds '
         'blast_protein_sequence, rps_profile, delta_profile and vdb; the method is tied to the kind '
         '(makeblastdb only for a sequence database, makeprofiledb only for rps or delta; publisher_package '
         "and other_recorded for any); the identity's preparation type equals the kind's, except an "
         "archive's, which is unknown; a database that is not an archive has exactly one native path; an "
         "archive's native paths may be files or folders holding inventory files, and it must name an "
         'offline configuration (offline_configuration_unestablished); and a job takes up to two operands in '
         'the roles target and domain, the program fixing the kind of each (deltablast takes a protein '
         'sequence target and a delta_profile domain, written as -rpsdb). Take it when the data is a profile '
         'set or an archive, or when one program reads two databases in different roles. (c) The utility '
         'form (native_blast_utility_contracts) has no manifest of its own: its standard jobs check their '
         'one operand with the standard check, its archive jobs with the general one (requiring kind vdb and '
         'the key the operation names), and its preparation jobs and the dependency databases of an archive '
         "job's context request may be of either form, the code choosing the check by the manifest's "
         'version. (d) A HMMER FM database (native_hmmer_preparation_contracts) is a native binary whose '
         "layout depends on the machine that wrote it, so a manifest of digests is not enough: the job's "
         'input_metadata holds a producer_contract (format hmmer_fm_3_4, engine 3.4, byte order little or '
         'big, and the widths of its 8-, 16-, 32- and 64-bit unsigned and 32-bit signed integers, 1, 2, 4, 8 '
         'and 4), required for hmmerfm-exactmatch and optional for makehmmerdb, and a source_binding (the '
         'database occurrence, the producing attempt, and equal non-empty lists of the source occurrences '
         'and their digests); any other program with metadata is refused (metadata_only_for_fm). The form '
         "checks only shape and fixed values; before the program starts, the driver's preflight compares the "
         "byte order and widths with the ABI it observes on the machine (its rule: observe the producer's "
         "ABI, never infer an imported database's) and the binding's digests, in order, with the declared "
         'source sequence operands, and records a failure on any mismatch. A byte order or width that '
         'differs records incompatible_fm_abi and ends the preflight there, so only a database whose '
         'declared writer matches the machine is decoded, under that contract; a source digest that differs '
         'is recorded and the decoding goes on. Take this adjustment whenever the prepared thing is a binary '
         'whose layout depends on its writer.\n'
         'Fixed numbers: none beyond the closed lists of kinds, methods, types and roles; one database per '
         'standard job and two at most in the general form are what the programs read; the integer widths '
         'and engine version describe the one binary format the form is for. No Episode decision turns on '
         'them.',
 'shows': 'from function_library.forms.sequence_homology_evidence_native_blast_standard_database_contracts '
          'import (\n'
          '    validate_standard_prepared_blast_database_manifest)\n'
          'from function_library.forms.native_blast_database_contracts import (\n'
          '    validate_prepared_blast_database_manifest, validate_native_blast_database_operand)\n'
          'from function_library.forms.native_blast_utility_contracts import JOB_VERSION, '
          'database_file_selections\n'
          'from function_library.forms.native_hmmer_preparation_contracts import _validate_metadata\n'
          '\n'
          '\n'
          'def refused(check, value):\n'
          '    try:\n'
          '        check(value)\n'
          '    except ValueError as error:\n'
          '        return str(error)\n'
          '\n'
          '\n'
          "d = 'a' * 64\n"
          "src = {'source_ref': 'prep-1', 'pointer': ''}\n"
          "ident = {'namespace': 'ns', 'value': 'v1', 'version': None, 'release': None, 'scope': None,\n"
          "         'preparation_type': 'sequence_database', 'source': src}\n"
          "row = lambda path: {'path': path, 'sha256': d, 'size_bytes': 5}\n"
          "manifest = {'version': 'native_blast_standard_prepared_database_manifest', 'database_key': "
          "'db1',\n"
          "  'kind': 'blast_protein_sequence', 'identity': ident, 'native_paths': ['/d/a', '/d/b'],\n"
          "  'files': [row('/d/a.pin'), row('/d/a.phr'), row('/d/a.psq'), row('/d/b.pin'), row('/d/b.phr'), "
          "row('/d/b.psq')],\n"
          "  'preparation': {'method': 'makeblastdb', 'preparation_type': 'sequence_database',\n"
          "    'software': {'name': 'makeblastdb', 'version': None, 'executable_sha256': None}, 'argv': "
          'None,\n'
          "    'source': src, 'input_manifest': None, 'receipt': {**row('/d/receipt.json'), 'artifact_ref': "
          'None}},\n'
          "  'metadata_manifests': [], 'access': {'mode': 'prepared_local', 'offline_configuration': None},\n"
          "  'inventory_complete': True}\n"
          '\n'
          '# The standard form: a sequence database, several prefixes searched together, a complete '
          'inventory required.\n'
          "assert validate_standard_prepared_blast_database_manifest(manifest)['native_paths'] == ['/d/a', "
          "'/d/b']\n"
          'assert refused(validate_standard_prepared_blast_database_manifest, {**manifest, '
          "'inventory_complete': False}) == (\n"
          "    'native_blast_standard_database_database_complete_inventory_required')\n"
          'assert refused(validate_standard_prepared_blast_database_manifest,\n'
          "               {**manifest, 'metadata_manifests': [{**row('/d/a.pin'), 'sha256': 'b' * 64, "
          "'artifact_ref': None}]}) == (\n"
          "    'native_blast_standard_database_database_file_identity_conflict')\n"
          '\n'
          '# The general form: one prefix unless an archive, and the method tied to the kind.\n'
          "general = {**manifest, 'version': 'native_blast_prepared_database_manifest'}\n"
          'assert refused(validate_prepared_blast_database_manifest, general) == (\n'
          "    'native_blast_database_database_single_prepared_prefix_required')\n"
          "profile = {**general, 'kind': 'rps_profile', 'native_paths': ['/d/a'],\n"
          "           'identity': {**ident, 'preparation_type': 'rps'},\n"
          "           'preparation': {**manifest['preparation'], 'preparation_type': 'rps'}}\n"
          'assert refused(validate_prepared_blast_database_manifest, profile) == (\n'
          "    'native_blast_database_database_preparation_method_mismatch')\n"
          "profile['preparation'] = {**profile['preparation'], 'method': 'makeprofiledb'}\n"
          "assert validate_prepared_blast_database_manifest(profile)['kind'] == 'rps_profile'\n"
          '\n'
          "# An operand repeats four facts of its manifest and adds the manifest's own file.\n"
          "operand = {'database_key': 'db1', 'role': 'target', 'kind': 'rps_profile', 'identity': "
          "profile['identity'],\n"
          "           'native_paths': ['/d/a'], 'manifest_file': {**row('/d/manifest.json'), 'artifact_ref': "
          'None},\n'
          "           'manifest': profile}\n"
          "assert validate_native_blast_database_operand(operand)['manifest_file']['path'] == "
          "'/d/manifest.json'\n"
          "assert refused(validate_native_blast_database_operand, {**operand, 'native_paths': ['/d/b']}) == "
          '(\n'
          "    'native_blast_database_database_manifest_operand_mismatch:native_paths')\n"
          '\n'
          '# The files a run depends on, listed from the manifest with none opened.\n'
          "standard_operand = {**operand, 'kind': 'blast_protein_sequence', 'identity': ident,\n"
          "                    'native_paths': ['/d/a', '/d/b'], 'manifest': manifest}\n"
          "rows = database_file_selections({'version': JOB_VERSION, 'databases': [standard_operand]})\n"
          "assert [r['role'] for r in rows] == ['manifest'] + ['database_file'] * 6 + "
          "['preparation_receipt']\n"
          "assert rows[0] == {'database_key': 'db1', 'role': 'manifest', 'original_path': "
          "'/d/manifest.json',\n"
          "                   'expected_sha256': d, 'expected_size_bytes': 5}\n"
          '\n'
          '# A binary whose layout depends on its writer: the search must declare the writer.\n'
          "assert refused(_validate_metadata, {'program': 'hmmerfm-exactmatch', 'input_metadata': {}}) == (\n"
          "    'native_hmmer_preparation_fm_producer_contract_required')",
 'runs': 'python',
 'seen_in': (('forms/sequence_homology_evidence_native_blast_standard_database_contracts.py',
              'validate_standard_prepared_blast_database_manifest and _prepared_database_relationships: the '
              "plain form, sequence databases only, several prefixes allowed; _database: the operand's four "
              'repeated facts and its manifest file; _validate_plan: the closure no realized path may '
              'overlap'),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'the same code in the copies made for gene context and evolutionary history evidence'),
             ('forms/native_blast_database_contracts.py',
              'validate_prepared_blast_database_manifest: the general form, with profile and archive kinds, '
              "the method tied to the kind, one prefix unless an archive, an archive's offline configuration "
              'required; validate_native_blast_database_operand: the operand in the roles target and domain; '
              'validate_native_blast_database_job: which kind each program takes in each role'),
             ('forms/native_blast_utility_contracts.py',
              'database_file_selections and utility_database_operands: the closure listed with no file read; '
              "_validate_vdb_job: an archive job's operand checked by the general form"),
             ('forms/native_hmmer_preparation_contracts.py',
              '_validate_metadata, called by validate_native_hmmer_preparation_job: the producer contract '
              'and the source binding of an FM database'),
             ('forms/native_hmmer_preparation_job_schema.py',
              'the same two blocks as the schema a job is filled in, the producer contract required for '
              'hmmerfm-exactmatch'),
             ('forms/native_blast_utility_capture_contracts.py',
              'the captured record lists the same files as its database rows'),
             ('tools/native_hmmer_preparation_driver.py',
              'native_abi and the preflight of a search: the declared writer compared with the observed ABI, '
              'and the source digests with the source operands, before the program starts'),
             ('tools/makeblastdb_artifacts.py',
              '_project_preparation: a manifest made from what a preparation produced, chosen standard or '
              'general by the kind, and a refusal turned into an unavailable projection with a coded '
              'failure'),
             ('records/native_blast_utility_materializations.py',
              "validate_preparation_job: a preparation job's operands, each checked by the standard operand "
              "check or the general one as its manifest's version says"),
             ('tools/native_blast_vdb_utility_context.py',
              "the dependency databases of an archive job's context request, each checked by the general "
              "operand check or the standard one as its manifest's version says; "
              'vdb_utility_database_operands adds them to the databases whose files are listed'),
             ('forms/*_evidence_blast_preparation_contracts.py',
              "a preparation record carries the general form's identity block (DATABASE_IDENTITY_SCHEMA), "
              'which the manifest made from that preparation takes as its identity'),
             ('forms/*_evidence_blast_utility_contracts.py',
              'the prepared-database projection record validates its manifest with the check of its version'),
             ('jobs/native_blast_vdb_utility_execution.py',
              'compile_vdb_offline_argv mounts the listed files read only')),
 'leads_to': (('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'how each file of the closure is measured at the run against this manifest, and the failure a '
               'sealed record must carry for a listed file that is missing or changed'),
              ('forms/lessons/blast_preparation_job/compile_preparation/what_is_known_before_launch_names_the_product_and_is_what_the_build_is_checked_against.py',
               'the other half: how a database is prepared, named and established before anything uses it'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py',
               'the whole path of a run this operand is part of: the request, the plan of an attempt, the '
               'sealed record, the capture and the reader, each held to a fresh compilation of the job'))}
