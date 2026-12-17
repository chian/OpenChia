LESSON = {'topic': 'Adding a kind of data product: the closest EDAM data type and format that is not obsolete, with '
          'the reason written beside it',
 'use_when': 'a new kind of result must be labelled so that a step can require it, and you have to choose '
             'how it is typed and formatted in an established vocabulary',
 'files': ('task.py',),
 'with': ('record_product',),
 'says': 'A kind is one entry of KINDS: a name, an EDAM data type, an EDAM format and a phrase in words. '
         "record_product raises ValueError('data_product_kind_unknown:<kind>') for a kind that is not in "
         'KINDS, so a new kind is added to KINDS.\n'
         '\n'
         "The terms of KINDS were taken from EDAM's own release file (EDAM.tsv), and only terms that are not "
         'obsolete. The entries take the closest term that is true of what the file holds, and each entry '
         'has a comment saying why it is that one and which nearer-looking terms were set aside and why. The '
         'entries show the reasoning:\n'
         '- A term for what the thing is, not for where it sits: a hit-metadata record with no positions is '
         'a protein report (data_0896), not sequence features, which are positional; the ligand answer of a '
         'structure model is protein features (data_1277) because it gives positions in the sequence, and is '
         'not a protein-ligand complex because it is not a structure.\n'
         "- A broad term where nothing narrower is true: a graded sheet is a 'Report' (data_2048), a "
         "similarity matrix of pair scores is a 'Matrix' (data_2082) because the distance-matrix term means "
         "evolutionary distance, taxonomy results are 'Taxonomy' (data_3028) because the closer terms name a "
         'group or are obsolete. Say that the term is a placeholder and why no closer one was taken.\n'
         '- A format that is true of the bytes: columns aligned by whitespace are not tab-separated, so TSV '
         'would mislabel them and the general text format is used; tab-separated files get TSV. A transfer '
         'form (a gzip of a structure file) belongs in the settings, not in the format.\n'
         '- Where EDAM has no term for the thing, take the term of what it holds and say so: a BLAST '
         'database is typed as the protein sequence set it holds, in TAR (the archive its files are packed '
         'in), and the Infernal tables, which EDAM has no format for, carry the general text format.\n'
         '- A term that was not looked up again is said not to have been, in the comment, and no closer term '
         'is claimed: the entries for the RNA family scan kinds, the co-folding scores and the gene calls '
         'carry such a note.\n'
         '\n'
         'Several kinds may share one EDAM data type and format and differ only in name: the domain table '
         'and the per-sequence table of one profile scan are two kinds with the same data type and the same '
         'format, and the report of that scan is a third kind with the same data type and another format. '
         'What a step requires (require_product) is compared on the kind, never on the EDAM terms.',
 'shows': 'from function_library.records.data_products import KINDS\n'
          '\n'
          "data, form, words = KINDS['profile_scan_results']\n"
          "assert data == KINDS['profile_scan_sequence_hits'][0]\n"
          '# the same data type, three kinds: a step can ask for one and refuse the others\n'
          "assert len({KINDS[k][1] for k in ('profile_scan_results', 'profile_scan_sequence_hits', "
          "'profile_scan_report')}) == 2\n"
          "assert all(d.startswith('http://edamontology.org/data_') and "
          "f.startswith('http://edamontology.org/format_') for d, f, _ in KINDS.values())",
 'runs': 'python',
 'leads_to': (('records/lessons/data_products/record_product/a_made_thing_is_one_typed_row_with_its_provenance_passed_and_asked_for_by_reference.py',
               'the row a kind labels: what else it records of where a thing came from, how code writes it '
               "through the tool's store, and how it is passed and asked for by reference and kind"),)}
