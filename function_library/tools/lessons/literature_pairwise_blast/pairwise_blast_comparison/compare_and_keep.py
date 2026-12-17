LESSON = {
    "topic": "One pairwise sequence comparison run, graded and kept as one step of an Episode, with nothing left to choose",
    "use_when": "an Episode must say how alike two sequences it holds are, by a BLAST program run on the local "
    "resource, and keep the graded result for the answer to rest on",
    "files": ("task.py",),
    "says": (
        "await pairwise_blast_comparison(ctx, program=, query_ref=, reference_ref=, resource_id=, "
        "executable_directory=) takes the two held sequence records, writes each as a FASTA file, builds and checks "
        "the job, runs it on the local resource and waits, grades the one JSON report into the pairwise sheet, and "
        "keeps the grading, a source over the report (its operands are the query and the reference) and the "
        "grading's data-product row, all in one store transaction. Grading and keeping follow the run in the same "
        "step; no model chooses to grade or to keep. ctx must belong to an Episode that declares the service "
        "'job_access'. It returns the outcome form of every tool: 'completed' with the records made and, as result, "
        "the controlled features read from the sheet by code (counts and fractions of paired residues, nothing in "
        "prose); or 'failed' with a code and no records, once: the resource refused the job or its fetch, the "
        "program exited nonzero (the code 'pairwise_blast_program_exit_nonzero', with the last 2000 characters of "
        "its error output kept, a cut on what a failure record keeps that no decision of an Episode turns on), or the report did not grade (the "
        "grading's own code, as category 'grading'). When BLAST reports no alignment the result is completed: the "
        "graded 'no reported alignment' sheet, with coverages 0, is a normal outcome and not a failure: it is "
        "the result an Episode reads for \"nothing reported\". "
        "The program is one of PROGRAM_MOLECULES' five (blastp, blastn, blastx, tblastn, tblastx), which lists the "
        "molecules each takes as query and as subject; this function does not check the request against them or the "
        "resource, so a caller checks the molecules before calling. Residues are upper-cased before writing. "
        "This copy keeps no per-alignment observations and no search row; it keeps the source, the grading and the "
        "product row."
    ),
}
