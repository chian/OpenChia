LESSON = {'topic': 'A mapping is one directory in and one directory out: staged inputs checked beforehand, every '
          'native output kept as it came, rows read from it, and limitations carried with the result',
 'use_when': 'putting an outside program that turns sequences into placements (a mapper, an aligner) behind '
             'one tool of an Episode: what the tool stages, what the reader returns, what is kept, what is '
             'read from it afterwards, and what the result says about what it does not show',
 'files': ('task.py',),
 'says': "The path, from the Episode's request to what it is shown:\n"
         '1. The tool checks the request before any file is made: the preset must be one the design lists '
         'and every option in range (settings in the values module raises for an unknown preset or option, a '
         'value that is not an integer, or a flag that is not true or false; a switch that can only be '
         "turned on, homopolymer compression, refuses false instead of leaving the preset's own setting in "
         'place). The settings it returns say what was overridden, what the program is asked for regardless '
         '(base alignment with CIGAR and cs, unpaired fragments, no use of read qualities), and that every '
         "option left unset is the installed program's preset default and not the host's. A quirk of the "
         'program is disclosed and not rewritten: with max_secondary 0 the program turns secondary output '
         "off and restores the preset's internal best count, even when the request says secondary true, and "
         'the settings record this effect.\n'
         '2. The tool stages one directory: queries.fasta and references.fasta, with the stable subject ids '
         "of the host as headers (never the program's titles, so identical titles never merge), and "
         'operands.sqlite with the role, id and length of each. Only nucleotide operands are staged; a '
         'protein or a symbol outside the nucleotide alphabet is refused before the program is started. The '
         'same entity may be both a query and a reference; it is then two operands in two roles.\n'
         '3. run_mapping runs version, help, index (skipped when the cache holds the index) and map as local '
         'jobs in that directory and returns a NativeMapping: the directory (path(name) gives a file inside '
         'it) and a metadata record. close() removes the directory. Every native file is kept as the program '
         'wrote it: the PAF, the standard error of each phase, the version and help text. See the lessons on '
         'the cache and on a run that is cut short for what is inside.\n'
         '4. project_output reads the PAF into placements.jsonl and projection-errors.jsonl (lesson on it). '
         "The placements keep the program's local coordinates of each operand: they are not a map back to "
         'the original extraction or assembly.\n'
         '5. The tool decides whether the run is complete (the mapping phase ran, the code is 0, no resource '
         'failure, a placement file exists, no refused row) and grades each placement and sums up each '
         'query, passing that completeness to the sum of the query so that a run that did not finish is not '
         "read as one that did; it saves the staged FASTA files, the program's own output and error files "
         'and the refused-row file as artifacts, and publishes a source that names the exact query selection '
         'and the reference operands, for a result with no placement as well as one with placements; unless '
         'the run was cut short by a resource limit, it also publishes a summary observation of the count of '
         'placements, which names the library: zero placements is an observation of what was searched and '
         'not a statement of absence.\n'
         "Why the result carries its limitations (the list in the metadata): the program's placements are "
         'heuristics and the design keeps that explicit so a placement does not become a biological verdict; '
         'what the Episode concludes from placements (error against real difference, bias of the reference, '
         "repeats) is the Episode's own work, and the mapping adds no consensus or variant verdict and earns "
         'no credit by being run.\n'
         'Use this shape for any outside program whose result is a list of rows about inputs you gave it: '
         'stage inputs under names you chose, keep everything it wrote, read it into rows with a place in '
         'the original, grade each row and say whether the run finished, and send its limitations with the '
         'result. It is not for a program that answers in one number or whose output is read whole.',
 'with': ('NativeMapping',),
 'seen_in': (('tools/sequence_homology_evidence_tools.py',
              '_native_mapping_async stages the directory and calls run_mapping; _retain_mapping_grading '
              'decides completeness and grades; _publish_mapping stores the files and publishes the source '
              'and its placements'),
             ('records/read_mapping_values.py',
              'settings, PRESETS, PARAMETERS, PARAMETER_RANGES: what a request may say, and the '
              'native_option_effects it discloses'),
             ('readers/read_mapping.py',
              'run_mapping and NativeMapping: the commands, the metadata and its limitations; project_output '
              'reads the rows'),
             ('grading/minimap2_grading_inputs.py',
              'the strict reader of a PAF row, and the sheet of a placement'),
             ('grading/minimap2_grader.py',
              'grade_minimap2_placement and calculate_minimap2_query_scores grade each placement and sum up '
              'each query'),
             ('jobs/sequence_homology_evidence_local_jobs.py', 'the local job each phase runs as'),
             ('readers/alignment_site_inputs.py',
              'extract_minimap2_reference_sites reads a kept row again at chosen reference positions')),
 'leads_to': (('readers/lessons/read_mapping/project_output/what_the_program_finished_is_kept_and_what_failed_is_recorded_with_its_place.py',
               'How the rows are read with their place in the file, what is written when a row cannot be '
               'read or names an operand that was not staged, and what is kept when the run is cut short.'),
              ('readers/lessons/read_mapping/run_mapping/the_program_is_named_by_its_bytes_and_a_derived_index_by_everything_that_made_it.py',
               'How the program is named by the digest of its bytes at every run and the reference index is '
               'cached under a key of everything that made it, checked again before reuse.'),
              ('records/lessons/read_mapping_values/settings/the_options_given_to_an_outside_program_are_checked_against_one_table_of_its_own_ranges_and_passed_on_as_given_with_its_own_effects_said.py',
               "How the request's preset and options are checked against one table of the program's own "
               'ranges and refused by field, and how a quirk such as a secondary cap of zero is said beside '
               'the request rather than rewritten.'),
              ('grading/lessons/minimap2_grader/calculate_minimap2_query_scores/one_query_summed_up_without_reading_absence_or_independence_into_it.py',
               "How each query's placements are summed without counting a position twice, and how the "
               'completeness decided in step 5 keeps zero placements from being read as absence.'))}
