LESSON = {'topic': 'Reading what a BLAST database says about itself, keeping each value with where it was read and '
          'its unit',
 'use_when': 'an Episode needs the title, sequence count, residue count, creation date, format version or '
             "file names of a local BLAST database, read from the tool's information text or its JSON "
             'metadata, without treating them as proof the database is sound',
 'files': ('task.py',),
 'says': 'parse_blast_database_inspection(content, *, occurrence=, operation=, database_binding=, outcome=) '
         "reads the output of blastdbcmd in its 'info' mode (text) or 'metadata' mode (JSON) and gives back "
         "one validated 'DatabaseInspection' record: a list of native fields, each holding its value, unit "
         "('sequences', 'nt', 'aa', 'text', 'version', 'paths', 'bytes'), the exact text it was read from, "
         'and its line number or JSON pointer; a field that could not be read keeps value None with a '
         "missing reason. Checks and failures are recorded beside, and completeness is 'complete', 'partial' "
         "(some field read) or 'unknown'. Use it to learn a database's size and kind; parse success says "
         'only that the text was read and is never a finding that the database is intact. In the JSON form '
         'duplicate members and every damaged or cut member are kept as found, never repaired, and a '
         "document whose version is not '1.2', that lacks a required member, or whose molecule is not "
         'Nucleotide or Protein is recorded as a failure. A count or molecule that appears twice with '
         "different values, or whose unit disagrees with the operation's molecule, is a recorded conflict "
         'and never overwritten by the later one. Format version 4 or 5 is accepted and any other is a '
         "recorded 'incompatible_database_format' failure; this is a validity range of the format the later "
         'steps read, not a choice an Episode makes. It raises ContractError on the same context mismatches '
         'as the other readers of this family (wrong program or mode, wrong output file, database key '
         'mismatch, vdb database).'}
