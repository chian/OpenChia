LESSON = {'topic': 'One covariance-model scan graded by code into one sheet: a row per hit that copies every number '
          "of it, adds the family's curated gathering threshold and values the hit gradually around it (one "
          'half at the threshold, never a cut); a family worth its best hit with its hit count beside it; '
          "'no_family' a graded result",
 'use_when': 'a scan of a sequence against a database of family models (structured RNA families, or any '
             'models that each carry a published threshold for membership) has just run, and its table must '
             "be graded in the same step into one sheet that both a reader of places and a reader of 'which "
             "family is it' can use; deciding how to value a hit against its own family's threshold, and "
             'whether several hits of one family add up, are averaged or count once',
 'files': ('task.py', 'credit.py'),
 'with': ('parse_tblout', 'hit_rows', 'candidates', 'value_of'),
 'says': "The point. A scan's table is graded by code into one sheet of controlled data, in four steps of "
         'one grader. parse_tblout reads the table (Infernal cmscan, --tblout --fmt 2) into rows of its 29 '
         "fields in the file's order. hit_rows makes one row per hit that copies every number and mark of "
         "the table and adds the family's GA from the database's family index, x = bits / GA and the hit's "
         "value. candidates makes one candidate per family, 'rna_family:<accession>', worth the value of its "
         'BEST hit, with hit_count beside it. grade_rna_family_scan returns the sheet: the rows, the '
         "candidates, the query's reference and length, the database's name, version and number of families, "
         "the -Z of the scan, the outcome ('families' or 'no_family'), hit_count, overlapped_hit_count and "
         'candidates_measured.\n'
         '\n'
         'The value. value_of(bits, ga) = x^2 / (1 + x^2) with x = bits / ga: one minus the kernel 1 / (1 + '
         "x^2) taken of 1 / x. GA is the bit score the database's curators set, family by family, as the "
         'lowest for a member, so dividing by it puts every family on one scale: a hit at GA is worth one '
         'half, at twice GA 0.8, at three times about 0.9, and the value rises with no step anywhere, where '
         "a cut would make a hit just over the boundary and one far over it both simply 'members'. The scan "
         'runs with --cut_ga, so no hit below GA is in the table and every value lies in [0.5, 1). Where it '
         'does not separate: hits far above their thresholds all come out near 1 (fourteen times GA is '
         '0.995, thirty-one times 0.999), so several families that a long RNA clears by a wide margin are '
         'not told apart by this value; a second measure of another kind is what tells them apart. The '
         "curve's only numbers are its own 1s; its scale is GA, a fact of the database.\n"
         '\n'
         'A row is a fact of the table, not a judgement. Places on the model and on the sequence, strand, '
         'truncation, pass, gc, bias, the inclusion and overlap marks are all copied for whoever reads them. '
         'The E-value is copied though it weighs nothing: it depends on the -Z the scan was run with, which '
         'the sheet records. The free-text description of each family is never read, so the sheet holds only '
         "numbers, marks of the table's own vocabulary, accessions, family and clan names of the database "
         'and record references.\n'
         '\n'
         'A family is worth its best hit, not a sum or a mean, because several hits of one family on one '
         'sequence are several places, not replicates: the family found again elsewhere, not one thing '
         "measured again. The count is kept beside the value; the name is the family's, and a tie goes to "
         "the hit listed first, the table's own order. Where each place matters on its own, the rows are "
         'read instead, one statement per hit, as the feature calling converter does '
         "(grading/infernal_calls.py), and there the value becomes each statement's strength 'bit'. Where "
         'the hits are many database entries that each name a candidate and the agreement below the top hit '
         'is itself evidence, the other design is right: the top hit valued with the run of agreeing hits '
         'below it (grading/hit_list_claim.py).\n'
         '\n'
         'Overlaps. An overlapped hit is a row and a candidate like any other: it is the competing family. '
         "Its mark is kept as overlap_mark, and overlapped_by_a_better_hit_of_the_clan is true for '$' and "
         "'='. Despite that name, the documented command has no --oclan, so Infernal marks an overlap with a "
         'better hit of ANY family on the same strand, as grading/infernal_calls.py reads the table; a '
         "reader that must treat '$' and '=' differently reads overlap_mark itself (the converter leaves '=' "
         "hits out, as Infernal's guide for annotating a genome does, and keeps '$' hits).\n"
         '\n'
         "Nothing found is a result. A scan that hit nothing has outcome 'no_family': a graded sheet with no "
         'row and no candidate. The scan ran and looked; that is kept apart from a scan that failed, which '
         'the tool reports as a failed outcome and never as a sheet.\n'
         '\n'
         'Refusals. The grader raises ValueError, naming the reason, for a table whose first line is not '
         "format 2's header or a row that does not split into 29 fields, a rank out of the file's order, a "
         "family not in the index or under another name, a mode other than 'cm', a strand, truncation or "
         "overlap mark outside the table's vocabulary, a hit not marked included ('!') or whose model length "
         "differs from the index, a hit below its family's GA, and a row whose sequence length is not the "
         "query's. None of these can occur in a table of the documented command over the index it was "
         'installed with, so a refusal says the table, the index or the command is not the one the sheet is '
         "defined on; the tool records it as the failure 'grading_refused' and keeps no sheet.\n"
         '\n'
         'Where it is used. tools/rna_family_scan.py grades the table right after the job, in the same unit, '
         'and keeps the grading through custody; nobody chooses whether grading runs. Two readers take '
         'different parts: the rows go to the feature calling converter, and rna_scan_inputs gives a caller '
         "each held scan's outcome and its families with their best values. In the library's feature calling "
         'Episode the summary reads from rna_scan_inputs only which sequence was scanned against which '
         'database, which tells it which scans it has made; the per-family side is there for an Episode that '
         'asks which family an RNA belongs to.\n'
         '\n'
         "Fixed numbers. COLUMNS (29) and HEADER are the format's own; TRUNCATIONS, OVERLAP_MARKS and "
         "STRANDS are the table's vocabulary; the curve's 1s are its shape. No decision of an Episode turns "
         'on any of them. A ga of 0 would raise ZeroDivisionError; the database gives every family a GA.',
 'shows': 'from function_library.grading.rna_family_scan_sheet import HEADER, grade_rna_family_scan, '
          'value_of\n'
          '\n'
          'def line(idx, name, acc, frm, to, bits, olp):\n'
          "    return ' '.join([str(idx), name, acc, 'q1', '-', 'CL1', 'cm', '1', '100', str(frm), str(to), "
          "'+', 'no',\n"
          "                     '1', '0.50', '0.0', str(bits), '1e-20', '!', olp, '-', '-', '-', '-', '-', "
          "'-',\n"
          "                     '100', '400', 'free text of the database'])\n"
          "index = {'RF00001': {'name': 'fam_a', 'clen': 100, 'ga': 50.0},\n"
          "         'RF00002': {'name': 'fam_b', 'clen': 100, 'ga': 40.0}}\n"
          "facts = dict(index=index, query={'query_ref': 'seq:1', 'length': 400},\n"
          "             database={'name': 'Rfam', 'version': '15.1', 'model_count': 2}, z_megabases=0.0008)\n"
          "table = '\\n'.join([HEADER, line(1, 'fam_a', 'RF00001', 1, 120, 100.0, '^'),\n"
          "                    line(2, 'fam_b', 'RF00002', 5, 118, 60.0, '='),\n"
          "                    line(3, 'fam_a', 'RF00001', 250, 360, 50.0, '*'), '# Program: cmscan'])\n"
          'sheet = grade_rna_family_scan(table, **facts)\n'
          "assert [round(row['value'], 3) for row in sheet['rows']] == [0.8, 0.692, 0.5]\n"
          "assert [(c['candidate'], c['hit_count'], round(c['best_value'], 3), c['best_row'])\n"
          "        for c in sheet['candidates']] == [('rna_family:RF00001', 2, 0.8, 0), "
          "('rna_family:RF00002', 1, 0.692, 1)]\n"
          "assert sheet['outcome'] == 'families' and sheet['overlapped_hit_count'] == 1\n"
          "empty = grade_rna_family_scan(HEADER + '\\n# Program: cmscan\\n', **facts)\n"
          "assert empty['outcome'] == 'no_family' and empty['rows'] == [] and empty['candidates'] == []\n"
          'try:\n'
          "    grade_rna_family_scan(HEADER + '\\n' + line(1, 'fam_a', 'RF00001', 1, 120, 40.0, '*'), "
          '**facts)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'a102_rna_family_scan_hit_is_below_the_gathering_threshold'\n"
          'else:\n'
          "    raise AssertionError('a hit below GA was graded')\n"
          'assert round(value_of(14 * 50.0, 50.0), 3) == 0.995 and round(value_of(31 * 50.0, 50.0), 3) == '
          '0.999',
 'runs': 'python',
 'seen_in': (('grading/rna_family_scan_sheet.py',
              'the whole grader: parse_tblout reads the table, hit_rows copies and values each hit, value_of '
              "is the curve, candidates keeps each family's best hit and its count, grade_rna_family_scan "
              "returns the sheet with 'no_family' when nothing hit; the module docstring gives the command "
              'and the 29 columns'),
             ('tools/rna_family_scan.py',
              'rna_family_scan grades the table in the same unit as the job and keeps it; a refusal of the '
              "grader is the failure 'grading_refused'; z_megabases is the -Z the sheet records; "
              "rna_scan_inputs hands a caller each scan's outcome and families with their best values"),
             ('grading/infernal_calls.py',
              "the reader of the rows: one statement per hit, the hit's value taken as its strength 'bit', "
              "'=' hits left out and '$' hits kept by reading overlap_mark; its docstring says why the marks "
              'cover any two families'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              '_rna_scans: what this Episode reads of a held scan through rna_scan_inputs, only the searched '
              'sequence and the database')),
 'leads_to': (('tools/lessons/rna_family_scan/rna_family_scan/one_unit_run_grade_keep.py',
               'The tool this grader is one step of: the scan run, graded and kept as one unit that no model '
               'chooses, what it gives back, and the five failure codes, a refused grading among them.'),
              ('grading/lessons/infernal_calls/infernal_call_sheet/a_converter_turns_one_graded_result_into_calls_and_claims_of_a_candidate_table.py',
               'What the feature calling converter makes of these rows: one feature statement per hit, its '
               "ends read from the truncation mark, '=' hits left out, each family's database label turned "
               "into a feature type, and the hit's value carried as its strength."),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               'The other design, for hits that are many database entries naming candidates: the top hit '
               'valued together with the run of agreeing hits below it and whether their taxa sit together, '
               'not by the best hit alone.'),
              ('grading/lessons/blast_grading_inputs/parse_blast_json/a_search_that_found_nothing_is_a_finding_kept_apart_from_a_report_that_says_nothing.py',
               'How a search that looked and found nothing is told apart from a report that does not say '
               'whether it found anything, and how each of the two states is carried on to the finding and '
               'the credit.'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'Why a reader takes from this one sheet only the part its own decision turns on (the feature '
               'calling summary only which sequence was scanned against which database) while the sheet '
               'keeps every family for a decision that asks which family it is.'))}
