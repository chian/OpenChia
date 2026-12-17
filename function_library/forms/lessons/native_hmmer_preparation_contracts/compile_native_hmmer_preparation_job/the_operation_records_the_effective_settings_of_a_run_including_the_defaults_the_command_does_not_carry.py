LESSON = {
    "topic": "The operation recorded with a run holds the effective settings, the defaults a program applies "
    "without being told as well as the options that were passed",
    "use_when": "a run's record must say what the run did (for a later calculation or check to read), when the "
    "command line carries only the options the caller chose and the program fills in the rest itself",
    "files": ("task.py",),
    "says": (
        "Besides the command, compile_native_hmmer_preparation_job returns an 'operation': the program, the mode, "
        "the engine version and 'settings'. _settings builds the settings from three layers: first the defaults "
        "the code writes for the program (for alimask and hmmbuild: --symfrac 0.5, --fragthresh 0.5, --wid 0.62, "
        "seed 42, --fast unless --hand, and --wpb unless another weighting is chosen; for hmmbuild also the "
        "calibration numbers, --esigma 45, --eid 0.62, --eent unless another entropy weighting is chosen, and "
        "BLOSUM62 in the single-sequence mode when no matrix file is given; for hmmemit seed 0, -N 1 in the "
        "sampling modes, and in profile sampling -L 400 and --local (unless another profile mode is chosen); for hmmsim its calibration numbers, "
        "-N 1000, -L 100, a tail schedule of one point, and --fs unless another alignment mode is chosen; for "
        "makehmmerdb bin length 256, suffix-array rate 8 and block size 50; for hmmconvert the '3/f' revision "
        "unless it is the HMMER 2 mode), then the options that were passed "
        "(these replace the defaults), then the flags the mode selects, set true; the input and output "
        "formats and a positional key are added by the compile. The command line is not given the defaults; "
        "only the option tokens, the mode's flags and the compiler's own flags. So the settings are a "
        "description of the run, not an instruction to the program, and what they say is read back by the "
        "calculations that need the effective values (the alimask preflight reads the alphabet and range from "
        "them). One default is deliberately left out: the program's thread count can resolve to the cores "
        "available, so the compile records '--cpu' only when the caller gave it or set HMMER_NCPU in the "
        "environment ('No invented count'). Use this design when a result depends on a value the program "
        "chose by default: record it with the run, from the one place the code states the default, rather "
        "than leave a later reader to guess; and do not record a default that depends on the machine. "
        "These default numbers describe what the program does when not told; none takes a choice from an "
        "Episode, since a caller's option always replaces the default."
    ),
    "shows": (
        "from function_library.forms.native_hmmer_preparation_contracts import _settings\n"
        "\n"
        "job = {'program': 'hmmemit', 'mode': 'sample_profile', 'options': ['-N', '3'], 'operands': [],\n"
        "       'outputs': [], 'environment': {}}\n"
        "settings = _settings(job)\n"
        "assert settings == {'--seed': 0, '-N': 3, '-L': 400, '--local': True, '-p': True}\n"
        "job = {'program': 'hmmbuild', 'mode': 'build_alignment', 'options': [], 'operands': [], 'outputs': [],\n"
        "       'environment': {'HMMER_NCPU': '4'}}\n"
        "assert _settings(job)['--cpu'] == 4 and _settings(job)['--seed'] == 42\n"
        "job['environment'] = {}\n"
        "assert '--cpu' not in _settings(job)"
    ),
    "runs": "python",
    "seen_in": (
        ("tools/native_hmmer_preparation_driver.py", "the alimask preflight reads the alphabet and the range from "
         "the operation's settings; the bundle records the operation and checks it against a new compile"),
        ("forms/native_hmmer_preparation_contracts.py", "recorded_operation_matches_compiled compares the "
         "recorded operation, settings included, with a new compile"),
    ),
    "leads_to": (
        ("forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py",
         "how the recorded operation is checked against a new compile"),
    ),
}
