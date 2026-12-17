LESSON = {'topic': 'Reading one sequence string from a blastdbcmd row through the alphabet parser',
 'use_when': 'an Episode needs one residue string checked and normalised against a declared molecule (dna or '
             'protein) before its length is compared, with invalid input kept rather than repaired',
 'files': ('task.py',),
 'says': 'normalize_blast_utility_sequence_symbols(original, molecule) gives back (normalized, symbol_count). When '
         "the string is accepted, normalized is the parser's sequence and symbol_count its length. When the string "
         'is empty, holds any whitespace, is refused by the parser, or carries a symbol unexpected for the declared '
         'molecule, it gives back the string upper-cased and None for the count; it never repairs or drops symbols '
         'and never raises. Whitespace counts as invalid because each row of the native format is one line with the '
         "whole sequence in one column. Use it when a row's sequence must be judged valid before anything is said "
         'about its length; parse_blastdbcmd_sequences calls it for every row.'}
