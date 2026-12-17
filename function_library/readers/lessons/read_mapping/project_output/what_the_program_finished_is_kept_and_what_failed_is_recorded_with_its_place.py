LESSON = {'topic': 'What an outside program finished is kept: a row that cannot be read goes to an error file with '
          'its place, a run killed by a limit keeps the rows it completed, and how the run ended is recorded '
          'without inventing an exit',
 'use_when': 'wrapping an outside program that writes many independent rows as it goes, under memory and '
             'scratch limits and cancellation: what to keep when one row is malformed or names something '
             'that was not given, what to keep when the program is killed or returns nonzero, what raises '
             'and what comes back as a value, and how to record an exit that cannot be known',
 'files': ('task.py',),
 'says': "When a program's output is a list of independent rows, a row it completed is an observation on its "
         'own, so nothing that goes wrong elsewhere takes it back. Each row that cannot be read is refused '
         'alone and kept with its place in the original file; a run that is cut short keeps the rows it had '
         'finished; and the result says how the run ended as exactly as the record allows, leaving unknown '
         'what is not known.\n'
         "Reading the rows (project_output). The program's PAF file (mappings.paf) is streamed from disk one "
         'line at a time. Every line, good or bad, first gets a locator: its line number and the byte '
         'offsets where it starts and ends, counted over raw bytes. Then it is read by the shared row reader '
         '(parse_paf_line, which drops the raw line and the issues list: the raw line stays in the original '
         'file and long alignment strings are not copied again), and checked against the table of staged '
         'operands (operands.sqlite: role, stable subject id and length of each query and reference that was '
         "given): the query's name and length and the reference's name and length must each be an operand "
         'staged in that role with that length, else the row is refused as '
         "'native_paf_operand_identity_mismatch' naming the role and subject. The staged names are the ids "
         "the caller chose, never the program's titles, so this check is one the program cannot make for "
         'itself: a row that names something else was not about what was given. A row read is written to '
         'placements.jsonl as its locator and fields; a row refused is written to projection-errors.jsonl as '
         "its locator, code and detail, and the loop goes on to its siblings. The reader's tag errors are "
         "mapped to one category, 'invalid_native_paf_row', with the precise code in the detail; other "
         'structural refusals keep their own code. Only ContractError is caught: an error of any other kind '
         'is a fault of the code and goes up. The original file is never altered.\n'
         'The endings of a run (run_mapping), each handled on purpose:\n'
         "- It raises when nothing could be observed: no executable configured ('minimap2_not_configured'), "
         "a configured path that is no file ('minimap2_executable_missing'), a version command that returns "
         "nonzero ('minimap2_version_unavailable', with its return code and standard error), these three "
         "with phase 'local_preflight'. These raise as well, since no row exists yet: settings or a thread "
         'count out of range and a cache directory not bound (each a ContractError), and a resource kill or '
         'scratch refusal before the mapping step (at version, help, index, or while a cached index and its '
         'saved output are copied in). The return code of the help command is not looked at.\n'
         '- A program that ran and returned nonzero comes back as a value. An index step that returns '
         "nonzero, or returns zero without writing the index, returns at once with phase 'native_index', its "
         'return code, commands and settings, and nothing to project (that result has no index section, no '
         'resource_failure and no limitations). A mapping step that returns nonzero still has whatever it '
         "wrote projected, and the result's return code says what the program returned.\n"
         '- A mapping step killed for going over a resource limit is caught by its one code, '
         "'local_job_resource_limit' (any other error goes up), recorded as resource_failure with its code, "
         "phase and the job runner's own record of the kill, and the PAF rows already written are still "
         "projected. The return code is then taken from the runner's record in this order: the program's own "
         "return code when the runner recorded it apart from the wrapper's (a killed wrapper does not say "
         'what the program returned); the exit status when the service says it exited normally; the negative '
         "of the signal when it was killed or dumped, read from a number or else from the signal's name; and "
         'None otherwise, because an exit that is not known must not be presented as a known signal.\n'
         'A result that reached the mapping step carries, beside the commands, the record of each local job, '
         "the executable's digest, the program's version text and the effective settings, a list of "
         'limitations so a row is not read as more than it is: placements are heuristic and not orthology or '
         'function; no placement is not absence; the ranking of secondary placements is not independence of '
         "molecules; the program's mapping quality is unreliable for an index of several parts; staging in "
         "FASTA keeps the symbols and does not use FASTQ qualities; the preset's unset defaults depend on "
         "the program's version.\n"
         'The projection runs in a host thread. If the call is cancelled meanwhile, run_mapping waits for '
         'the projection to finish before it unwinds, because the directory it reads and writes must not be '
         "removed under a thread still using it; the projection is purely local and ends. The program's "
         'limits are enforced by the job runner; the projection is a separate resource boundary those limits '
         'do not bound.\n'
         "What the caller does with it: the tool marks a call 'partial' with the refused rows' count and "
         'source as feedback when any row was refused, and turns a nonzero code or a resource failure into '
         "'partial' when some placements were reported and 'failed' when none were. It counts the run "
         'complete only when the mapping phase ran, the code is 0, there is no resource failure, the '
         'placement file exists and no row was refused, and it passes that completeness to the sum of each '
         'query, so a run that did not finish is not read as one that did; a run cut short by a limit '
         'publishes no count of placements as a summary of what was searched.\n'
         "Use this shape wherever an outside program's output is read row by row: give each row its place "
         'before reading it, read what can be read, write what cannot as a refusal with its place, check '
         'each row against what was given, keep the rows finished before a kill, and say how the run ended. '
         'It does not fit output that is one whole object, where there are no siblings to keep and a '
         'cut-short file is simply unusable.\n'
         "Fixed numbers: none is chosen here. The limits are the caller's policy and the exit-status "
         "arithmetic is the operating system's.",
 'with': ('run_mapping',),
 'shows': 'import json\n'
          'import sqlite3\n'
          'import tempfile\n'
          'from pathlib import Path\n'
          'from function_library.readers.read_mapping import project_output\n'
          '\n'
          'directory = Path(tempfile.mkdtemp())\n'
          'with sqlite3.connect(directory / "operands.sqlite") as operands:\n'
          '    operands.execute("CREATE TABLE operands(role TEXT,subject_ref TEXT,length INTEGER,PRIMARY '
          'KEY(role,subject_ref))")\n'
          '    operands.execute("INSERT INTO operands VALUES(\'query\',\'read1\',12)")\n'
          '    operands.execute("INSERT INTO operands VALUES(\'reference\',\'ref1\',20)")\n'
          'good = '
          '"read1\\t12\\t0\\t10\\t+\\tref1\\t20\\t5\\t14\\t8\\t10\\t60\\ttp:A:P\\tNM:i:2\\tnn:i:0\\tcg:Z:5M1I4M\\tcs:Z::5+a:2*ga:1\\n"\n'
          'other_length = good.replace("\\t12\\t0", "\\t13\\t0", 1)\n'
          '(directory / "mappings.paf").write_text(good + other_length + "not a row\\n" + good)\n'
          'project_output(directory)\n'
          'read = [json.loads(line)["line_number"] for line in (directory / "placements.jsonl").open()]\n'
          'refused = [json.loads(line) for line in (directory / "projection-errors.jsonl").open()]\n'
          'assert read == [1, 4]\n'
          'assert [row["line_number"] for row in refused] == [2, 3]\n'
          'assert refused[0]["code"] == "native_paf_operand_identity_mismatch" and refused[0]["row_start"] '
          '== len(good)\n',
 'runs': 'python',
 'seen_in': (('readers/read_mapping.py',
              'project_output: the locator, the identity check against operands.sqlite and the two output '
              'files; run_mapping: what raises, the nonzero index and mapping endings, resource_failure and '
              "the order a return code is taken from the runner's record, the limitations, and the "
              'projection shielded from cancellation'),
             ('records/read_mapping_values.py',
              'parse_paf_line and _paf_error: the shared reader of one row and the one category its tag '
              'errors are mapped to'),
             ('grading/minimap2_grading_inputs.py',
              'parse_minimap2_paf_row is the strict reader of one row that parse_paf_line calls'),
             ('jobs/sequence_homology_evidence_local_jobs.py',
              'run_local_job_async is the blocking job each step runs through, all under the same policy, '
              'and raises local_job_resource_limit; check_scratch_budget raises the same code before a copy'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              "AcquisitionError carries the code, phase, diagnostic and the runner's record that run_mapping "
              'reads'),
             ('tools/sequence_homology_evidence_tools.py',
              "the tool call turns refused rows, a nonzero code and resource_failure into 'partial' or "
              "'failed' feedback; _retain_mapping_grading decides completeness; _publish_mapping publishes "
              'the refused rows as their own source and leaves out the summary count of a run cut short')),
 'leads_to': (('readers/lessons/read_mapping/run_mapping/staged_inputs_in_and_a_directory_of_everything_the_mapping_made_out.py',
               "The whole path from the Episode's request to what it is shown (staging, the index, grading "
               'each placement, publishing), of which reading the rows is one step.'),
              ('grading/lessons/minimap2_grading_inputs/parse_minimap2_paf_row/reading_one_mapped_placement_row.py',
               'What makes one row refused (broken structure, or intervals and base path that do not agree) '
               'and which odd optional values are kept on the row as an issue instead.'),
              ('grading/lessons/minimap2_grader/calculate_minimap2_query_scores/one_query_summed_up_without_reading_absence_or_independence_into_it.py',
               "How the completeness decided from this run's ending reaches the sum of each query, so a run "
               'cut short or with refused rows is never read as one that found nothing.'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/LocalJobPolicy/the_limits_are_the_callers_memory_and_scratch_and_a_variation_decides_whether_a_missing_one_is_filled.py',
               'Where the memory and scratch limits that stop a mapping step come from, who sets them, and '
               "how the job's directory is watched while it runs and checked before a copy."))}
