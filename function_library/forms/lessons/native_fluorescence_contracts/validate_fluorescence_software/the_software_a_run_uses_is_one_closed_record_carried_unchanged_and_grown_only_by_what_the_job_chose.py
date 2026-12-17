LESSON = {'files': ('task.py',),
 'runs': 'python',
 'says': 'The software of a run is written into the job as one closed record: the interpreter by its '
         "absolute path and its version, the program's own files, and the libraries it uses with their "
         'versions. The record is checked when the job is checked, before anything runs, and is refused if a '
         'part the program needs is missing, if a part is named twice, or if a file of the program lies '
         "outside the program's own place. The same record then goes with the job unchanged into the plan, "
         'the sealed record of the attempt and what the result is tied to (as a copy in each, or by the '
         'digest of the plan that holds it), so the software that was commissioned is the software the '
         'result is recorded against. The check reads names and places only: it opens no file, imports '
         'nothing and holds no digest of the code.\n'
         'What both forms share. The record is a closed form (every field named, no other field accepted). '
         "The interpreter is an absolute path in its normal form. The program's own files are a list that "
         "may not be empty and may not name one file twice, and every one of them lies inside the program's "
         'own place (in the fluorescence form an absolute path under the module root, in the protein form a '
         "dotted module name under the package). A fixed set of the program's own files must be among them: "
         'the files every run of the program imports. A record that names the starting file but not the one '
         'that does the work is not this program, and is refused.\n'
         'Variation one: what the record is made of, and whether the places the run imports from are made '
         'from it.\n'
         '- forms/native_fluorescence_contracts.py, validate_fluorescence_software: every part is a file by '
         "absolute path. Besides the interpreter and the program's own files, the record lists the "
         "interpreter's home, the module root, the dependency roots, the installed distributions (name, "
         "version, what each requires) and the runtime files: the files of the interpreter's own library and "
         'of the packages the program will import. No path may appear twice across the interpreter, the own '
         'files and the runtime files; no dependency root twice; no two distributions whose names are the '
         "same once case is ignored and '-', '_' and '.' are taken as one. At least one runtime file must "
         "lie under the interpreter's home 'lib' folder, and every dependency root must hold at least one "
         "listed runtime file. The run's environment is made from this record: fluorescence_environment "
         'makes PYTHONPATH from the module root and the dependency roots and PYTHONHOME from the '
         "interpreter's home, the command runs the interpreter with -B -S -m, user site folders are off and "
         'the safe-path mode is on, and a stored environment is accepted only when it equals what the record '
         'gives. So the places the run imports from are the places the record names, and every place put on '
         'the path is bound to files the record lists.\n'
         '- forms/native_protein_structure_contracts.py, validate_protein_structure_software and the '
         "Software form: the program's own files are module names under the package, and the two modules the "
         'record names as constants (the one that starts the attempt and the one that does the calculation) '
         "must be among them; the interpreter's version and the versions of the two libraries the "
         'calculation uses (numerical arrays, structure parsing) are free text; the implementation and the '
         "algorithm ('unweighted_proper_rigid_ca_svd') are constants of the form, so a record naming another "
         'algorithm is not accepted. The commands take the interpreter and the two modules from the record '
         '(driver_argv, compile_protein_structure_job), but the places the run imports from are not made '
         "from it: the job carries its own environment, which may not set the interpreter's home, the user "
         'base or the temporary and cache places. The record is carried as a copy at every stage: the '
         "program's input file holds it, the sealed bundle's software must equal the job's "
         '(original_commission_mismatch), and each native result has a producer field of this form, so two '
         'kept results can be told apart by the versions that made them. protein_structure_execution_schema, '
         'given bindings, can fix the whole software record as a constant for each operation. This file does '
         "not itself compare a result's producer with the job's software.\n"
         'A designer wants the record of files and roots, from which the environment is made, where the '
         'record must also fix what the run is able to import; and the record of module names, versions and '
         'an algorithm constant where its work is to name the producer of results that are kept and compared '
         'later. In the fluorescence form the record reaches the result by digests rather than by a copy: '
         'the plan holds the requested job (with its software) and the digest of it, the capture holds the '
         'digest of the plan, and the plan of the calculation that makes the result holds the original plan '
         'and the capture checked against it.\n'
         'Variation two: the record must grow with what the job chose (fluorescence only). The base check '
         "asks for the files every run imports (IMPLEMENTATION_NAMES: the package's init file, the shared "
         'execution code, the event contracts and readers, these contracts, the storage and the driver). '
         'validate_fluorescence_job then asks, for what this job selected and nothing more: '
         "_parser_software, when an input uses the 'fcs_encoded' parser, the FCS reader among the own files "
         'and flowio installed at exactly 1.4.0; validate_selected_software, always the prepared contracts '
         'file itself, the prepared driver when any preparation method or report profile is chosen, the '
         'preparation contracts, preparation readers, event preparation and FCS reader with flowio 1.4.0 and '
         'numpy (at whatever version the record states) when any preparation method is chosen, flowutils at '
         'exactly 1.2.2 only when the compensation method is chosen, and the native report contracts and '
         'reports when any report profile is chosen. A package counts as installed only when the record has '
         "its distribution, a '<name>/__init__.py' among the runtime files and the METADATA of the "
         "'<name>-<version>.dist-info' folder of the version recorded. The function's docstring gives the "
         "rule: 'Require only the extra closure imported by this selected path.' So a job that only reads a "
         'text table is not asked to carry the FCS reader or its library. The protein form has no such '
         'growth: the same two modules are required for every operation. A designer wants this growth where '
         'the paths a run may take import different things; where every run imports the same, the base set '
         'alone is enough.\n'
         'Fixed values. flowio 1.4.0 and flowutils 1.2.2 are required exactly, and the method names carry '
         "them ('fcs_scale_flowio_1_4_0', 'spill_compensate_flowutils_1_2_2'): the version is part of what "
         'the method is, an Episode chooses a method and not a package version. The fixed file names, the '
         'two module names of the protein record and the implementation and algorithm labels are constants '
         "of each program's form; no decision of an Episode turns on them.",
 'seen_in': (('forms/native_fluorescence_contracts.py',
              'validate_fluorescence_software and SOFTWARE_SCHEMA: the record of files by path, the base set '
              'IMPLEMENTATION_NAMES, the binding of the standard library and of every dependency root to '
              'listed files; _parser_software: flowio 1.4.0 and the FCS reader only when an input uses the '
              'encoded parser; validate_fluorescence_job: where the base check, the parser check and '
              'validate_selected_software are called for what the job chose; fluorescence_environment and '
              'requested_job_from_fluorescence: the environment and command made from the record'),
             ('forms/native_fluorescence_prepared_contracts.py',
              'validate_selected_software: the extra files and packages required by the chosen preparation '
              'methods and report profiles, and what counts as an installed package'),
             ('forms/native_protein_structure_contracts.py',
              'Software, ImplementationFile and validate_protein_structure_software: the record of module '
              'names, versions and the algorithm constant; the record carried in NativeProteinJob, '
              'WorkerInput, NativeProteinBinding, the producer field of each native result and '
              "NativeProteinBundle; validate_protein_structure_bundle: the bundle's software must equal the "
              "job's"),
             ('forms/fluorescence_result_contracts.py',
              'the plan of the calculation that makes a result holds the original run plan and its capture, '
              'which is how a fluorescence result reaches the software record')),
 'shows': 'from function_library.forms.native_fluorescence_contracts import validate_fluorescence_software, '
          'IMPLEMENTATION_NAMES, DRIVER_MODULE\n'
          'from function_library.forms.native_fluorescence_prepared_contracts import '
          'validate_selected_software\n'
          'from function_library.forms import native_protein_structure_contracts as protein\n'
          "package = '/opt/code/' + DRIVER_MODULE.split('.')[0] + '/'\n"
          "own = [*IMPLEMENTATION_NAMES, 'native_fluorescence_prepared_contracts.py']\n"
          "software = {'version': 'fluorescence_software', 'python': {'path': '/opt/py/bin/python'}, "
          "'python_version': '3.12.0',\n"
          "    'python_home': '/opt/py', 'module_root': '/opt/code', 'dependency_roots': [], "
          "'distributions': [],\n"
          "    'implementation_files': [{'path': package + name} for name in own],\n"
          "    'runtime_files': [{'path': '/opt/py/lib/python3.12/os.py'}]}\n"
          'validate_fluorescence_software(software)\n'
          'print(validate_selected_software(software, methods=[], profiles=[]))\n'
          "for broken in (dict(software, runtime_files=[{'path': '/opt/py/lib/python3.12/os.py'}, {'path': "
          "package + '__init__.py'}]),\n"
          "               dict(software, implementation_files=software['implementation_files'][1:])):\n"
          '    try:\n'
          '        validate_fluorescence_software(broken)\n'
          '    except ValueError as error:\n'
          '        print(error)\n'
          'try:\n'
          "    validate_selected_software(software, methods=[], profiles=['a report profile'])\n"
          'except ValueError as error:\n'
          '    print(error)\n'
          '# the fields of the Software form, in their order: interpreter, its version, the two named '
          'modules, the own files,\n'
          '# the two library versions, the implementation label and the algorithm\n'
          "record = dict(zip(protein.Software.__annotations__, ('/opt/py/bin/python', '3.12.0', "
          'protein.DRIVER_MODULE, protein.WORKER_MODULE,\n'
          "    [{'module': protein.DRIVER_MODULE}, {'module': protein.WORKER_MODULE}], '2.0.0', '1.84',\n"
          "    'gene_annotation_episode_corrected_protein_structure', 'unweighted_proper_rigid_ca_svd')))\n"
          'print(protein.validate_protein_structure_software(record) == record)\n'
          "for broken in (dict(record, implementation_files=[{'module': protein.DRIVER_MODULE}]), "
          "dict(record, algorithm='another_fit')):\n"
          '    try:\n'
          '        protein.validate_protein_structure_software(broken)\n'
          '    except ValueError as error:\n'
          '        print(error)\n',
 'topic': 'The software a run uses is one closed record in the job, refused if a part is missing, named '
          'twice or outside its place, carried unchanged to the plan, the sealed record and the result, and '
          'grown only by what the job chose',
 'use_when': 'an Episode has an outside program (one run by an interpreter, made of many files and installed '
             'libraries) run on its data and keeps what it produced, and a later reader must be able to say '
             'which software made a result, refuse a record that claims other software than the one '
             'commissioned, and ask a job to pin only the extra libraries its chosen options import',
 'leads_to': (('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               'how the fluorescence record becomes the interpreter, its import path and its environment, '
               'and how a stored command is checked against it'),
              ('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               'how bindings fix the software record for each operation in the schema of a request'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'the sealed record that must carry the commissioned software unchanged'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_plan/the_plan_of_one_attempt_fixes_its_identity_directory_paths_environment_and_files_before_it_runs.py',
               'the plan that carries the job and its software by digest to the attempt'))}
