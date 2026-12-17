LESSON = {'topic': 'Gene findings under different genetic codes are alternatives, never added: which code a sequence '
          "reads under is compared by the finder's summed gene score",
 'use_when': 'a tool can be run under several settings of which only one can be true of the whole sequence '
             '(its genetic code, like its organism), and runs under the different settings must not add up; '
             'choosing a measure to compare such readings that breaking genes into pieces cannot inflate',
 'files': ('credit.py', 'task.py'),
 'says': "Besides its reader, importing prodigal_calls enters ALTERNATIVES['prodigal_feature_call_sheet']: "
         "from a kept call sheet (prodigal_call_sheet's result) it gives {'dimension': 'genetic_code', "
         "'value': the code the run was made under, 'support': the sum (math.fsum) of the finder's score of "
         "every gene it called, 'stands_for': the codes of the sheet's stands_for_codes}. That is why the "
         'call sheet carries code and stands_for_codes. In the sheet of feature calls '
         '(feature_candidates.held_readings) tests of one sequence under different values of a dimension are '
         'alternatives: the value with the most support is held, and the tests under any other stay listed '
         'and add to no score and no credit. The reason: a genome cannot shift codes, so, like its organism, '
         'it cannot have two; credit is gained under one code or another, never for a different code on top, '
         'and other codes should not bring enough credit to make a change of code happen on a very short '
         "run. Why the summed score, from the code's comment: the finder places its genes so that this sum "
         'is the highest it can reach under the code, so the sums under two codes say under which code the '
         'sequence reads better as genes; the number of genes and their confidences do not, because a code '
         "that is not the sequence's breaks its genes into pieces, each called with confidence. Measured on "
         'the Bacteroides thetaiotaomicron VPI-5482 chromosome (6,260,361 letters, code 11): summed score '
         '642,678 under code 11, 615,723 under 1, 563,351 under 4 and 25, 431,057 under 2; the summed '
         'confidence put code 2 first (9,595 genes, 8,973.3) and the letters in genes put codes 4 and 25 '
         'first (they read on through TGA). Only the summed score, which pieces cannot inflate, put code 11 '
         'first. The organism weighs in through stands_for: the sheet of feature calls counts a test for (1 '
         "+ s) / (1 + m) of itself, s the organism's support of a code the test stands for and m its highest "
         "support of any code (reading_share), and multiplies both this support and every statement's bit by "
         'it, because the genetic code should not be easy to overturn from the sequence alone, and the '
         'difference should be about the same whatever the size of the genome. stands_for '
         "(tools/prodigal_gene_calls) lists the code and the codes the run's mode cannot take that translate "
         'as it does; on a sequence too short to train on, the pre-trained models take only codes 4 and 11, '
         "so the run under 11 is the tool's reading for the standard code 1. The circumstance is a reading "
         'that holds for the whole sequence and cannot be two at once; where several runs can all be true '
         'together (two searches of different databases), their statements add as usual. There is no fixed '
         "number here: the support is the finder's own score.",
 'with': ('read_call_sheet',),
 'leads_to': (('grading/lessons/feature_candidates/held_readings/one_reading_of_the_whole_sequence_weighed_by_the_organism.py',
               'how the sheet of feature calls holds the best-supported code, sets the tests under the '
               "others aside, and weighs each test by the organism's share"),
              ('episodes/lessons/gene_annotation/feature_calling/simple_coherence_with_the_organism_and_with_parts.py',
               'the Episode in which the code is held against the organism, with every code its length can '
               'take offered, the expected first'),
              ('grading/lessons/infernal_calls/infernal_call_sheet/a_converter_turns_one_graded_result_into_calls_and_claims_of_a_candidate_table.py',
               "a sibling converter whose runs are not alternatives: an RNA family scan's statements add as "
               "other tests' do"))}
