LESSON = {'topic': 'A job for an outside program is a closed form of controlled values: the roles and formats of the '
          'files it reads and writes come from a table by program and mode, the inputs it lists are exactly '
          'those its request needs, and whatever the runner or the compiler owns is refused by name',
 'use_when': 'making the form in which an Episode or a caller asks for one run of an outside program (a '
             'search, a masking, a database build or inspection, a model build, a structure calculation), so '
             'that the command, the files and the environment of the run all follow from declared values, a '
             'missing, extra or wrongly formatted file is refused before anything is launched, and the '
             'result can later be tied to exactly what ran',
 'files': ('task.py',),
 'with': ('operand_contract', 'output_contract'),
 'says': 'The point. The job is controlled data, never a command line: no field of it holds an argument '
         'vector, and code writes the command from it. Which files a run takes in and leaves behind is not a '
         'list the caller makes up: it is a table by program and mode, each role with the formats it may '
         'have, split into required and optional roles, and the job must hold every required role, no role '
         'outside the table, each role once and in one of its formats. The table is data a function returns '
         '(operand_contract and output_contract here), so the validator, the compiler and the reader of the '
         'results all read the same one, and a new program is added by adding to the table, not by writing a '
         'new form.\n'
         'The shape every member shares. The job is first made into a plain finite JSON copy (anything that '
         'is not plain JSON, a NaN or a non-string key is refused), then checked against a closed schema '
         '(every key named and required, no other allowed, a value that may be absent written as an explicit '
         'null; the HMMER preparation form and the commission check the same closedness in code, holding '
         'each object to its exact keys), then checked by code for what a schema cannot say: how its parts '
         'agree with each other. The first fault found raises a ValueError (or its subclass ContractError) '
         'carrying a stable code that begins with the name of the contract whose check raised it (a form '
         "that borrows another form's checks raises that form's codes, as the pairwise form does with "
         "native_blast_; the structure form's codes have no prefix); the job is refused whole and never "
         'repaired, and what comes back is the copy exactly as declared. Every input is an absolute, '
         "normalised path (no '..', no doubled slash, no line break) with a 64-hex digest and a size, and "
         'the executable is named with its digest (the structure form names its software by versions and '
         'modules instead), so the step that stages them later can compare what it staged with what was '
         "declared. Every output is a relative, normalised path inside the run's own directory, and no two "
         'outputs may be the same path or one inside the other (save the one alias hmmconvert requires). An '
         "output's first path component may not be a name the runner keeps for its own files (inputs, tmp, "
         'cache, the sealed record and its owner files; some forms add their plan or request file and any '
         'name beginning with a dot); the two database search forms leave this to their plan, which refuses '
         "any overlap of an output with the attempt's control names. The environment holds plain identifier "
         "names only, and the names the runner points at the attempt's own temporary and cache places "
         "(TMPDIR, TMP, TEMP, XDG_CACHE_HOME at the least) are refused, so no job can send the run's scratch "
         'elsewhere. Validation opens no file, finds no program and starts nothing, so the same job is '
         'judged the same anywhere.\n'
         'What the program or the operation decides, and the inputs must agree with. The mode a program may '
         "run in (the HMMER search schema pins it per program: 'search' for four programs, 'align' for "
         "hmmalign, and only nhmmer, whose query differs, chooses among 'sequence', 'profile' and "
         "'alignment'); which kind of query it takes (only psiblast takes an alignment, and psiblast, "
         'tblastn and tblastn_vdb also take a position-specific matrix); which kind of database it searches '
         '(protein for blastp, blastx, psiblast and deltablast; profile for rpsblast and rpstblastn; archive '
         'for the _vdb programs; deltablast alone a second, domain database); and which molecule it works on '
         '(segmasker protein, dustmasker and windowmasker nucleotide, convert2blastmask the molecule its '
         "operation declares; a utility's database molecule must equal its operation's). The molecule and "
         'the kind are read from the program and the operation, never worked out from the data, so a protein '
         'file handed to a nucleotide masker is a stated fault of the run and not a silent measurement.\n'
         "The inputs are exactly what the request needs. Where the request is a record of its own, the job's "
         'inputs are derived from it and must equal it: required_input_files turns a structure request into '
         'the pairs of role and file identity it needs (no file found by walking from a named one, none '
         "added for convenience), and the job's inputs must be those pairs, in any order, numbered input_0, "
         "input_1, ... so each staged copy is named by its place; a utility job's input keys must be its "
         "operation's input occurrences, in order; a masking job's operands must be exactly the roles its "
         'mode needs; a search job holds exactly one query input and every other input has the role '
         'metadata. A request that names inputs by position states each position, the positions run 0, 1, 2 '
         '... without gaps, every file it refers to resolves to one of its own inputs, and no file serves '
         'two roles; order and repeats are kept, so what the result says of each selector can be matched to '
         'what was asked by position.\n'
         'Files that belong together are declared one by one. A pressed profile database is five operands, '
         'the profile and its four companions (h3f, h3i, h3m, h3p), each with its own digest, and the '
         "validator requires each companion's path to be the database's path, a dot and its suffix, so the "
         'digests cover everything the run reads; a prepared BLAST database carries a manifest whose '
         "inventory of files with digests must be complete and must hold the database's native path. Use one "
         'operand only when the program reads one file and nothing beside it. An output that is a family of '
         "files (jackhmmer's checkpoints, psiblast's and deltablast's checkpoints, makeblastdb's database) "
         'is declared by its prefix, the producer records the files actually made, and the overlap check is '
         "fitted to how the program names the members (a '-' after a HMMER prefix; a BLAST checkpoint prefix "
         'must sit in a sub-folder and counts as that folder; no other output beside a database family may '
         'begin with its prefix and a dot).\n'
         'Outputs are declared with their kind, so the step that reads each file knows what it is from the '
         'job and not by looking at it. Each output role has its format in the table (a HMMER domain table '
         'cannot be declared as plain text). An optional output role is a switch: the compiler writes the '
         "program's flag for that file only when the role is declared (HMMER's -A, --chkhmm and --hmmout; "
         "hmmsim's --afile and --ffile), so a caller asks for more files by declaring them, never by a "
         'token. A tabular BLAST report lists its columns from the closed list the program can print and '
         "names a one-byte delimiter (the standard database form may leave it null, and the program's tab is "
         "then used); the columns are written out because, in the code's own words, the standard set 'std' "
         "depends on the program's version and must not be expanded by assuming an older version's defaults. "
         'A column the program would refuse is refused first (qcovus for any program but blastn or '
         'blastn_vdb).\n'
         'The circumstance. Use this design when the run happens apart from the Episode that asked for it '
         'and what the run read and wrote is part of what its result means: the Episode chooses values, code '
         'writes the command, names the files and decides what comes back, and a job the form does not name '
         'is refused at the door with a code that says what to fix, instead of being repaired or guessed at '
         'after the run.\n'
         'Fixed numbers. Two operands and record ordinal 0 in the two-sequence form (each file holds one '
         'sequence); one database and exactly three outputs in the standard database search; one or two '
         'databases and three to five outputs in the profile, iterative and archive search; the four '
         'companion suffixes; a 64-character digest; a one-byte delimiter; HMMER 3.4 as the one engine '
         'version of the preparation form; the lists of reserved names. Each says what one run of that '
         'program is or how the attempt is laid out; none takes from an Episode the choice of program, mode, '
         'files or options.',
 'shows': 'from function_library.forms.native_hmmer_contracts import (\n'
          '    PRESSED_SUFFIXES, operand_contract, output_contract, validate_native_hmmer_job)\n'
          'from function_library.forms.native_protein_structure_contracts import output_files\n'
          'from function_library.forms.sequence_homology_evidence_sequence_masking_contracts import '
          'sequence_masking_molecule\n'
          '\n'
          "required, optional = operand_contract('hmmscan', 'search')\n"
          "assert required['query_sequence'] == {'fasta'} and required['profile_database_h3f'] == "
          "{'hmmer_h3f'}\n"
          "assert operand_contract('nhmmer', 'alignment')[0]['query_alignment'] == {'stockholm'}\n"
          "assert 'domtblout' in output_contract('hmmscan', 'search')[0]\n"
          "assert 'domtblout' not in output_contract('nhmmer', 'sequence')[0]\n"
          "assert set(output_contract('jackhmmer', 'search')[1]) == {'included_msa', 'checkpoint_hmm', "
          "'checkpoint_msa'}\n"
          "assert [r['role'] for r in output_files('extract_sequence')] == ['native_result', 'stdout', "
          "'stderr', 'sequence', 'residue_map']\n"
          "operation = {'version': 'sequence_masking_operation', 'program': 'segmasker', 'mode': 'mask',\n"
          "             'engine_version': None, 'input_format': 'fasta', 'output_format': 'interval',\n"
          "             'masking_style': 'interval', 'parse_seqids': False,\n"
          "             'requested_parameters': {'window': 12, 'locut': None, 'hicut': None}}\n"
          "assert sequence_masking_molecule(operation) == 'protein'\n"
          '\n'
          "d = 'a' * 64\n"
          "op = lambda role, path, fmt: {'role': role, 'path': path, 'format': fmt, 'sha256': d, "
          "'size_bytes': 5, 'artifact_ref': None}\n"
          "out = lambda role, fmt, path: {'role': role, 'format': fmt, 'relative_path': path}\n"
          "job = {'version': 'native_hmmer_job', 'program': 'hmmscan', 'mode': 'search',\n"
          "       'software': {'executable': '/usr/bin/hmmscan', 'sha256': d, 'engine_version': None},\n"
          "       'environment': {},\n"
          "       'operands': [op('profile_database', '/w/db.hmm', 'hmmer3_ascii'), op('query_sequence', "
          "'/w/q.fa', 'fasta')]\n"
          "                   + [op('profile_database_' + s, '/w/db.hmm.' + s, 'hmmer_' + s) for s in "
          'PRESSED_SUFFIXES],\n'
          "       'operand_bindings': [], 'options': ['--cut_ga', '--cpu', '1'],\n"
          "       'outputs': [out('stdout', 'hmmer_stdout', 'o.txt'), out('stderr', 'text', 'e.txt'),\n"
          "                   out('tblout', 'protein_tblout', 't.tbl'), out('domtblout', "
          "'protein_domtblout', 'd.tbl')],\n"
          "       'metadata': {}, 'grading_parameters': {}}\n"
          'assert validate_native_hmmer_job(job) == job\n'
          'def refused(change, code):\n'
          '    try:\n'
          '        validate_native_hmmer_job({**job, **change})\n'
          '    except ValueError as error:\n'
          '        assert str(error) == code, str(error)\n'
          '    else:\n'
          "        raise AssertionError('accepted')\n"
          "refused({'outputs': job['outputs'][:3]}, 'native_hmmer_missing_output_roles:domtblout')\n"
          "refused({'outputs': job['outputs'][:3] + [out('domtblout', 'text', 'd.tbl')]}, "
          "'native_hmmer_unsupported_output_role_format:domtblout')\n"
          "refused({'outputs': job['outputs'][:3] + [out('domtblout', 'protein_domtblout', 'tmp/d.tbl')]}, "
          "'native_hmmer_reserved_output_path')\n"
          "refused({'operands': job['operands'][:2] + [op('profile_database_h3f', '/w/other.h3f', "
          "'hmmer_h3f')] + job['operands'][3:]},\n"
          "        'native_hmmer_pressed_index_path_association:h3f')\n"
          "refused({'environment': {'TMPDIR': '/elsewhere'}}, "
          "'native_hmmer_compiler_owned_environment:TMPDIR')",
 'runs': 'python',
 'seen_in': (('forms/native_hmmer_contracts.py',
              'the plainest member: six programs in one schema whose conditions pin the mode per program, '
              'operand_contract and output_contract as the tables, the pressed companions as operands tied '
              'by path, record bindings at any ordinal but never to a companion, checkpoint prefixes kept '
              "apart with '-', and grading_parameters required to be an empty object (a grading setting is "
              'not a field of a job)'),
             ('forms/native_blast_contracts.py',
              "validate_native_blast_job: the two-sequence form for five programs; mode 'pairwise' only, "
              'exactly a query_sequence and a subject_sequence in FASTA, bindings only to record 0, three '
              'outputs (stdout, stderr and one report, JSON or a tabular format with explicit columns and '
              "delimiter), outputs refused under the runner's names (inputs, tmp, cache, bundle.json and the "
              'owner files), grading_parameters required to be an empty object as in the HMMER form; its '
              'path checks, its reserved environment names and its option check are imported by the pairwise '
              'and all-against-all forms'),
             ('tools/native_blast_driver.py',
              'run_native_blast: the runner of the two-sequence job stages the declared operands and '
              'compares them with their digests, writes standard output and error to the declared paths (the '
              'compiled command names only the report), and _collect_outputs records a declared output that '
              'is missing as a failure'),
             ('forms/blast_pairwise_job.py',
              'validate_pairwise_job, the variation cut down to what its grader reads: no mode, no stdout or '
              "stderr output and nothing that honours a path for them, one 'report' that must be JSON "
              "(json15), no grading_parameters; it calls the shared form's own checks of paths, environment "
              'and options and leaves the shared form unchanged because many other parts use it. A designer '
              'wants this cut when the result is graded from one file and the shared form asks for outputs '
              'nobody reads'),
             ('forms/native_blast_database_contracts.py',
              'validate_native_blast_database_job: six profile, iterative and archive programs; the program '
              'decides the query kind (psiblast sequence, msa or pssm, each with its own role and format; an '
              'msa master ordinal only for an msa query and never with ignore_msa_master) and the target '
              'database kind; each database operand repeats four facts of its manifest and is checked with '
              'it; checkpoint outputs for psiblast and deltablast only; a tabular report needs explicit '
              'fields and a delimiter; metadata_inputs name which consumer reads which metadata input; '
              'grading_parameters carries the sequence-database model that '
              'calculations/*_blast_sequence_database.py reads, checked here by the same conditions that '
              'calculation checks, so a model it would refuse is refused at declaration; six reserved '
              'environment names (adding PYTHONPATH and PYTHONDONTWRITEBYTECODE). Its output paths are not '
              "checked against reserved names in the job: the plan refuses any overlap with the attempt's "
              'control names. The execution records admit this request only for a cluster resource'),
             ('forms/sequence_homology_evidence_native_blast_standard_database_contracts.py',
              'validate_standard_blast_database_job: the same form for blastp, blastn, blastx, tblastn and '
              'tblastx against exactly one prepared database, query kinds and database kind read from '
              'standard_blast_database_program_spec, exactly three outputs, a tabular report that must list '
              'qseqid and sseqid (the columns that locate a row) with a delimiter that may be left null or '
              'must be a tab or a printable non-space byte, metadata descriptors only for json inputs and '
              'the four supported (consumer, schema) pairs; reserved names checked at the plan, and a '
              'cluster resource only, as for the form above'),
             ('forms/*_evidence_native_blast_standard_database_contracts.py',
              'the same job form in the copies for the other kinds of evidence'),
             ('forms/native_blast_masking_contracts.py',
              'validate_native_blast_masking_job: the masking operation record is nested whole in the job, '
              "which adds only custody and paths; the software's engine version must equal the operation's; "
              "operands are exactly the mode's roles (reference_sequences for create_counts; sequences and "
              "an ascii statistics file for windowmasker's masking; sequences alone otherwise); a "
              'statistics_binding is required exactly when a statistics operand is there, and record '
              'bindings never point at the statistics file; outputs are the one selected result (statistics '
              "for create_counts, mask otherwise) in the operation's own output format plus the two streams; "
              'reserved first components add the plan file, native.json, invoke.json and any name beginning '
              'with a dot'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              'sequence_masking_molecule: the molecule comes from the operation and is never read from the '
              'sequences; parse_sequence_masking_output (readers/*_sequence_masking_inputs.py) marks an '
              "input of another molecule incompatible_input_molecule, the reader of a conversion's sources "
              'makes the same comparison, and the sheet requires the match for every measured record'),
             ('forms/native_blast_utility_contracts.py',
              'validate_native_blast_utility_job: three families told apart by version (standard, '
              "preparation, archive), each with its own schema and checks; the operation's meaning belongs "
              'to the shared utility records and the job only binds it to files: makeblastdb takes no '
              'database, one sequence input and exactly the taxonomy map and masks its operation names, and '
              "its database_family prefix must be the operation's output_prefix; every other program takes "
              "no inputs and one prepared database whose key and molecule are the operation's; the stdout "
              'format follows the mode; seven reserved environment names (adding PYTHONPATH, PYTHONHOME and '
              "PYTHONDONTWRITEBYTECODE); the archive family also reserves 'work', checks its inputs against "
              'the files its operation refers to, and takes as its environment a closed object of five names '
              '(the archive configuration path, usage reports switched off, LC_ALL C)'),
             ('records/native_blast_utility_materializations.py',
              "validate_preparation_job: the preparation family's own checks, which add list files and "
              'copies of databases'),
             ('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'validate_blast_utility_operation: the request a utility job binds; a build names no database '
              'key and its inputs are exactly its dependencies (masks and the map) plus one sequence input; '
              'every other mode names the database it is directed at'),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'validate_vdb_utility_operation: a request that names its database inputs by position: '
              'ordinals 0, 1, 2 ...; a list file named exactly when the inputs come from one, with every '
              "input's place in it; a path input equal to the path it is bound to; each file reference a "
              "different occurrence among the request's own inputs; order and repeats kept"),
             ('forms/*_evidence_blast_vdb_utility_contracts.py',
              'the same code in the copies for the other kinds of evidence'),
             ('forms/native_hmmer_preparation_contracts.py',
              'validate_native_hmmer_preparation_job: ten programs and their modes in PROGRAM_MODES, checked '
              "by code rather than a schema; the engine version must be '3.4' (anything else is refused as "
              'unverified_engine_version); the role tables of operand_contract and output_contract; '
              'source_sequences may repeat with ordinals in role order, every other role once; a positional '
              "key only in hmmfetch's single-key mode, never beginning with '-' or holding whitespace; "
              "output relations no schema says (hmmconvert's standard output and converted file must be one "
              "path, hmmpress's four files one stem with four suffixes, hmmfetch's index ending '.ssi'); "
              "reserved first components add request.json, any dot name and any name beginning 'fmtmp'; "
              'grading_parameters is only required to be an object'),
             ('forms/native_hmmer_preparation_job_schema.py',
              'the JSON schema of each program and mode, built from the same two role tables; the relations '
              'between outputs are left to the validator'),
             ('forms/native_protein_structure_contracts.py',
              'required_input_files, output_files and validate_protein_structure_job: no option tokens at '
              'all; each of three operations is its own closed request, told apart by its constants, so an '
              'extraction cannot carry a correspondence and a comparison cannot leave one out; the roles of '
              "the derived inputs are the words the run's manifest uses; the inputs are derived from the "
              'request and must equal it; the staged path is not chosen but fixed as inputs/input_<i>; two '
              'inputs share a path only when they are one file identity; the outputs must equal '
              'output_files(operation) row for row; nine environment names are refused and '
              "PYTHONDONTWRITEBYTECODE may only be '1', and realized_environment is what the run actually "
              'gets; its refusal codes are coarse (invalid_schema, invalid_output_path, '
              'original_commission_mismatch)'),
             ('forms/blast_preparation_job.py',
              'validate_commission, the furthest the form goes: an Episode fills only controlled values (a '
              'kind, a molecule, a record reference, booleans, a value from a set, numbers in range), with '
              'no command, no path and no free text; the input is named only by a record reference, and the '
              "executable and paths are filled by compile_preparation from the resource's configuration and "
              'the staged names'),
             ('jobs/blast_preparation_run.py',
              'preparation_problems calls validate_commission first and returns each refusal as a thing to '
              'fix before anything runs'),
             ('tools/hmmer_profile_scan.py',
              'builds one hmmscan job with the pressed database of a manifest and one query, so its job '
              'holds exactly the six operands the table names'),
             ('grading/hmmer_graders.py',
              'grade_hmmer_native_artifacts takes each native text under its declared role'),
             ('records/practical_execution_records.py',
              'which resource each kind of request is admitted for, after the request is validated again')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_native_blast_standard_database_contracts/validate_standard_blast_database_options/a_programs_settings_are_checked_against_a_table_by_program_and_mode_with_a_refusal_for_each_kind_of_fault.py',
               'the settings of the run, the last part of the job each form checks'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py',
               'the whole path one job is the first step of: the request, the plan of an attempt, the sealed '
               'record, the capture and the readers, each held to a fresh compilation of the job'),
              ('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               'how code writes the command from the declared files'),
              ('forms/lessons/native_hmmer_preparation_contracts/validate_native_hmmer_preparation_job/a_database_built_by_one_run_is_used_by_another_only_with_a_declared_producer_and_source_binding.py',
               "when an input is a binary made by an earlier run: the writer's layout declared in the job"),
              ('forms/lessons/sequence_homology_evidence_native_blast_standard_database_contracts/validate_standard_prepared_blast_database_manifest/a_prepared_database_is_used_through_a_manifest_of_its_files_checked_against_itself_and_the_forms_differ_in_the_kinds_they_admit.py',
               'what a database operand carries so that every file it stands for is digested'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/validate_structure_sequence_descriptor/a_stored_artifact_crosses_as_a_descriptor_of_what_it_may_be_used_for.py',
               'the request the inputs are derived from'),
              ('forms/lessons/sequence_homology_evidence_blast_vdb_utility_contracts/validate_vdb_utility_context/a_run_of_an_outside_program_is_checked_as_a_chain_from_request_to_supplied_context_to_result.py',
               'the context an archive request is run with, checked against the request'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/nothing_is_joined_chosen_or_written_without_stated_proof.py',
               "what a masking job's statistics binding says and how it is made"),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_native_capture/the_record_of_files_kept_from_a_run_answers_file_by_file_to_what_the_plan_says_the_run_should_leave.py',
               'the same promise of files in advance, for a program with one kind of job, and the record '
               'that answers to it file by file'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the closed-form check on plain finite JSON that every member starts with'))}
