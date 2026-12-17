LESSON = {'topic': 'Progress of a gathering Episode: one unit for each distinct usable thing it holds now, nothing '
          'for repeats, failures, activity or what its parent held; the plain form for built records and the '
          'form adjusted for findings that are restated and corrected',
 'use_when': 'crediting an Episode whose product is a growing set of different things (built databases, '
             'prepared inputs, findings gathered from many readings) so that each new useful thing is paid '
             'once, and building or reading the same thing again, failing, or only being busy earns nothing; '
             'deciding what identifies a thing, what makes it usable, and what happens to the count when a '
             'later record corrects or withdraws one',
 'files': ('credit.py',
           'task.py',
           'messages/internal_summary.py',
           'messages/read_from_parent.py',
           'yield_estimator.py'),
 'says': 'Where an Episode gathers things that each add to what is held, its credit is a unit times the '
         'number of distinct usable things it holds now. Four parts make that, and they are the same in both '
         'forms:\n'
         '- a key by what the thing is, made by code: two records of one thing have one key and earn once, '
         'two different things have two keys and each earns;\n'
         '- usable only: a thing that failed, is incomplete, or was withdrawn is recorded but earns '
         'nothing;\n'
         '- the count is of what is held now, not a running best: when a later record withdraws or replaces '
         'a thing, it stops counting and the credit falls;\n'
         '- the unit is an argument the commission supplies; no number in the function says what one thing '
         'is worth.\n'
         'Nothing done is counted, only what is held: a reading, a re-reading, a write-up or a failed build '
         "pays nothing. The set counted is the caller's, never found by searching a shared store, so what a "
         'parent or a sibling holds is not counted for this Episode unless it is passed in.\n'
         '\n'
         'The plain form is prepared_credit(reader, unit, *, known_keys=()): unit times the number of '
         'distinct data_keys among the usable rows the reader holds, less the keys the parent already held '
         "(known_keys). The data_key is a digest of the kind of preparation, the input's sha256 and every "
         'option (forms/blast_preparation_job.py), so building the same thing again gives a held key and '
         'earns nothing, while the same input with another option is another product and earns. A row is '
         'never deleted: the same key written again is the next revision of that row, a withdrawn row is '
         'left out of select, so a key rewritten as not usable, or withdrawn, no longer counts. Every ended '
         'job writes its row, usable or not (the row says why it failed), and only the usable earn. Use the '
         'plain form where a thing is identified by its inputs and options and the only change to a thing is '
         'a new revision of its own row. Its rows are written by jobs/blast_preparation_run.py.\n'
         '\n'
         'The form adjusted for findings is project_finding_progress(store, scope, policy, *, '
         'known_assessment_refs, details_limit, details_offset): finding_unit times the number of distinct '
         'finding_keys among the assessments the Episode has received. What was adjusted, and when a '
         'designer wants each:\n'
         '1. The key is the meaning, not the record (scientific_findings.FindingIdentity.finding: the '
         "question, the source's own claim and the qualification; relation, applicability, disposition, "
         'revision, account, Episode and quotation identity are left out). Want this where the same thing is '
         'restated: quoted again, registered again, assessed again with another opinion. A known record '
         'whose assessment was revised only in how it is represented or judged still counts while some '
         'current valid record carries its key.\n'
         '2. A correction is a separate record that names what it replaces (replaces_refs), and the '
         'replacement may carry another key. The retired finding stops counting at once, but its replacement '
         'earns only when it is in the known set: the Episode is not paid for a correction it never '
         'received. Each known finding that no longer counts is listed under inactive_dependencies with its '
         'reason (typed_finding_not_recorded, finding_target_outside_scope, scientific_finding_withdrawn '
         'with the withdrawal reason, finding_replaced with one current record that witnesses the '
         'correction, not_current_assessment_revision with that revision), so a decider shown the count can '
         'see why it fell. Want this where things can be corrected by records the Episode may not have '
         'seen.\n'
         "3. Usable is 'retained' and its target inside the scope (finding_validity.target_eligible). A "
         'finding that records something is absent or does not hold counts like any other: the policy record '
         "says negative information is 'retained_without_applicability_or_opinion_weight'. For a built "
         'product, usable is what the next step can use, so a failed build earns nothing though its row is '
         'kept.\n'
         '4. The definition is a record of its own: FindingProgressPolicy(finding_unit) refuses a unit that '
         'is not a positive finite number, and as_record() states with a version the unit, the identity and '
         'validity versions, what is eligible, that receipt is supplied by the caller, that support for an '
         "annotation is scored elsewhere and that activity earns nothing ('activity_credit': False). The "
         "deciding model is shown it, inside ScientificFindingProgress's own record, as its credit "
         'definition (credit_binding in experimental_activity_evidence/credit.py), and every projection '
         'carries it, so a definition and a number can be compared. Want this where the model that chooses '
         'must know what earns, or a parent must tell whether two numbers were counted the same way.\n'
         '5. ScientificFindingProgress(policy) is the runtime object over it. Given the assignment it was '
         'commissioned with, a scope other than the commissioned one is refused, and a '
         'proposed_annotation_ref narrows the count to assessments of that hypothesis, so a child '
         'commissioned about one annotation is not paid for findings about another. Its '
         "received_axis_credit(projected) is the parent's side: it takes the integer retained_finding_count "
         'of a projection made under the same policy record (one made under another record is refused) and '
         "returns that count itself, not the count times the child's unit; its record names the parent's "
         "projection 'received_meanings_not_sum_of_child_scores': the parent counts the findings it holds by "
         'meaning, so two children that bring one finding count once, and their numbers are never added. A '
         'designer takes it where a parent is credited by the findings a gathering child returns as a '
         'projection. The experimental_activity_evidence head makes the object for its record, shown to its '
         'decider as credit_binding, and projects with project_finding_progress over the assessments it '
         'holds; its children return their credit, scores and features, not a projection.\n'
         '\n'
         'The two forms keep what the parent held out in opposite ways. prepared_credit subtracts the '
         "parent's keys itself. project_finding_progress subtracts nothing: it counts exactly the references "
         'it is given, so what the parent held is left out by not passing it in (its record names the '
         "baseline 'frozen_inherited_parent_information').\n"
         '\n'
         'Circumstance. This is progress where each new thing adds to what is held and there is no list to '
         'finish, so the stop rule is the accumulation estimator, which fits the growth of the credit and '
         'ends the run when more goes are not expected to add, with no list of items '
         "(ScientificFindingProgress declares yield_method 'accumulation'). The other obvious design, a unit "
         'for each operation, pays an Episode for being busy. Where the work improves one answer, progress '
         'is instead the rise of the best task score: the experimental_activity_evidence head shows both, '
         'its credit() the rise of the strongest evidence on its sheet, while this projection is what its '
         "decider is shown as 'current_credit' and 'investigation_progress'. Where what is gathered serves a "
         'need that has a most, each thing counts by how much of the need it shows and the sum saturates, '
         'with a stop for bounded quality. Where an Episode must explore before anything is usable, this '
         'design pays nothing until the first usable thing.\n'
         '\n'
         'Fixed numbers. The unit is a setting of the commission: the root holds one finding unit for each '
         'evidence axis (AXIS_CREDIT_UNITS, all 1.0) and tuning them makes the axis scales comparable; it '
         "trades the weight of one Episode's progress against another's and takes no decision from the "
         'gathering Episode. The page of details (loss_preview_size and DETAILS_LIMIT, 24) and the working '
         'store on disk (a 2 MiB cache, temp store on file) bound what is returned and what is held in '
         'memory; the count is taken over the whole known set before the page is cut, so no decision turns '
         'on them. The finding credit is checked to be finite and is never bounded or rescaled.',
 'shows': 'from function_library.records.prepared_data import prepared_credit\n'
          'from function_library.findings.investigation_progress import FindingProgressPolicy, '
          'ScientificFindingProgress\n'
          '\n'
          'class Table:\n'
          '    def select(self, where=None):\n'
          "        rows = [{'data_key': 'a', 'usable': True}, {'data_key': 'a', 'usable': True},\n"
          "                {'data_key': 'b', 'usable': True}, {'data_key': 'c', 'usable': False}]\n"
          '        return [r for r in rows if where is None or all(r[k] == v for k, v in where.items())]\n'
          'class Reader:\n'
          '    def table(self, declaration):\n'
          '        return Table()\n'
          '\n'
          'assert prepared_credit(Reader(), 2.0) == 4.0\n'
          "assert prepared_credit(Reader(), 2.0, known_keys=['a']) == 2.0\n"
          '\n'
          'progress = ScientificFindingProgress(FindingProgressPolicy(2.0))\n'
          "assert progress.policy.as_record()['activity_credit'] is False\n"
          "assert progress.received_axis_credit({'policy': progress.policy.as_record(), "
          "'retained_finding_count': 3}) == 3",
 'runs': 'python',
 'seen_in': (('records/prepared_data.py',
              'the plain form: prepared_credit counts distinct data_keys among the usable rows prepared_rows '
              "reads, less known_keys; the module's docstring states the credit"),
             ('forms/blast_preparation_job.py',
              "the plan's key is a digest of the kind, the input's sha256 and every option: what makes two "
              'built products one'),
             ('jobs/blast_preparation_run.py',
              'establish_prepared writes the row of every ended job, usable or not; only the usable earn'),
             ('findings/investigation_progress.py',
              'the form adjusted for findings: FindingProgressPolicy is the definition as a record, '
              'ScientificFindingProgress narrows to the commission and reads a returned projection, '
              'project_finding_progress counts distinct current keys and lists each lost one with its '
              'reason'),
             ('findings/scientific_findings.py',
              "FindingIdentity.finding: the finding_key is made of the question, the source's claim and the "
              'qualification only'),
             ('findings/finding_validity.py',
              'current_records, is_replaced, one_witness and target_eligible: which findings are current and '
              'inside the scope'),
             ('episodes/gene_annotation/credit.py',
              'AXIS_CREDIT_UNITS: the finding unit of each axis, a setting that makes the axis scales '
              'comparable'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              "evidence_task passes the axis's unit down as credit_unit"),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              "the commission's credit_unit is read and a non-positive one refused"),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'held_assessment_refs is the known set; finding_progress projects over it; credit_binding is '
              'the record the decider is shown; credit() beside it is the rise of the strongest evidence'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              "'progress' and 'credit_binding' are made each go from what the Episode holds and the "
              "commission's unit"),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'the decider is shown current_credit and only retained_finding_count, inactive_dependencies '
              'and detail_pages'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'the accumulation controller with no list of items (items=None), the stop rule the declared '
              'yield_method names')),
 'leads_to': (('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'the question this design answers one way: does a new result add to what is held, or replace '
               'it'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/open_ended_work_not_a_list_to_finish.py',
               'the stop rule that fits a credit which grows by distinct things with no list to finish'),
              ('episodes/lessons/answer_question/find/credit_by_papers_with_a_bounded_stop.py',
               'gathering adjusted for a need that has a most: each paper weighted by how much of the need '
               'it shows, the sum saturating, with a bounded stop'),
              ('findings/lessons/scientific_findings/FindingIdentity/a_finding_is_keyed_by_its_meaning_alone_so_quoting_importing_or_reassessing_it_again_adds_nothing.py',
               'how the key by meaning is made, so that a requotation, a re-import or a revised opinion '
               'keeps its key'))}
