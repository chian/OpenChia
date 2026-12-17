LESSON = {'topic': 'The self-contained program that carries out a BLAST preparation plan on any resource and reports '
          'only facts',
 'use_when': 'a database build or a masking of sequences must run on a resource that has Python and the '
             'BLAST programs but none of this library, and the result must be judged afterwards by code that '
             'sees only a receipt',
 'files': ('task.py',),
 'says': "The file is staged with a plan beside the input and run as 'python blast_preparation_driver.py "
         "plan.json'; main(argv) is its entry. It uses only the standard library so it runs the same on a "
         'local resource and on a cluster. It decides nothing: it verifies the staged input against the '
         "plan's size, sha256 and record and residue counts, runs the plan's steps in order (after one step "
         "returns nonzero, the later steps are written as not run), and writes one receipt, 'receipt.json', "
         "last and atomically, holding each step's return code, every produced file with its size and "
         "sha256, the database summary of the 'info' step (sequences, letters, unit) and, for a mask, the "
         'masked residues counted from the produced output. Whether those facts make the product usable is '
         'decided afterwards by code that reads the receipt. Exit status is 0 when every step returned 0, 1 '
         'when a step did not (the receipt is still written), and 2 when the plan or staged input is not '
         'what the plan states, in which case no step runs and no receipt is written. A program that cannot '
         'be started is recorded with return code 127. These exit codes and the one-megabyte read block are '
         "the program's own conventions, not choices an Episode makes."}
