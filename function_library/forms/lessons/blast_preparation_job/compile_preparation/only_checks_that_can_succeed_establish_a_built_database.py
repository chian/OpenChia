LESSON = {'topic': "A built database is established by the build's exit status, the native summary matching the "
          "input's counts, and every file being present; a check that cannot succeed is not a step",
 'use_when': "choosing the steps that show an outside program built what was asked, when the program's own "
             "integrity checker is unreliable in the installed version, or when the input's counts are known "
             'before the run',
 'files': ('task.py',),
 'says': 'The plan of a database build has two steps: makeblastdb, then blastdbcmd -info, whose summary line '
         'gives the number of sequences and of letters. There is deliberately no blastdbcheck step: the '
         'bundled BLAST+ reports a caught exception for every valid database, whichever database version and '
         'option is used, so the step could never succeed and would make every build fail. What establishes '
         "a database is three facts the receipt reader checks together: every step returned 0, the summary's "
         'sequence and letter counts equal the records and residues that describe_fasta counted from the '
         "input before launch (they are recorded in the plan's input), and every file of the database is "
         'present (the single set of three files for the molecule, or the alias file together with at least '
         'one numbered volume, each volume found in the listing having all three files), each with the same '
         "size in the receipt and in the resource's listing. A masking plan has one step, and its facts are "
         "the output present and parsed, masked residues not above the input's, and for a masked FASTA the "
         'same record and residue counts as the input. Take the lesson for any outside program: put the '
         'evidence of success in what can be counted against what was supplied, and leave out a check that '
         'has been shown to fail on good output rather than keep it and teach the Episode to ignore it. A '
         'step that follows a failed one is recorded as not run, and the reader calls the product failed '
         'when a step returned nonzero, and incomplete when steps never ran though none failed before them '
         'and no other fact contradicts the plan.',
 'seen_in': (('readers/blast_preparation_receipt.py',
              'evaluate: the facts that make a product usable, and the three states'),
             ('tools/blast_preparation_driver.py',
              'the INFO pattern reads the summary line; the steps after a failed one are written as not run'),
             ('forms/blast_preparation_job.py',
              'describe_fasta supplies the counts the summary is compared with')),
 'leads_to': (('forms/lessons/blast_preparation_job/compile_preparation/what_is_known_before_launch_names_the_product_and_is_what_the_build_is_checked_against.py',
               'the whole preparation these checks close: the input counted and refused before launch, the '
               'counts held in the plan, and the product named by a digest of the input, the kind and every '
               'option'),)}
