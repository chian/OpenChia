LESSON = {
    "topic": "The settings a caller gives an outside program are checked against a table of what each program and "
    "mode admits, with its own refusal for a flag the compiler writes, a flag that reaches outside the job, an "
    "unknown flag, a value outside its kind, and settings that exclude or need each other",
    "use_when": "letting an Episode or a caller choose the settings of an outside program (thresholds, filters, "
    "limits, threads, a matrix) without trusting the text it wrote, when which settings exist and what values they "
    "take differ from one program or mode of a family to another, and the flags that name inputs, outputs and "
    "formats must come from the declared job and nowhere else",
    "files": ("task.py",),
    "says": (
        "The point. Settings are checked against a table built for the program (and, where the program has modes, "
        "for the mode): some flags take no value, each other flag takes a value of a named kind, and a flag the table "
        "does not name for this program is refused, so a setting that would mean something else under another "
        "program of the family cannot pass. Each kind of fault has its own stable code, and the first one found is "
        "raised: a flag the compiler writes itself, because the job's declared query, databases and outputs are "
        "the one source of those (so a token cannot repeat or contradict a declaration); a flag that would reach "
        "something the job does not declare (a remote service, a second subject, a database restriction, a saved "
        "search strategy, an undeclared file); any other unknown flag; a flag given twice; a valued flag with "
        "nothing after it; a value outside its kind; and then the combinations: settings that exclude each other, "
        "settings that need each other, settings that need a declared output, and settings that hold only in one "
        "mode. Nothing is repaired or defaulted: an absent setting stays absent and the program's own default "
        "applies.\n"
        "Here, validate_standard_blast_database_options(program, options, query_kind=...) walks the tokens once and "
        "returns a detached map of flag to the token exactly as written (None for a flag with no value); the tokens "
        "stay in the job as written and in order, the compiler writes them as given, and a reader that needs a "
        "number derives it from the map (the metadata readers take -max_target_seqs and -max_hsps from it). The "
        "same table is published as data: standard_blast_database_program_spec(program) returns it as "
        "admitted_options, so what a caller is told it may give and what the check admits are one table. The value "
        "kinds are exact: integers written as integers and within 32 bits (64 for the two size options), finite "
        "reals, a percentage from 0 to 100, the best-hit fractions strictly between 0 and 0.5, -word_size at least 4 "
        "for blastn and 2 otherwise, -task from the program's own list, a genetic code that exists, -template_length "
        "16, 18 or 21, -query_loc a range with start not past end and only for a sequence query, -matrix a name "
        "only (the code's comment: a native matrix name is admitted, an untracked custom file is not). Pairs: "
        "-culling_limit with either best-hit setting is refused, -mt_mode needs -num_threads, the two template "
        "options need each other.\n"
        "One check, read everywhere. Where the options are needed again after the job was accepted, the same "
        "function reads them: the two-sequence driver finds each operand's selected interval with it, the records "
        "and the result job read the requested hit and HSP limits, the selected intervals and the genetic code with "
        "it, the standard database readers call "
        "it again, and the preparation form's compiler, driver and finished-run check read the HMMER preparation "
        "options with it. So there is one reading of the tokens, not one per reader.\n"
        "What was adjusted in each member.\n"
        "- Two-sequence BLAST (native_blast_contracts._options): the flags that reach a database, a profile, an "
        "identifier or taxon list, a mask database or an index are one 'forbidden_operand_or_resource_option', "
        "because the two sequences are the operands and nothing else is searched; -max_target_seqs with either list "
        "size is refused too. Its vocabulary follows the installed program's own help, as the module's docstring "
        "says. The pairwise form sends the caller's tokens through this same function; the "
        "all-against-all form writes its tokens in code from three numbers and still sends them through it.\n"
        "- Profile, iterative and archive BLAST (native_blast_database_contracts): the table follows the program "
        "family (rounds, inclusion and save-matrix flags for psiblast and deltablast; -mt_mode 0 or 1 and -num_threads "
        "from 0 for the profile programs; -sra_mode and filtered reads for the archive programs); the compiler owns "
        "eleven flags, among them -in_msa, -in_pssm, -msa_master_idx, -rpsdb and the two matrix outputs; booleans "
        "are exactly 'true' or 'false', where the other BLAST forms take ten spellings in any case; -matrix is any "
        "name with no slash, backslash or line break that does not begin with '-'; the composition values 2 and 3 "
        "are admitted only for psiblast and tblastn_vdb; the two "
        "save-matrix flags need a checkpoint output in the job. Its reader of the effective options walks the tokens "
        "by itself after validating the job again, rather than calling the check.\n"
        "- HMMER searches (native_hmmer_contracts._options): a flag that would read or write a file the job does not "
        "declare (--mxfile, --bgfile, --ssifile, --pfamtblout, --dfamtblout, --aliscoresout) is "
        "'unsupported_path_option', and --mx takes a name that cannot begin with '-' or hold '/', so no undeclared "
        "file enters the run; whole groups exclude each other (a score and an E-value threshold of one kind, the "
        "three cutoffs, the alphabets, the weightings, the entropy settings, the priors), any cutoff with any "
        "threshold, --max with any single filter, --nobias with a bias setting, and two nhmmer flags outside their "
        "mode. The accepted tokens are copied into the command and not read back elsewhere.\n"
        "- HMMER preparation (native_hmmer_preparation_contracts.native_options): the mode owns its own flags. Each "
        "program has three closed tables (flags, numeric flags with kinds, free-text flags), and anything outside "
        "them, the flags the mode selects and the flags that name files or formats alike, is one code, "
        "'unsupported_or_compiler_owned_option', so a caller cannot ask for one thing in the mode and another in "
        "the tokens. Values come back parsed (True for a flag, a number for a numeric flag), not as tokens. Most "
        "combinations are by mode: alimask carries exactly the one range flag its mode names; hmmbuild's matrix "
        "settings only in the single-sequence mode, a matrix file operand or --mx but never both, --mx one of nine "
        "matrix names; hmmemit's sample count, thresholds and profile flags each only in their mode; hmmsim's "
        "traceback only with Viterbi and not with --fast, and a tail schedule that must advance. Settings and "
        "declared outputs are checked against each other both ways (--pthresh needs a filter output; an alignments "
        "output needs the traceback). A setting carried in the environment is checked too: hmmbuild's HMMER_NCPU "
        "must be a non-negative integer.\n"
        "- Typed fields in place of tokens. Where each mode takes a handful of settings, the members make each "
        "setting a named field of a closed branch for that program and mode, and there are no tokens at all: the "
        "BLAST utility request (validate_blast_utility_operation) is one closed branch per program and mode, so an "
        "option of another mode is a shape error, and is checked 'without guessing its effective defaults' for the "
        "conflicts a caller could otherwise leave to the program (a taxonomy id and a taxonomy map; a map without "
        "parsed identifiers; duplicates and target-only together; a full integrity check and any sampling); the "
        "archive request has seven exact variants; the masking operation names every parameter of its program and "
        "mode in one table (PARAMETERS), an unset one written as null, each in its native range, and the same table "
        "builds the schema a model fills; the preparation commission takes only the parameters of the chosen "
        "masking program and requires program and molecule to agree. The structure request has no free settings "
        "at all.\n"
        "The circumstance. Free tokens checked against a table are what the members use where the program family "
        "has many flags and callers need many different settings (the search programs); typed fields are what they "
        "use where each mode has few (the maskers, the database utilities, the preparation commission), and there "
        "the form can be narrowed to one program and mode and one table serves the check and the schema. Where a "
        "few numbers are all a search needs, writing the tokens in code from those numbers (the all-against-all "
        "form) leaves the caller nothing free to write.\n"
        "Fixed numbers. Every range and list above is what a value can mean for its option in the program, so the "
        "Episode still chooses which settings to give and any value inside them. A few floors come from the "
        "programs themselves, as the code's comments say: hmmsim's -N at least 10 because the program reads the "
        "tenth-highest score unconditionally; makehmmerdb's --block_size at most 2147 because the program multiplies "
        "it by a million in a C integer before storing it in 32 bits. The other floors (--textw at least 120, "
        "--block_length at least 50000, --maxinsertlen at least 5, --bin_length a power of two from 32 to 4096) "
        "carry no comment giving their source; like every range here, they bound what a value may be and leave its "
        "choice to the Episode. The lists of compiler-owned and forbidden flags are fixed in each file."
    ),
    "shows": (
        "from function_library.forms.sequence_homology_evidence_native_blast_standard_database_contracts import (\n"
        "    standard_blast_database_program_spec, validate_standard_blast_database_options)\n"
        "from function_library.forms.native_hmmer_preparation_contracts import native_options\n"
        "from function_library.forms.sequence_homology_evidence_blast_utility_contracts import validate_blast_utility_operation\n"
        "\n"
        "selected = validate_standard_blast_database_options('blastp', ['-evalue', '0.001', '-lcase_masking'], query_kind='sequence')\n"
        "assert selected == {'-evalue': '0.001', '-lcase_masking': None}\n"
        "for program, tokens, code in (('blastp', ['-db', 'x'], 'compiler_owned_option:-db'),\n"
        "                              ('blastp', ['-remote'], 'forbidden_option:-remote'),\n"
        "                              ('blastn', ['-matrix', 'BLOSUM62'], 'unsupported_option:-matrix'),\n"
        "                              ('blastp', ['-word_size', '1'], 'invalid_option_operand:-word_size'),\n"
        "                              ('blastp', ['-mt_mode', '1'], 'required_option:-mt_mode:-num_threads')):\n"
        "    try:\n"
        "        validate_standard_blast_database_options(program, tokens, query_kind='sequence')\n"
        "    except ValueError as error:\n"
        "        assert str(error) == 'native_blast_standard_database_' + code, str(error)\n"
        "    else:\n"
        "        raise AssertionError('accepted')\n"
        "admitted = {row['name'] for row in standard_blast_database_program_spec('blastn')['admitted_options']}\n"
        "assert '-perc_identity' in admitted and '-matrix' not in admitted\n"
        "\n"
        "def emit(options, mode='sample_profile'):\n"
        "    return {'program': 'hmmemit', 'mode': mode, 'options': options, 'operands': [], 'outputs': [], 'environment': {}}\n"
        "assert native_options(emit(['-N', '3', '--glocal'])) == {'-N': 3, '--glocal': True}\n"
        "for job, code in ((emit(['-a']), 'unsupported_or_compiler_owned_option:-a'),\n"
        "                  (emit(['-N', '3'], mode='consensus_simple'), 'consensus_sample_count_conflict')):\n"
        "    try:\n"
        "        native_options(job)\n"
        "    except ValueError as error:\n"
        "        assert str(error) == 'native_hmmer_preparation_' + code, str(error)\n"
        "\n"
        "request = {'version': 'blast_utility_operation', 'program': 'blastdbcheck', 'mode': 'integrity',\n"
        "           'input_occurrence_ids': [], 'database_key': 'db1', 'molecule': 'dna',\n"
        "           'parameters': {'full': True, 'stride': 5, 'random_count': None, 'ends_count': None,\n"
        "                          'no_isam': False, 'legacy_file_checks': False, 'require_taxids': False,\n"
        "                          'cdd_delta': False}}\n"
        "try:\n"
        "    validate_blast_utility_operation(request)\n"
        "except ValueError as error:\n"
        "    assert str(error) == 'blast_utility_integrity_sampling_conflict'"
    ),
    "runs": "python",
    "seen_in": (
        ("forms/sequence_homology_evidence_native_blast_standard_database_contracts.py",
         "_option_grammar builds the table, validate_standard_blast_database_options is the check, and "
         "standard_blast_database_program_spec publishes the same table as admitted_options"),
        ("forms/*_evidence_native_blast_standard_database_contracts.py", "the same check in the copies for the other "
         "kinds of evidence"),
        ("forms/native_blast_contracts.py", "_options: the two-sequence table, with 'forbidden_operand_or_resource_option' "
         "for every flag that would bring in something other than the two sequences"),
        ("forms/blast_pairwise_job.py", "validate_pairwise_job passes the caller's tokens through the two-sequence "
         "check unchanged"),
        ("forms/blast_all_vs_all_job.py", "the tokens are written in code from three numbers and still checked"),
        ("forms/native_blast_database_contracts.py", "_options: the table by program family, the two save-matrix "
         "flags that need a checkpoint output, booleans exactly 'true' or 'false'"),
        ("readers/*_native_blast_database_metadata.py", "_options walks the tokens again by itself, after the job is "
         "validated again, to report the requested limits"),
        ("forms/native_hmmer_contracts.py", "_options: the search table, unsupported_path_option and the groups "
         "that exclude each other"),
        ("tools/hmmer_profile_scan.py", "writes its scan's tokens in code, --cut_ga and --cpu 1 (each profile's own "
         "trained threshold decides what is reported, in the module's words), and they pass the same check"),
        ("forms/native_hmmer_preparation_contracts.py", "native_options: three tables per program, the mode owning its "
         "flags, one code for the unknown and the compiler-owned, values returned parsed, checks against the declared "
         "outputs; _settings reads it to record the effective settings"),
        ("forms/sequence_homology_evidence_blast_utility_contracts.py", "validate_blast_utility_operation: typed "
         "fields in one closed branch per program and mode, with the conflicts refused"),
        ("forms/sequence_homology_evidence_blast_vdb_utility_contracts.py", "validate_vdb_utility_operation: seven "
         "exact variants of typed fields for the archive utility"),
        ("forms/sequence_homology_evidence_sequence_masking_contracts.py", "PARAMETERS and _operation: every "
         "parameter of a program and mode named, null when unset, in its native range"),
        ("forms/native_blast_masking_contracts.py", "native_blast_masking_job_schema builds the job's schema from "
         "the same parameter table"),
        ("forms/blast_preparation_job.py", "validate_commission: the numeric parameters of the chosen masking "
         "program only, each in its native range, and program and molecule in agreement"),
        ("forms/native_protein_structure_contracts.py", "a job with no free settings: everything the run does is "
         "in its closed request"),
        ("readers/*_native_blast_standard_database_metadata.py", "the check called again on the job's options to "
         "derive the requested limits"),
        ("tools/native_blast_driver.py", "_validate_input_format reads the two-sequence options with the same "
         "function to find each operand's selected interval"),
        ("records/native_blast_pairwise_*_values.py", "reads the effective options back with the same function"),
        ("tools/native_hmmer_preparation_driver.py", "reads the alimask range back through native_options and "
         "refuses one past the alignment's last column"),
        ("acquisition/native_hmmer_preparation_acquisition.py", "compares the ranges a finished run reports with the "
         "ranges native_options reads from the request"),
    ),
    "leads_to": (
        ("forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py",
         "the job these settings belong to, and the tables of its files"),
        ("forms/lessons/blast_program_context/resolve_blast_program_context/the_program_run_the_program_reported_and_the_geometry_come_from_one_closed_table_of_what_each_program_takes_and_reports_in.py",
         "the table published as what a program declares of itself"),
        ("forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py",
         "the typed-field variant: one parameter table for the check and the schema a model fills, and "
         "narrowing the form to one program and mode"),
        ("forms/lessons/native_hmmer_preparation_contracts/compile_native_hmmer_preparation_job/the_operation_records_the_effective_settings_of_a_run_including_the_defaults_the_command_does_not_carry.py",
         "where the checked settings and the program's defaults are written down as the run's effective settings"),
        ("forms/lessons/native_hmmer_preparation_contracts/parse_ranges/a_selector_that_stays_text_in_the_options_is_parsed_the_same_way_wherever_it_is_read.py",
         "the one free-text setting whose value is itself a list to read"),
        ("forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py",
         "how typed fields become a command, an unset parameter never written"),
        ("forms/lessons/blast_all_vs_all_job/validate_job/a_set_searched_against_itself_in_chunks_of_queries.py",
         "the form that writes its few tokens in code"),
        ("forms/lessons/sequence_homology_evidence_blast_utility_contracts/blast_utility_result_version_for_operation/the_request_decides_the_result_and_every_result_is_held_to_its_request.py",
         "from a checked request to the one result record that answers it"),
    ),
}
