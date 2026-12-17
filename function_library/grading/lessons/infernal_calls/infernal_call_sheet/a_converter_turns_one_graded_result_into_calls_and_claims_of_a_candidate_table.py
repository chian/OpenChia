LESSON = {'topic': 'A converter turns one graded tool result into calls and claims of a candidate table: the graded '
          'RNA family scan into statements of features, one per hit kept, each a type at a location with the '
          'ends the hit is not cut off at',
 'use_when': "a tool's graded result (here a covariance-model scan, Infernal cmscan against Rfam) is to be "
             'read as statements of which features a sequence holds, beside those of other tools; deciding '
             'what one hit of such a scan states, which of its ends it claims, which hits are left out, '
             "which of the code base's types its families stand for and what value it carries; adding a new "
             "tool's converter to the sheet of feature calls",
 'files': ('task.py', 'credit.py'),
 'with': ('hit_statement', 'read_call_sheet'),
 'says': 'The point. A converter takes one graded result of a tool and turns it into statements about the '
         'features of the sequence the tool was run for: each statement a type, a strand, positions and the '
         'ends it claims, with one value from 0 to 1. A statement that claims both ends is a feature call; '
         'one that claims one end or none is a claim (feature_candidates). The converter keeps every fact of '
         'each statement in a call sheet of its own, and hands the sheet of feature calls one row per '
         'statement through the reader it enters into READERS when it is imported ((sheet name, covers, '
         "rows)), with the weight of its family of technique in SHEET_WEIGHT. The library's three converters "
         "share this shape and differ in what one statement of their tool says: a gene finder's gene is a "
         "coding sequence with its ends (prodigal_calls); a database search's local alignment is a part of a "
         'feature, and its hits are sorted into claims by what they indicate (blast_claims); a hit of an RNA '
         'family scan is a whole structured RNA (infernal_calls, below).\n'
         '\n'
         'What a hit states. infernal_call_sheet(grading, family_types, searched_mapping=None) reads the '
         'rows of the kept scan sheet (rna_family_scan_sheet, one row per hit) and makes one statement per '
         "hit it keeps (hit_statement), in the order of rank. The module's reason: a covariance model is "
         'fitted to the whole of a structured RNA, so a hit states the RNA itself, where it starts and where '
         'it ends, which makes it a feature call, unless Infernal marks the hit cut off by an edge of the '
         "searched sequence (truncation 5', 3' or 5'&3'). A hit claims an end only where it is not cut off. "
         "Its 5' end is the lower position on the '+' strand and the upper on '-', so a hit on '-' cut off "
         "at its 5' end claims its start (the lower position) and not its end. Cut off at one end it is a "
         'claim with the other end; cut off at both, an interior claim. The ends are read from the '
         "truncation mark alone; the hit's span on its model (model_from, model_to, model_length) is kept in "
         "the statement beside them. Positions: the table's one-based, end-included seq_from and seq_to "
         'become zero-based, end-excluded, start the lower whatever the strand. When the searched sequence '
         'was derived from another (an extracted stretch, whose record has a mapping), the interval is '
         'carried back by that mapping (sequence_mapping.map_interval), the strand is turned round when the '
         "first stretch the interval is carried to runs on '-', and the statements are about the sequence "
         'the mapping leads back to.\n'
         '\n'
         'Which hits become statements. Infernal marks overlaps between hits on one strand, and since the '
         "scan's command has no --oclan, between hits of any two families. A hit marked '=' overlaps a "
         "better hit (a lower E-value) that is itself the best of those it overlaps ('^'); Infernal's own "
         'guide for annotating a genome removes these hits, so the converter leaves them out and counts them '
         "(overlapped_left_out). A hit marked '$' overlaps only better hits not marked '^'; it stays a "
         "statement and is counted (overlapped_kept). The scan sheet's flag "
         'overlapped_by_a_better_hit_of_the_clan is true for both marks, so the converter goes by '
         'overlap_mark. Every other hit is one statement: several hits of one family are several places on '
         "the sequence and several statements, where the scan's grader sums a family up as its best hit.\n"
         '\n'
         'Which types its families stand for. The kind of a statement is '
         "RFAM_TYPE_KIND[family_types[accession]]: the database's own type label for the family "
         "(family_types, accession -> label, the file the database's manifest names under family_types) "
         "converted to one of the code base's types (feature_types.KINDS). The table converts the database's "
         'few labels, not its thousands of families: a gene of a named class is that class where the code '
         'base has it (tRNA, rRNA); any other RNA gene is ncRNA; every cis-regulatory label (IRES, leader, '
         'riboswitch, thermoregulator, frameshift element) is a regulatory_element, so a family labelled '
         "'Cis-reg; IRES;' is a regulatory element and not an RNA gene; 'Gene; CRISPR;' (the direct repeats "
         "of CRISPR arrays) is a repeat; 'Intron;' (self-splicing group I and II introns) is a "
         "mobile_element, since the types have no intron. The code's comment calls the last two the least "
         'sure. A family accession not in family_types, or a label not in the table, raises KeyError: '
         "nothing is guessed. COVERS, the types a scan can speak of, is read from the table's values.\n"
         '\n'
         'The value. Each statement carries bit, the value the scan sheet gave the hit: x^2 / (1 + x^2) with '
         "x the bit score over the family's gathering threshold GA (rna_family_scan_sheet.value_of). The "
         "scan runs with --cut_ga, so no hit is below GA and bit lies in [0.5, 1); the code's comment gives "
         'that as why the weight of the family of technique family_model is 1.0, a starting value. The bit '
         "score, GA, family, clan, the database's label and the marks stay in the statement for whoever "
         'reads the call sheet.\n'
         '\n'
         'What the calls test. read_call_sheet gives the sheet of feature calls the sheet name '
         "'family_model:cmscan:<database>:<version>', list(COVERS), and one row {kind, strand, segments, "
         'claims_start, claims_end, bit} per statement. The kept call sheet with its source is one test of '
         'the sequence: its feature calls open or support slots, its claims sit in a slot that includes them '
         "or wait, and it measures a slot only when one of its covers is the slot's kind or above or under "
         'it in the type hierarchy (feature_candidates.measurable); the differential it earns is paid on the '
         "two leading rival slots it can measure. A statement's type decides what it competes with: a tRNA "
         'or rRNA competes for its letters with a coding sequence on either strand and with another tRNA or '
         'rRNA; an ncRNA, a regulatory element, a repeat and a mobile element compete with nothing and are '
         "listed with their scores and positions. The scan's own sheet has no reader in READERS, so the "
         'sheet of feature calls reads a scan through its call sheet: '
         'tools/infernal_call_keeping.keep_infernal_calls makes and keeps it right after a completed scan, '
         'in the same unit, with a source whose operand is the sequence the statements are about. The '
         "feature calling credit imports infernal_calls for what the import enters (its comment: 'importing "
         "a converter enters its reader and its family's weight into the sheet of feature calls'), and its "
         'bound on what one scan can earn (rna_scan_max_potential) multiplies by that weight and counts on '
         "the '=' hits being left out. The converter enters no ALTERNATIVES, so its statements add as other "
         "tests' do; the gene finder's runs under different genetic codes are the case where they would not "
         '(prodigal_calls).\n'
         '\n'
         "Fixed numbers. The minus one is the change of coordinates; the marks are Infernal's own; "
         'RFAM_TYPE_KIND is a fact of the database held in scoring code; the weight is a tuned setting of '
         'scoring. None of them takes a decision from an Episode. The converter does no I/O and decides '
         "nothing: whether and what to scan is the Episode's choice.",
 'shows': 'from function_library.grading.infernal_calls import COVERS, infernal_call_sheet, read_call_sheet\n'
          'from function_library.grading.rna_family_scan_sheet import value_of\n'
          '\n'
          'def row(rank, accession, name, seq_from, seq_to, strand, trunc, olp, bits, ga):\n'
          "    return {'rank': rank, 'family_accession': accession, 'family_name': name, 'clan': None,\n"
          "            'seq_from': seq_from, 'seq_to': seq_to, 'strand': strand, 'truncation': trunc,\n"
          "            'model_from': 1, 'model_to': 70, 'model_length': 70, 'overlap_mark': olp,\n"
          "            'bit_score': bits, 'ga': ga, 'value': value_of(bits, ga)}\n"
          "family_types = {'RF00005': 'Gene; tRNA;', 'RF00229': 'Cis-reg; IRES;', 'RF00001': 'Gene; rRNA;'}\n"
          "rows = [row(1, 'RF00005', 'tRNA', 200, 128, '-', 'no', '^', 60.0, 30.0),\n"
          '        row(2, \'RF00229\', \'IRES_HepA\', 1, 300, \'+\', "5\'", \'*\', 90.0, 30.0),\n'
          "        row(3, 'RF00001', '5S_rRNA', 195, 130, '-', 'no', '=', 40.0, 30.0),\n"
          '        row(4, \'RF00005\', \'tRNA\', 1000, 930, \'-\', "5\'", \'*\', 30.0, 30.0)]\n'
          "grading = {'sheet': {'database': 'Rfam', 'database_version': '15.1', 'query_ref': 'seq:1',\n"
          "                     'query_length': 1000, 'hit_count': 4, 'rows': rows}}\n"
          'sheet = infernal_call_sheet(grading, family_types)\n'
          "assert (sheet['hit_count'], sheet['overlapped_left_out'], len(sheet['statements'])) == (4, 1, 3)\n"
          "assert [(s['kind'], s['strand'], s['segments'], s['claims_start'], s['claims_end']) for s in "
          "sheet['statements']] == [\n"
          "    ('tRNA', '-', [{'start': 127, 'end': 200}], True, True),                  # a feature call\n"
          "    ('regulatory_element', '+', [{'start': 0, 'end': 300}], False, True),    # cut off at 5' on "
          "'+': no start\n"
          "    ('tRNA', '-', [{'start': 929, 'end': 1000}], True, False)]               # cut off at 5' on "
          "'-': no end\n"
          "assert [round(s['bit'], 2) for s in sheet['statements']] == [0.8, 0.9, 0.5]\n"
          "name, covers, read_rows = read_call_sheet({'sheet': sheet})\n"
          "assert name == 'family_model:cmscan:Rfam:15.1' and covers == list(COVERS)\n"
          "assert set(read_rows[0]) == {'kind', 'strand', 'segments', 'claims_start', 'claims_end', 'bit'}\n"
          'try:\n'
          "    infernal_call_sheet(grading, {**family_types, 'RF00005': 'Gene; unknown label;'})\n"
          'except KeyError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a label the table does not hold was guessed')",
 'runs': 'python',
 'seen_in': (('grading/infernal_calls.py',
              'the converter: hit_statement (positions, strand, the ends by the truncation mark, the kind by '
              "RFAM_TYPE_KIND), infernal_call_sheet ('=' hits left out and counted, '$' hits kept and "
              'counted), read_call_sheet (the rows the sheet of feature calls reads), and the lines at the '
              'end that enter the reader and the weight when the module is imported'),
             ('grading/rna_family_scan_sheet.py',
              'hit_rows: the row of each hit the converter reads, with truncation, overlap_mark, GA and '
              "value; value_of: the value that becomes each statement's bit"),
             ('readers/sequence_mapping.py',
              'map_interval: how a hit found on an extracted stretch is carried back to the sequence it came '
              'from'),
             ('grading/feature_candidates.py',
              'the module docstring: feature calls and claims, slots, which types compete for letters; '
              'READERS and SHEET_WEIGHT, where converters enter; measurable and feature_tests, how a kept '
              'call sheet becomes a test'),
             ('grading/prodigal_calls.py',
              "the sibling converter of a gene finder's run: the same shape, a coding sequence with its "
              'ends, and an ALTERNATIVES entry for its genetic code'),
             ('grading/blast_claims.py',
              'the sibling converter of a database search: the same shape, claims of places and calls sorted '
              'by meaning'),
             ('tools/infernal_call_keeping.py',
              "keep_infernal_calls: reads family_types from the database's manifest, calls "
              'infernal_call_sheet with the mapping of the searched sequence, and keeps the call sheet with '
              'a source whose operand is the sequence the statements are about'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'cmscan_find_rna_genes: the scan, then the keeping of its calls, in one unit; '
              'DESCRIPTIONS[CMSCAN]: what the Episode is told a scan states'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'the import of the converters for what they enter; rna_scan_max_potential: the bound of one '
              "scan, by the weight of family_model and with the '=' hits left out")),
 'leads_to': (('grading/lessons/rna_family_scan_sheet/grade_rna_family_scan/a_scan_graded_into_rows_valued_around_the_curated_threshold_and_families_worth_their_best_hit.py',
               "the step before: how the scan is graded into the rows this converter reads and how a hit's "
               "value is made against its family's threshold"),
              ('grading/lessons/prodigal_calls/prodigal_call_sheet/one_genetic_code_per_sequence_compared_by_summed_score.py',
               'the sibling converter of a gene finder: where the runs of one tool are alternatives that do '
               'not add, unlike scans'),
              ('grading/lessons/blast_claims/place_labels/sorting_annotations_into_calls_by_meaning.py',
               'the sibling converter of a database search: where many hits say one thing and must be sorted '
               "by meaning before they become claims, unlike a scan's hits, one statement each"))}
