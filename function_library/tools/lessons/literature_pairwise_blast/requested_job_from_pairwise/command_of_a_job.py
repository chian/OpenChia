LESSON = {
    "topic": "A pairwise sequence comparison written as a checked job before it is run as a command",
    "use_when": "an Episode compares one query sequence with one subject sequence by a BLAST program and the command "
    "must come from a form that is checked first (the program, the two files, the options, where the report goes)",
    "files": ("task.py",),
    "says": (
        "requested_job_from_pairwise(job) checks a job form and gives back {argv, environment, blast_pairwise}: the "
        "command as a list (the executable, the options, -query file, -subject file, -outfmt 15 and -out the report "
        "path), the environment, and the checked job beside it. The form names the program, the executable with "
        "its hash, exactly two operands (one query_sequence and one subject_sequence, each an absolute FASTA path "
        "with its hash and size), the record bindings, the options, and the report's path inside the job's own "
        "folder. It raises ValueError with a code when the form does not fit (a missing or doubled role, an "
        "environment name the command builder owns, a bad option, a report path that is absolute, climbs out of the folder or is reserved). The report format is "
        "always -outfmt 15, the native JSON report, which is the one report the grading reads; the form allows only that format. Each operand binds record ordinal 0, the first record of its file."
    ),
}
