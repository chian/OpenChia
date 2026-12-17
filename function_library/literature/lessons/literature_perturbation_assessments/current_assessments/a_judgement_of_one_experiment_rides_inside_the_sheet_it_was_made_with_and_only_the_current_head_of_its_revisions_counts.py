LESSON = {'topic': 'A judgement of what one experiment shows answers one question about one experiment the Episode '
          'was given, rides inside the sheet it was made with, is revised only by a new sheet that names the '
          'current one, and is read back as one current head for each experiment and question',
 'use_when': 'an Episode that reads measurements must also say what an experiment shows, the judgement must '
             'be tied to one actual experiment (not to a file, a report or a table that happens to hold its '
             'numbers), it may be revised as more is read with the earlier judgements kept as saved, and '
             'whatever counts afterwards must count one current judgement for each experiment and question, '
             "never every revision and never two writers' competing revisions",
 'files': ('task.py', 'credit.py'),
 'with': ('assessment_schema',
          'validate_assessment',
          'authorize_assessment',
          'record_assessment',
          'check_revision',
          'validate_saved_assessment',
          'assessment_history'),
 'seen_in': (('literature/literature_perturbation_assessments.py',
              'assessment_schema and EXPERIMENT_TYPES: the closed form and the one type of experiment with '
              'its question, designs and considerations; validate_assessment and authorize_assessment: the '
              'checks before reading; check_revision, record_assessment, current_assessments, '
              'validate_saved_assessment and assessment_history: the chain'),
             ('literature/literature_perturbation_inputs.py',
              'the request form carries an optional experiment_assessment; the reader validates it and then '
              'leaves it out of the numbers'),
             ('literature/literature_perturbation_storage.py',
              'populate: authorizes the assessment before reading, then in one transaction runs '
              'check_revision, saves the sheet with the assessment inside it and its experiment bound to the '
              "assessment's experiment, and records the row; read: validate_saved_assessment on every sheet "
              'read back; current_assessments and assessment_history offered on the repository'),
             ('literature/literature_perturbation_summary_storage.py',
              'the summary sheets are read back through the same validate_saved_assessment')),
 'says': 'The point. A judgement of an experiment (what it shows about one question) is kept as one field of '
         'the request of the sheet it was made with, so it is saved with that sheet in the same transaction '
         'and cannot exist without it. Its experiment is the one the Episode was given, never one code works '
         'out. A revision is a new sheet whose judgement names the sheet it revises and why; nothing saved '
         'is rewritten. What counts afterwards is the head of each chain: one current judgement for each '
         'experiment and question.\n'
         "One judgement (assessment_schema, validate_assessment). The experiment's reference (a reference "
         'record), its type (the table holds one, intervention_response, with the question it asks, the '
         'designs it accepts and the considerations that bear on it, the reader and calculators that serve '
         'it, and how results combine: the existing restoration product within one experiment and no new '
         'rule between experiments), a key naming the question, the question in words, the conclusion, the '
         'limitations, and two revision fields, the reason and the sheet revised, both null for a first '
         'judgement. The texts must be more than blank, and a revision names both its predecessor and its '
         'reason or neither. Different questions about one experiment are not different experiments: the key '
         'names the question, the reference is the experiment.\n'
         'Its experiment is authenticated, not inferred (authorize_assessment). The reference must be among '
         'the record references the Episode received, must be a reference record of type assay, must lie '
         "inside the Episode's scope, and the source it stands on, and the sheet being revised if any, must "
         "be readable by this Episode. The experiment is stated from the study's design and carried by the "
         'reference, which spans alternate representations of the same experiment (a paper and a dataset of '
         'it), so a source format, a report or a revised judgement is never treated as another assay. The '
         'numbers stay with the readers and calculators: the reader drops the judgement before it reads, and '
         'no score is made of it.\n'
         "Saving and revising. The sheet's experiment binding is set to the judgement's experiment and the "
         'judgement is kept in the saved sheet; a row of the table of judgements, keyed by the sheet, '
         'repeats it with its experiment and key (record_assessment). check_revision runs inside the '
         'transaction that publishes the new sheet, so a writer holding a stale view cannot branch the '
         'chain: the revision must name the head current at that moment (refused as '
         'perturbation_assessment_revision_required when a head exists and is not named, and as '
         'perturbation_assessment_predecessor_mismatch when there is no head and a predecessor is named).\n'
         'Reading back. current_assessments reads every row, reads each sheet back and refuses if the '
         "judgement saved in the sheet is not the row's; a sheet is superseded when another's judgement "
         'revises it, the heads are the rest, two heads for one experiment and key are refused as a branched '
         'chain, and the heads come back sorted by experiment and key. It is an inventory, not a numerical '
         'aggregate or a count of independent experiments; sheets saved without a judgement stay readable '
         'through the calls they were made with. validate_saved_assessment, on every read of a sheet, checks '
         'that the judgement saved is the one the request asked for and authenticates it against the '
         "request, the sheet's own bytes (each stored artifact's hash must be its reference) and the saved "
         "row, and that the experiment bound in the sheet is the judgement's experiment, not only that "
         'labels agree. assessment_history rebuilds a chain oldest first from saved sheets alone, without '
         'reading the original data, and refuses a cycle, a sheet in the chain without a judgement, and a '
         'predecessor of another experiment or question.\n'
         'Why. Revisions are history, not independent contributions, so what counts later is chosen from the '
         'heads; and because the chain is made of saved sheets checked when read, it can be replayed without '
         'recalculation.\n'
         'Beside the reasoning commit. The required-grading commit couples an interpretation made of many '
         'records to the sheets that grade it, and has to match each record to a grading by the identities '
         "it holds. Here the judgement is one field of the sheet's own request, so the coupling holds by "
         "construction and only the experiment's identity and the chain need checking. A designer whose "
         'judgement concerns one saved result can carry it this way; one whose conclusion spans several '
         'records needs the commit with its coverage test.\n'
         'Fixed numbers: none. The type, the designs and the considerations are closed lists of content.',
 'shows': 'from function_library.literature.literature_perturbation_assessments import (\n'
          '    assessment_history, check_revision, current_assessments, validate_assessment)\n'
          "experiment = 'reference_' + 'a' * 24\n"
          'def sheet(n):\n'
          "    return 'source_' + str(n) * 24\n"
          "def assessment(key, revises=None, reason=None, conclusion='holds'):\n"
          "    return {'experiment_ref': experiment, 'experiment_type': 'intervention_response', "
          "'assessment_key': key,\n"
          "            'scientific_question': 'What does it show?', 'conclusion': conclusion, 'limitations': "
          '[],\n'
          "            'revision_reason': reason, 'revises_sheet_ref': revises}\n"
          'class Rows:\n'
          '    def __init__(self, rows): self.rows = rows\n'
          '    def select(self, where=None): return list(self.rows)\n'
          'class Store:\n'
          '    def __init__(self): self.rows = []\n'
          '    def table(self, declaration): return Rows(self.rows)\n'
          'class Repository:\n'
          '    def __init__(self): self.saved, self.store = {}, Store()\n'
          '    def save(self, ref, value):\n'
          '        validate_assessment(value)\n'
          '        check_revision(self, value)\n'
          "        self.saved[ref] = {'experiment_assessment': value}\n"
          "        self.store.rows.append({'sheet_ref': ref, 'experiment_ref': experiment, 'assessment_key': "
          "value['assessment_key'], 'assessment': value})\n"
          '    def read(self, ref): return self.saved[ref]\n'
          'repository = Repository()\n'
          "repository.save(sheet(1), assessment('contribution'))\n"
          "repository.save(sheet(2), assessment('contribution', sheet(1), 'a second reading of the figure', "
          "'revised'))\n"
          "repository.save(sheet(3), assessment('timing'))\n"
          "print([(head['sheet_ref'], head['assessment_key']) for head in current_assessments(repository)])\n"
          "print([row['sheet_ref'] for row in assessment_history(repository, sheet(2))])\n"
          'try:\n'
          "    check_revision(repository, assessment('contribution', sheet(1), 'stale'))\n"
          'except Exception as error:\n'
          '    print(error)\n'
          'try:\n'
          "    validate_assessment(assessment('contribution', revises=sheet(1)))\n"
          'except Exception as error:\n'
          '    print(error)',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_required_grading/execute/an_interpretation_is_committed_in_one_answer_with_the_gradings_of_its_evidence_and_saved_with_their_sheets_or_refused_whole.py',
               'the coupling of a conclusion made of many records to the sheets that grade it'),
              ('literature/lessons/literature_perturbation_storage/LiteraturePerturbationRepository/one_call_saves_the_sheet_and_every_name_the_experiment_quotes_as_records_identified_by_where_they_were_quoted.py',
               'the save the judgement rides in, and the records it binds'))}
