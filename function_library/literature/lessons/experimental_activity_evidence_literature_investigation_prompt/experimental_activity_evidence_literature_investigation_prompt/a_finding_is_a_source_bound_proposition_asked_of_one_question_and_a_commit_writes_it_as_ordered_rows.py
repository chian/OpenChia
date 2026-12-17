LESSON = {'topic': 'A finding is what a registered source states, tied to its exact bytes and to the subject actually '
          'measured, asked of one target question with one typed qualification of how far it reaches; one '
          'such proposition is one finding however many records carry it, the model declares sameness and '
          'correction, and a commit writes it as rows in a fixed order with aliases',
 'use_when': 'an Episode records evidence from papers, tables, figures or database entries and earns by '
             'distinct findings; designing what a finding is, what ties it to its source, how a transfer '
             'from a measured thing to the target is marked, who decides that two records say the same '
             'thing, and the form a model fills to write several records that refer to one another in one go',
 'files': ('task.py', 'credit.py'),
 'says': 'The point: a finding is worth only what ties it to its source and what keeps its reach honest, and '
         'it is counted once by what it claims, never by how many rows carry it. The investigation text '
         'these two files hold defines it for the model in four steps, and code counts what the model '
         'declares.\n'
         '1. Tied to the source and to the subject measured. Text reading may record terms, source subjects, '
         'contexts and observations only with the registered source, the exact artifact byte span and its '
         "quote, and the identity of the subject actually assayed: 'an assay on a reference protein is not "
         "an assay on the input target'. Labels and context names must occur literally in the anchored "
         'quote, and identifiers and qualifications are kept apart (a domain name is not the same label as '
         'that name with its family accession). The model names the source, artifact and half-open span; the '
         'host fetches and stores the quote from those bytes, so the model never transcribes one. A title, a '
         'search snippet or a copied annotation label establishes no claim; the primary methods, results and '
         'qualifications are read for the actual subject, construct and conditions; missing access is a '
         'limitation, not a rejection. Where an outcome differs between constructs or conditions the '
         'separate observations are kept so the contrast can be read; a negative with data not shown stays a '
         'reported result; full coverage of a global alignment does not establish orthology, significance or '
         'substrate specificity; alternatives and uncertainty are kept rather than a public annotation of '
         'the target copied or precision made up. A plot or gel read from an image is a reasoned visual '
         'observation, recorded with no text anchor and a visual anchor naming the view, the image and the '
         "pixel region, its origin marking it as the model's interpretation; an image alone establishes no "
         'role and no measurement on the target.\n'
         '2. What the source states, apart from how far it reaches. Each assessment carries an '
         'investigation_finding: the actual source proposition with its subjects and conditions, and a typed '
         'qualification of its relevance to the target question. The observation cited must witness that '
         'proposition (an identity alignment witnesses identity, not a family annotation read in another '
         "source; that assertion is recorded as its own source-bound observation). A source's annotation "
         'stays a reported prediction and keeps its term category. Each assessment chooses extent_basis: '
         'observed_extent projects only what the observation measured, inferred_extent is a declared, '
         'reasoned transfer to an explicit bounded target_footprint, and the two are contradictory '
         'representations of one assessment. A missing inferred footprint leaves the assessment recorded '
         'with no invented extent, and the commit returns a notice naming it; a sample or physiology '
         'interpretation with no physical sequence is bound by a context allocation to fixed positions of '
         'the original material, and one missing stays unlocalized with a notice.\n'
         '3. One proposition, one finding; the model declares sameness and correction. The identity of a '
         'finding is its target question, its source proposition and its qualification; relation, '
         'applicability, disposition, revision, account, Episode and quotation are left out of it '
         '(FindingIdentity.finding). So a table and its supplement reporting the same observation keep their '
         'own sources and quotes but are not counted twice; a new context record naming an established '
         'condition is not a new qualification, and an unchanged qualification keeps its established '
         'context_refs and assumption_refs; rewording, requoting, opinion-only revision, more reading that '
         'adds nothing, and copying an interpretation account add no progress. When the model establishes '
         'that two representations express one proposition it declares same_source_claim_as_ref to the '
         'earlier assessment; to repair a subject, partner, construct or other binding it declares '
         'replaces_refs, which retires the earlier finding (same_source_claim_as_ref does not). The text '
         "says plainly that what is the same is the model's scientific reasoning, that the host neither "
         'makes that judgment nor requires a separate review, and that matching labels, rounded values or a '
         'shared publication do not establish equivalence. A useful negative or nontransferability finding '
         "stays retained information; 'withdrawn' means the finding itself is no longer valid, with its "
         'declared reason. The reason it is built so: the progress projection counts distinct finding keys, '
         'not rows, and only the Episode that read the sources can tell that two forms say one thing.\n'
         '4. A commit is rows in a fixed order. One commit writes records that depend on each other, so the '
         'sections resolve in a fixed order (terms, source_subjects, contexts, observations, hypotheses, '
         'assessments, interpretation_accounts, annotation_updates); a row is defined with a bare alias and '
         "referred to as '@alias' within the same commit, and later commits use the persistent identifiers "
         'that came back. Each reference field names the kinds it takes (context_refs: context or '
         'hypothesis; condition_refs: context, hypothesis, observation or term; assumption_refs: hypotheses '
         'only), and the model is told not to invent a context to make a citation fit. An '
         "interpretation_account records the Episode's own interpretation in its assigned scope and does not "
         "replace the parent's annotation: taking it into that annotation is a separate reasoning decision. "
         'After a partial result the independent rows that succeeded persist and the errors are read. '
         'REASONING_COMMIT_REQUIREMENT, joined to the form the head fills when it reasons, adds that a '
         'reasoning action needs at least one proposed row, a return-form update alone is not executable, '
         'the one declared way to say there is nothing is evidence_processing.kind=no_applicable_evidence '
         'where the schema permits it, and saved results ask for no empty reasoning action.\n'
         'Where it applies (the variation). The experimental-activity head commits typed reasoning: its '
         'reason go has the model fill this form in credit.py (grade_reasoning), which commits the '
         'interpretation and saves its subscoring sheets in the same go, and every assessment carries its '
         'investigation_finding; the head itself reads no source (its literature child searches, reads and '
         'grades), and the viewing of images is not carried. The sequence-homology head has no reasoning '
         'commit: its records come from comparisons that code runs and grades, so these paragraphs reach its '
         'model (when the shared text is used at all) without a commit of this form to make. A designer '
         "whose Episode records evidence by a model's reading copies this definition; one whose evidence is "
         'produced and graded by code does not need it.\n'
         'A designer takes from it: let the model say where in the source and what it means and let code '
         'fetch the words; give a finding a place for what the source says, a place for how it reaches the '
         'question, and a declared, bounded transfer between them; key a finding by its meaning and let the '
         'Episode declare sameness and correction; and give a write of several linked records a fixed order, '
         'aliases, typed references and a partial result that keeps what succeeded.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/experimental_activity_evidence_literature_investigation_prompt.py',
              "INSTRUCTIONS: the paragraphs from 'Text reading may produce' on anchors and images, on "
              'investigation_finding, same_source_claim_as_ref and replaces_refs, on aliases and sections, '
              'on extent_basis and context_allocation; and REASONING_COMMIT_REQUIREMENT'),
             ('literature/sequence_homology_evidence_literature_investigation_prompt.py',
              'the same text and the same REASONING_COMMIT_REQUIREMENT, which this head never reads: it '
              'makes no reasoning commit'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'grade_reasoning: REASONING_COMMIT_REQUIREMENT joins the form the model fills; the '
              'interpretation and its sheets are committed together; finding_progress counts the held '
              'assessments'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'the reason go, and the docstring: every assessment carries its investigation_finding; the '
              'head reads no paper, and image viewing is not carried'),
             ('findings/scientific_findings.py',
              'FindingIdentity.finding and source_claim: the key is question, source claim and '
              'qualification, and a declared earlier assessment supplies the source claim'),
             ('findings/investigation_progress.py',
              'project_finding_progress: one unit per distinct retained finding; a correction retires '
              'exactly the findings it names'),
             ('literature/experimental_activity_evidence_literature_assay_grading_prompt.py',
              'the same separation inside a grading action, and the host storing the quote from the bytes '
              'the model chose'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "the head's goes are tools and comparisons graded by code, with no reason go")),
 'leads_to': [('findings/lessons/scientific_findings/FindingIdentity/a_finding_is_keyed_by_its_meaning_alone_so_quoting_importing_or_reassessing_it_again_adds_nothing.py',
               'how a declared sameness becomes one key'),
              ('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'how the distinct findings are counted as progress, and what a declared correction does to '
               'the count'),
              ('literature/lessons/literature_required_grading/execute/an_interpretation_is_committed_in_one_answer_with_the_gradings_of_its_evidence_and_saved_with_their_sheets_or_refused_whole.py',
               'the commit and its grading saved in one go'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/graded_by_code_on_the_go_that_brings_it.py',
               'The rule behind saving them together: what must be graded to earn credit is graded by code '
               'on the go that brings it, never left to a later choice of the model.'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_prompt/evolutionary_history_evidence_literature_assay_grading_prompt/the_model_records_the_experiment_and_code_reads_what_goes_up_from_the_saved_sheet.py',
               'the records a grading action makes and what code reads of them'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'how the anchors the model names are authenticated before a number is taken'),
              ('literature/lessons/experimental_activity_evidence_literature_investigation_prompt/experimental_activity_evidence_literature_investigation_prompt/the_instruction_of_an_investigating_episode_says_who_owns_what_what_each_measure_shown_means_and_what_a_commission_must_name.py',
               'the other half of the same text: who owns what and what the measures shown mean')]}
