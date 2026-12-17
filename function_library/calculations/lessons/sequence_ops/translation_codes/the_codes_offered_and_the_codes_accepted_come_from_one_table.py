LESSON = {'topic': 'Offering the choices of an option from the same table that checks the choice, so that what is '
          'offered is always accepted',
 'use_when': 'an Episode must choose one value from a closed set that a calculation also checks (a genetic '
             'code, a mode, a model): how the set shown to the chooser and the set the calculation accepts '
             'are kept the same, and why no default is picked for it',
 'files': ('task.py',),
 'says': 'translation_codes() returns one row for every genetic code the installed Biopython holds in its '
         'table of unambiguous DNA codes: the code number, its names, its stop codons and its start codons. '
         'translate checks its code argument against that same table and refuses any number not in it '
         "('unknown_translation_code'). The list that is shown to a chooser and the check that the "
         'calculation makes are therefore one table, so a code that was offered is never refused and none is '
         'accepted that was not offered. A module that must name the codes in its own check takes them from '
         "this function (the feature translation tool builds its list of valid codes as [row['code'] for row "
         'in translation_codes()], with the comment that translate takes these and refuses any other) '
         'instead of writing the numbers again.\n'
         '\n'
         "The tool that serves it says 'Read the installed NCBI translation tables; no code is selected for "
         "the input.' No row is marked as the default or the likely one: which code fits a stretch (the "
         "organism's table, or the one the gene caller used) is the choosing Episode's decision, made from "
         'what it knows of the sequence, and the rows carry what the choice turns on (the names, and which '
         'codons start and stop). The tool returns the Biopython version with the rows, because the table is '
         'the installed one; a translation made later keeps its own snapshot of the table it used (see the '
         'lesson on translate).\n'
         '\n'
         "Fixed numbers: none; the list is the library's table as installed.",
 'shows': 'from function_library.calculations.sequence_ops import translate, translation_codes\n'
          '\n'
          "offered = {row['code']: row for row in translation_codes()}\n"
          "assert 11 in offered and offered[11]['stop_codons'] == ['TAA', 'TAG', 'TGA']\n"
          "assert all(translate('ATGAAATGA', code=code)['code'] == code for code in offered)\n"
          "assert offered[1]['stop_codons'] == offered[11]['stop_codons'] and 'ATG' in "
          "offered[1]['start_codons']",
 'runs': 'python',
 'seen_in': (('calculations/sequence_ops.py',
              'translation_codes and translate: one table behind the list and the check'),
             ('tools/feature_translation.py',
              'CODES is built from translation_codes() and check_translation_request names the codes to '
              'choose from'),
             ('tools/sequence_homology_evidence_tools.py',
              'the translation.codes tool returns these rows with the Biopython version')),
 'leads_to': (('calculations/lessons/sequence_ops/translate/a_translation_says_what_it_translated_on_which_strand_and_frame_under_which_code_and_refuses_an_unclear_request.py',
               'what a translation keeps of the code it was made under'),
              ('episodes/lessons/gene_annotation/organism_identification/each_option_said_plainly_by_what_it_can_and_cannot_do.py',
               'how an example Episode words each option for its deciding model by what the choice turns on, '
               "as these rows give the chooser each code's names, starts and stops and mark none as the "
               'default'))}
