LESSON = {
    "topic": "The program that ran, the program the report names and the geometry its alignments are read in are three "
    "separate facts from one closed table of what each program takes and reports in, never merged; a family of jobs "
    "that uses some of the programs declares their molecules and units in one record whose contexts are that table's "
    "own output",
    "use_when": "recording an outside program's run so that later readers know which program made a report, what the "
    "report says it is, and how to read its coordinates, where one executable can report under another name or read "
    "in another program's units; or giving a decider and the readers, for each of several related programs, the "
    "molecule of the query, the kind of database and the unit of every coordinate without running anything",
    "files": ("task.py",),
    "says": (
        "resolve_blast_program_context(execution_program, reported_program, scientific_mode, query_kind, "
        "reference_kind, native_version) checks that six stated facts of one search belong together and gives them "
        "back unchanged with one more, geometry_program: the program whose alignment units and molecule types the "
        "report is read in. The executable and the geometry are kept apart because they differ: psiblast, deltablast "
        "and rpsblast read in blastp geometry, rpstblastn in blastx geometry, and the archive forms (blastn_vdb, "
        "tblastn_vdb) in the geometry of their base program; a reader that only places an alignment asks for the "
        "geometry and never needs to know which executable it was. The table is closed: eleven programs, and one "
        "outside it raises 'blast_execution_program_unsupported' instead of being guessed into one.\n"
        "What is checked, each refusal a ValueError whose text is the reason: the program is in the table; the mode "
        "is pairwise or database; pairwise is asked only of the five plain programs blastn, blastp, blastx, tblastn, "
        "tblastx (with the eleven database programs, the sixteen modes this contract covers); the query kind is one "
        "the program takes (a sequence for every program, also a pssm for psiblast, tblastn and tblastn_vdb, and an "
        "msa for psiblast); the reference kind is the one the program searches (a profile for rpsblast and "
        "rpstblastn, a read or reference form for the archive programs, a sequence for the rest); a version text, "
        "when given, is a non-empty string.\n"
        "The reported program is the name the report carries, and what a program may report is a set of aliases: "
        "tblastn (and tblastn_vdb) with a pssm query reports psitblastn, psiblast with a sequence query may report "
        "psiblast or phiblastp, every other program reports its own name (an archive form its base name). A name "
        "outside the set raises 'blast_reported_program_conflict'. The aliases are taken from reports kept as examples "
        "and from the program's own naming in its source, not guessed. The comparison ignores case but the value kept is "
        "the text as the report wrote it, and a report that names no program stays None: a missing native fact is "
        "kept missing and never filled from the executable. The version text is checked only when its first word is "
        "a program the table knows: then it must be one the run may report, and the reported one when there is one "
        "('blast_native_version_program_conflict'); a version such as '2.15.0+' is kept and not interpreted. The "
        "module's header gives its own reason: it is not an execution or API allowlist and uses no version-number "
        "allowlist; it says what a stated context means and refuses one that contradicts itself, and does not decide "
        "what may be run. A resolved identity does not by itself establish that a report layout is supported, that "
        "the program ran natively, what a profile means, or that a resource is deployed.\n"
        "The adjustment for a family of jobs that uses part of the table. standard_blast_database_program_spec(program) "
        "is the record for the five programs of the standard-database search, in database mode against a sequence "
        "reference, and it adds what those jobs and their readers need: query_kinds (sequence, and pssm for tblastn "
        "only) and the format of each (fasta; scoremat_asn_text), query_molecules (protein for blastp and tblastn, dna "
        "and rna for the rest), database_kind (protein for blastp and blastx, nucleotide for the others), and three "
        "coordinate units: query (aa for blastp and tblastn, else nt), reference (aa for blastp and blastx, else nt) "
        "and alignment (nt for blastn alone, aa for the other four). So blastx has an nt query and an aa reference, "
        "tblastn an aa query and an nt reference, and tblastx counts nt on both sides while aligning in aa. Its "
        "native_program_aliases name what each query kind reports under, and its program_contexts are the resolver "
        "called with that alias, so the record and the resolver cannot disagree on what a run of the family means; "
        "native_version is None, because a version comes from a report and not from a table. admitted_options is "
        "built from the same grammar the option validator uses, so what a decider is shown and what the check accepts "
        "cannot differ. The record says nothing of whether a program is installed or how well it will do: its "
        "docstring is 'declared grammar and coordinate units, never availability or score'. A designer wants this "
        "adjustment where several programs share one job form and differ in what molecule goes in, what database "
        "they need and how coordinates are counted: the differences are written once in the record, whose contexts "
        "are the general table's own output, and the job check (its query kinds and database kind) and the readers "
        "(the query and reference molecule, from the units) take them from there instead of working them out from a "
        "program name again. The general table alone is enough "
        "where only the geometry is needed: the report collection decides whether a query is nucleotide or protein "
        "from the geometry. Not every copy of these facts comes from the one record: the result views keep the three "
        "units again as a plain table (UNITS), the search tool keeps them again as PROGRAM_UNITS (which the pairwise "
        "results reader and the sequence-database calculators read by the geometry), the option validator writes "
        "tblastn's query kinds again inline, and the general table's _QUERIES holds them too; each holds the same "
        "values as the record.\n"
        "The record is the same in the three copies of the contract made for sequence homology, gene context and "
        "evolutionary history evidence; the copies differ only in which reader's metadata registry they ask.\n"
        "Fixed numbers: none is a threshold. The tables (eleven programs, five of them able to run pairwise, five in "
        "the standard-database record) and the units and molecules are facts of the program set, so they take no "
        "decision from an Episode that knows the situation: the Episode chooses the program and the mode, and the "
        "table only says whether that choice describes a possible search and how its report is read."
    ),
    "shows": (
        "from function_library.forms.blast_program_context import resolve_blast_program_context\n"
        "from function_library.forms.sequence_homology_evidence_native_blast_standard_database_contracts import "
        "standard_blast_database_program_spec\n"
        "\n"
        "context = resolve_blast_program_context(execution_program='psiblast', reported_program='PSIBLAST',\n"
        "    scientific_mode='database', query_kind='msa', reference_kind='sequence', native_version='PSIBLAST 2.15.0+')\n"
        "assert context['geometry_program'] == 'blastp'\n"
        "assert context['reported_program'] == 'PSIBLAST'\n"
        "try:\n"
        "    resolve_blast_program_context(execution_program='blastp', reported_program='blastp',\n"
        "        scientific_mode='database', query_kind='sequence', reference_kind='sequence', native_version='BLASTX 2.15')\n"
        "except ValueError as error:\n"
        "    assert str(error) == 'blast_native_version_program_conflict'\n"
        "spec = standard_blast_database_program_spec('tblastn')\n"
        "assert (spec['query_coordinate_unit'], spec['reference_coordinate_unit'], spec['alignment_coordinate_unit']) "
        "== ('aa', 'nt', 'aa')\n"
        "assert spec['query_kinds'] == ['sequence', 'pssm']\n"
        "assert spec['program_contexts']['pssm']['reported_program'] == 'psitblastn'\n"
        "assert spec['program_contexts']['pssm']['geometry_program'] == 'tblastn'"
    ),
    "runs": "python",
    "seen_in": (
        ("forms/blast_program_context.py", "_GEOMETRY and _QUERIES are the closed table; the aliases are worked out "
         "from the program and the query kind; the six facts come back unchanged with the geometry"),
        ("forms/sequence_homology_evidence_native_blast_standard_database_contracts.py",
         "standard_blast_database_program_spec: the record of the five standard-database programs, with molecules, "
         "database kind and units, whose contexts are the resolver's own output; validate_standard_blast_database_job "
         "takes the query kinds from it"),
        ("forms/gene_context_evidence_native_blast_standard_database_contracts.py", "the same record, in the copy made "
         "for gene context evidence"),
        ("forms/evolutionary_history_evidence_native_blast_standard_database_contracts.py", "the same record, in the "
         "copy made for evolutionary history evidence"),
        ("tools/blast_report_collection.py", "_program_context passes the invocation's four facts and the report's own "
         "program and version; _bind_query takes only the geometry to tell a nucleotide query from a protein one"),
        ("readers/*_native_blast_standard_database_metadata.py", "reads the query and reference molecule from the "
         "record's coordinate units, and builds the expected context with the resolver"),
        ("readers/*_native_blast_standard_database_result_views.py", "UNITS: the same three units kept again as a plain "
         "table"),
        ("tools/blast_search.py", "PROGRAM_UNITS: the same three units kept again, read by the pairwise results reader "
         "and the sequence-database calculators by the geometry"),
    ),
    "leads_to": (
        ("forms/lessons/blast_analysis_kind/derived_analysis_kind/a_kind_that_decides_how_a_result_is_read_is_"
         "declared_and_read_again_and_a_saved_context_is_resolved_again.py",
         "the path by which this context is saved with a search and resolved again by every reader, and how strict "
         "each reader is"),
        ("forms/lessons/sequence_homology_evidence_native_blast_standard_database_contracts/validate_standard_blast_database_options/a_programs_settings_are_checked_against_a_table_by_program_and_mode_with_a_refusal_for_each_kind_of_fault.py",
         "the options table the record's admitted options come from"),
        ("forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py",
         "the job check that takes its query kinds from the record"),
    ),
}
