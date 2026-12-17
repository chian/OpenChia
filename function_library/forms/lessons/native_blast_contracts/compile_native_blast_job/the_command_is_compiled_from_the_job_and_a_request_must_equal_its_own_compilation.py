LESSON = {
    "topic": "The command is written by code from a validated job, and the request that travels is the command, the "
    "environment and the job together, accepted only if compiling its job again gives the same thing; the variations "
    "for each kind of outside program",
    "use_when": "letting an Episode ask for a run of an outside program without letting it write a command line, a "
    "path or free text, so that what runs can always be traced to the declared values; or adapting that design to a "
    "program whose files are staged elsewhere, whose outputs are named from its input, which reads its operands from a "
    "file, or which must run the same on a local machine and on a cluster",
    "files": ("task.py",),
    "with": ("requested_job_from_native", "validate_native_blast_requested_job"),
    "says": (
        "Nobody who asks for a run writes its command. The one who asks fills a closed job of controlled values (the "
        "program, the mode, each file with its digest, the option tokens or typed parameters, where each output goes); "
        "one function of the form compiles that job into the argument list and the environment; and the request that "
        "is saved and handed on is {'argv', 'environment', <key naming the kind of job>: the job}. Whoever is handed a "
        "request copies it as plain JSON, checks its shape, makes the request again from the job inside it, and "
        "refuses it unless the whole of it is equal: a command, an environment or a job edited after the request was "
        "made no longer passes as that job's, and nothing is corrected. The job is the one fact; the command and the "
        "environment beside it are only what it compiles to, carried so that a launcher and a record can read them "
        "without compiling.\n"
        "What every compile here shares. It validates the job itself first, so it cannot be handed an unvalidated one. "
        "It looks nothing up on the machine (the utility compile's docstring: 'Never look up an executable or "
        "database'; the modules call themselves pure, with no discovery, file access or execution): the executable "
        "is the job's own and every path comes from the job or from mappings the caller passes, so the same job and "
        "the same paths always give the same command. Operands are found by role or key, never by their place in a "
        "list. The order is fixed by code, so the same job always gives the same command. Where the job carries option "
        "tokens (two-sequence, pairwise, database, standard database, HMMER search, HMMER preparation), they follow the "
        "executable as given and come before the compiler's own flags for the operands, the report format and the "
        "outputs, and the option check has already refused any token that is one of those flags, so no option can "
        "redirect an operand, the format or the output. Where the job carries typed parameters instead, code writes "
        "their flags: the masking compile walks them in the order of the shared parameter table, not in the order the "
        "job's keys were written ('Iterate the shared parameter schema, not JSON insertion order or a second table'), "
        "the utility compile in an order written in its code; in both a parameter left null is not written (in "
        "utility a switch left false is not written either; masking writes a set boolean as true or false), so the "
        "program's own default stays the program's (the masking module adds 'custody and paths, never ... native "
        "defaults'). A job that carries an environment may not set the temporary and cache variables (TMPDIR, TMP, "
        "TEMP and XDG_CACHE_HOME, a few more in some forms): the runner sets them to folders of the attempt. "
        "Standard output and error get no flag; the runner writes them to the paths the job declares. The request is "
        "compiled with the job's own paths and an output directory of '.', so every output stays relative to wherever "
        "an attempt runs: the request is the command as declared, which is not the command that runs. The fluorescence "
        "request is the one exception: its environment is the one derived for an attempt directory.\n"
        "The variations, and when a designer wants each.\n"
        "- Compiled twice, for the declared paths and for the staged ones (two-sequence, database, standard database, "
        "masking, utility, HMMER search, HMMER preparation). The compile takes input_paths (exactly the job's roles or "
        "keys, each absolute) and an output directory (absolute, or '.'); with the job's own paths and '.' it gives "
        "the request (the two-sequence and HMMER compiles take these as their defaults; the database, masking and "
        "utility compiles must be handed them), with an attempt's paths it gives the command for that attempt's staged "
        "copies, and the two differ in nothing but paths. Want this when files are copied into a directory of the "
        "run's own before it starts. No runner in this library stages the files of an HMMER search: only its "
        "request's compile is used. Where a database or a profile has companion files, the paths are checked to keep "
        "their names together, because the program finds them by name: the database and standard database compiles "
        "(and the utility compile of the VDB family) require each database's paths to be exactly the job's native "
        "paths, and a database's paths, joined by one space on the command line, may hold no white space; an HMMER "
        "search's four pressed files must sit at the profile database's path plus their suffix, on declared and "
        "staged paths alike; HMMER preparation's staged '.ssi' must be the staged model's path plus '.ssi', held "
        "only for staged paths, since the original files may sit at independent store paths.\n"
        "- An output may not land on what the run reads, each refusal by name: in the database and standard database "
        "compiles an output (a prefix family counting as its folder) may not overlap an input; in masking an output "
        "may not be an input, an operand or the executable; in utility it may not be an input, the executable or a "
        "database file of the manifest, and a database family's prefix may not lie over one of them; in HMMER "
        "preparation an output may not be, lie inside or lie above an operand. The two-sequence and HMMER search "
        "compiles make no such check. Want it wherever a command writes into a directory that also holds its "
        "inputs.\n"
        "- One report and nothing else (blast_pairwise_job.py): no staging map and no declared streams; the report is "
        "'-outfmt 15' to a confined relative path, because the grader reads that one document. The tool that uses the "
        "form stages the two files in the job's own directory and runs the command there, so the report lands in "
        "that directory. Want it when one file is all the grader reads.\n"
        "- Options written from numbers, not given as tokens (blast_all_vs_all_job.py): the job holds three numbers "
        "in closed ranges (an E-value above 0 and at most 1000, 1 to 100000 targets per query, 1 to 10 alignments per "
        "pair) and the compiler writes every token; a caller writes none. The report's fifteen columns and its name "
        "(graph.tsv) are fixed by the form, and no standard output or error is declared; the columns include both "
        "sequence lengths because the graph built from the report needs them for coverage both ways. Want it when "
        "a few numbers are all a search needs; give checked tokens (the pairwise and native forms) when callers need "
        "many settings.\n"
        "- A tail chosen by program and mode (native_hmmer_contracts.py): after the options, one flag per declared "
        "output file in a fixed order, then each program's own tail of formats and positional files; for nhmmer the "
        "query's format flag is taken from the format the query operand declares, not from a default.\n"
        "- A working copy where the program names its outputs from its input (native_hmmer_preparation_contracts.py): "
        "hmmpress and the hmmfetch index are given the declared output's path without its suffix, and the compile "
        "lists a working copy of the model there for the runner to make before the start; that is why the job check "
        "requires hmmpress's four outputs to share one stem ending in '.h3m' and the fetch index to end in '.ssi'. A "
        "copy may not sit on, inside or above an operand or an output. The compile also returns an 'operation' "
        "holding the effective settings, the program's defaults included, which the command does not carry.\n"
        "- One selector kept as text (alimask's ranges): its value is data the caller selected, the module's one "
        "documented exception to compiling from typed operands, so it stays verbatim in the options and one "
        "function, parse_ranges, reads it wherever it is checked.\n"
        "- The operands in a file, not on the command line (native_protein_structure_contracts.py): the command is "
        "only the interpreter, '-B', '-m', the module, '--request-json' with the input file and '--output-json' with "
        "'result.json'; the staged input paths never enter it. input_paths is accepted only if each input sits exactly at the "
        "place the job fixes for it under the attempt directory, so the layout is checked, not chosen. Want it when "
        "the program reads a request file and the job already fixes where each input goes.\n"
        "- The environment derived, not declared (native_fluorescence_contracts.py): fluorescence_environment builds "
        "it from the software record and one attempt directory (the module and dependency roots, no bytecode, no "
        "user site, temporary and cache folders inside the attempt), and a request is refused unless its "
        "environment equals what that function gives for the attempt directory that holds its TMPDIR; the command "
        "names only the "
        "plan's file. Want it when how the program is started is a fact of its installation, not a choice.\n"
        "- A commission compiled into a plan and one fixed command (blast_preparation_job.py): the commission holds "
        "only closed values and no path or program; compile_preparation takes the input's bytes, the programs the "
        "resource's own configuration names and that resource's absolute python, and returns a plan (the input's "
        "digest, size and counts, each step's argument list, a key), the plan's bytes, the command [python, "
        "'driver.py', 'plan.json'] with an empty environment, and the names the input, plan and driver are staged "
        "under; it writes nothing. The driver needs only the standard library and the programs, so one job runs on a "
        "local resource or a cluster; it refuses to run any step when the staged input differs from the plan's "
        "size, digest or counts. Here the request is not recompiled: the plan is stored as an artifact, the receipt "
        "carries the digest of the plan it ran, and the reader judges a receipt whose digest is not that of the "
        "staged plan bytes not usable (receipt_plan_conflict); the kind read again from the plan's first step must equal the kind declared, at compile, "
        "at staging and at reading. An input larger than the resource's scratch bound raises (it is a commission for "
        "another resource and is not shrunk or split), and the only estimates returned are the input's bytes, records "
        "and residues, since a duration is unknown until a kind has run. Want it when the executable's path is known "
        "only to the resource that will run the job.\n"
        "How a request is compared. Most forms compare with plain equality after the JSON copy; masking and utility "
        "compare the digest of the canonical JSON of the whole request (native_blast_digest), fluorescence its "
        "canonical bytes, and the protein form a type-strict equality; unlike plain equality, these tell 1 from 1.0 "
        "and true from 1. The key of the request names the kind, and the record of an execution "
        "(records/practical_execution_records.py) sends a request to its validator by that key and admits each kind "
        "on one kind of resource: two-sequence, masking, utility and HMMER preparation requests on a local resource "
        "only, database and standard database requests on an hpc resource only, HMMER search requests with no such "
        "check. The pairwise and all-against-all requests are not admitted there: blast_analysis_kind validates them "
        "(and the two-sequence requests) and derives the analysis kind that decides how the result is graded, and a "
        "declared kind that is not the derived one raises. The fluorescence and protein requests are not admitted "
        "there either: the terminal evidence findings read them through their run plans.\n"
        "A request that is only a command string, or a command chosen by the caller, gives no later step anything to "
        "recompile it from, and the tie between what ran and what was declared is lost. A valid request proves only "
        "that the command is the job's, not that it ran ('A valid record proves no deployment').\n"
        "Fixed numbers: the closed ranges of the all-against-all form, its fifteen columns, the format numbers 15, 6 "
        "and 7, the plus one on the master ordinal of a database search (the job counts from 0, the program from 1), "
        "the fixed file names that the driver and the reader agree on. They are the forms' shape and the programs' "
        "own spelling; within them every value stays with whoever fills the job, and no Episode decision turns on them."
    ),
    "shows": (
        "from copy import deepcopy\n"
        "from function_library.forms.native_blast_contracts import (\n"
        "    compile_native_blast_job, requested_job_from_native, validate_native_blast_requested_job)\n"
        "\n"
        "d = 'a' * 64\n"
        "text = lambda role, path: {'role': role, 'format': 'text', 'relative_path': path, 'fields': None, 'delimiter': None}\n"
        "job = {'version': 'native_blast_job', 'program': 'blastp', 'mode': 'pairwise',\n"
        "       'software': {'executable': '/usr/bin/blastp', 'sha256': d, 'engine_version': None},\n"
        "       'environment': {},\n"
        "       'operands': [\n"
        "           {'role': 'subject_sequence', 'path': '/w/s.fa', 'format': 'fasta', 'sha256': d, 'size_bytes': 5, 'artifact_ref': None},\n"
        "           {'role': 'query_sequence', 'path': '/w/q.fa', 'format': 'fasta', 'sha256': d, 'size_bytes': 5, 'artifact_ref': None}],\n"
        "       'operand_bindings': [], 'options': ['-evalue', '1e-5'],\n"
        "       'outputs': [text('stdout', 'out.txt'), text('stderr', 'err.txt'),\n"
        "                   {'role': 'tabular_report', 'format': 'tabular6', 'relative_path': 'hits.csv',\n"
        "                    'fields': ['qseqid', 'sseqid', 'evalue'], 'delimiter': ','}],\n"
        "       'metadata': {}, 'grading_parameters': {}}\n"
        "declared = compile_native_blast_job(job)\n"
        "assert declared['argv'] == ['/usr/bin/blastp', '-evalue', '1e-5', '-query', '/w/q.fa', '-subject', '/w/s.fa',\n"
        "                            '-outfmt', '6 delim=, qseqid sseqid evalue', '-out', 'hits.csv']\n"
        "staged = compile_native_blast_job(job, input_paths={'query_sequence': '/run/q', 'subject_sequence': '/run/s'},\n"
        "                                  output_directory='/run')\n"
        "assert staged['argv'][-1] == '/run/hits.csv' and '/run/q' in staged['argv']\n"
        "request = requested_job_from_native(job)\n"
        "assert request['argv'] == declared['argv'] and validate_native_blast_requested_job(request) == request\n"
        "edited = deepcopy(request)\n"
        "edited['argv'][2] = '10'\n"
        "try:\n"
        "    validate_native_blast_requested_job(edited)\n"
        "except ValueError as error:\n"
        "    assert str(error) == 'native_blast_requested_job_compiler_mismatch'\n"
        "else:\n"
        "    raise SystemExit('an edited command was accepted')"
    ),
    "runs": "python",
    "seen_in": (
        ("forms/native_blast_contracts.py", "compile_native_blast_job, requested_job_from_native and "
         "validate_native_blast_requested_job: the plain case, one report, two compiles, request key 'native_blast'"),
        ("forms/blast_pairwise_job.py", "compile_pairwise_job, requested_job_from_pairwise, "
         "validate_pairwise_requested_job: one JSON report, no staging map, no streams; key 'blast_pairwise'"),
        ("forms/blast_all_vs_all_job.py", "compile_job, requested_job_from_native, validate_requested_job: options "
         "written from three numbers, fifteen fixed columns; key 'native_blast_all_vs_all'"),
        ("forms/native_blast_database_contracts.py", "compile_native_blast_database_job: alignment and matrix queries, "
         "the master index plus one, -db and -rpsdb with the native paths joined by a space, checkpoint flags; paths "
         "always given by the caller; requested_job_from_native_blast_database and its validator"),
        ("forms/sequence_homology_evidence_native_blast_standard_database_contracts.py", "_compile, "
         "compile_standard_blast_database_argv (the command alone, for an attempt's paths), "
         "requested_job_from_standard_blast_database and its validator: one database, a sequence or profile query"),
        ("forms/*_evidence_native_blast_standard_database_contracts.py", "the same code in the copies kept for other "
         "kinds of evidence"),
        ("forms/native_blast_masking_contracts.py", "compile_native_blast_masking_job: one branch per mode, the "
         "parameters walked in the shared table's order, an unset one never written, an output on an input refused; "
         "the request compared by digest"),
        ("forms/native_blast_utility_contracts.py", "compile_native_blast_utility_job: looks nothing up, dispatches the "
         "VDB and preparation families by the job's version, refuses an output on anything the run reads; the request "
         "compared by digest"),
        ("records/native_blast_utility_materializations.py", "compile_preparation_job: the same compile for the "
         "utility preparation family"),
        ("jobs/native_blast_vdb_utility_execution.py", "compile_vdb_offline_argv requires the native command to equal "
         "the utility compile before it wraps it in the offline launch"),
        ("forms/native_hmmer_contracts.py", "compile_native_hmmer_job: a flag per declared output, then a tail by "
         "program and, for nhmmer, by mode; requested_job_from_native and its validator under 'native_hmmer'"),
        ("forms/native_hmmer_preparation_contracts.py", "compile_native_hmmer_preparation_job: per-program positional "
         "files, working copies, the 'operation' with effective settings; parse_ranges for the one selector kept as "
         "text; requested_job_from_hmmer_preparation and its validator"),
        ("forms/native_hmmer_preparation_job_schema.py", "preparation_requested_job_schema: the request's closed shape "
         "(argv, environment, the job under its family's key); the schema checks the shape, the validator the equality"),
        ("forms/native_protein_structure_contracts.py", "compile_protein_structure_job: a command of two file names; "
         "input_paths checked against the layout the job fixes; a type-strict comparison of the request"),
        ("forms/native_fluorescence_contracts.py", "fluorescence_environment and requested_job_from_fluorescence: the "
         "environment derived for one attempt directory; validate_fluorescence_requested_job compares canonical bytes"),
        ("forms/blast_preparation_job.py", "compile_preparation: a commission into a plan, the driver's staged names "
         "and one fixed command; the kind derived from the plan must equal the declared one"),
        ("forms/blast_analysis_kind.py", "reads the pairwise, all-against-all and two-sequence requests by their keys, validates "
         "them, and derives the kind that decides grading"),
        ("records/practical_execution_records.py", "sends a request to its validator by its key and admits each kind "
         "on one kind of resource"),
        ("tools/pairwise_blast_comparison.py", "_job builds the pairwise job from held records and makes the request; "
         "the run's report is fetched and graded in the same unit, and the grading refuses a report of another sheet "
         "type or of sequences whose lengths are not the two operands', while a report with no alignment is a graded "
         "result, not an error"),
        ("tools/literature_pairwise_blast.py", "its own copy of the pairwise job form and compiler"),
        ("tools/hmmer_profile_scan.py", "builds an hmmscan job and makes the request with requested_job_from_native"),
        ("jobs/blast_preparation_run.py", "_staged stores the plan and the driver as artifacts and maps the staged "
         "names to them; acquire_prepared_data reads the plan back and checks its kind"),
        ("tools/blast_preparation_driver.py", "checks the staged input against the plan (exit 2 and no step run when "
         "they differ), runs the steps with no shell, records the steps after a failure as not run, and writes a "
         "receipt holding the plan's digest"),
        ("readers/blast_preparation_receipt.py", "evaluate judges a receipt whose plan digest is not that of the "
         "staged plan bytes not usable, with the code receipt_plan_conflict"),
    ),
    "leads_to": (
        ("forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py",
         "the path this request starts: the plan, the run, the sealed record, the capture and the readers, each held "
         "to a fresh compilation of the same job"),
        ("forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py",
         "what a job declares before it is compiled, cut down to what its grader reads"),
        ("forms/lessons/blast_analysis_kind/derived_analysis_kind/a_kind_that_decides_how_a_result_is_read_is_declared_and_read_again_and_a_saved_context_is_resolved_again.py",
         "how the kind read back from a request decides how its result is graded"),
        ("forms/lessons/native_hmmer_preparation_contracts/compile_native_hmmer_preparation_job/the_operation_records_the_effective_settings_of_a_run_including_the_defaults_the_command_does_not_carry.py",
         "the record of the settings a run used, defaults included, beside the command"),
        ("forms/lessons/native_hmmer_preparation_contracts/parse_ranges/a_selector_that_stays_text_in_the_options_is_parsed_the_same_way_wherever_it_is_read.py",
         "the one value that cannot be compiled and how it is still read the same way everywhere"),
        ("forms/lessons/native_hmmer_preparation_job_schema/preparation_requested_job_schema/a_declared_job_is_carried_beside_its_compiled_command_and_one_branch_of_a_larger_union.py",
         "how each kind of request becomes one branch of the schema an assignment's job may take"),
        ("forms/lessons/blast_preparation_job/compile_preparation/a_product_is_named_by_a_digest_of_its_input_and_options.py",
         "the key a compiled preparation plan carries, and why it is a digest"),
        ("readers/lessons/blast_preparation_receipt/evaluate/judge_a_job_run_elsewhere_from_its_receipt_counts_equal_the_input_and_every_file_is_there.py",
         "where the facts a preparation driver gathers are judged"),
        ("jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py",
         "how a compiled preparation is launched and left, or run in one unit, and what is recorded of it"),
    ),
}
