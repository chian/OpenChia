LESSON = {'topic': 'A model commits a batch of typed rows that name each other by a local alias; code gives each kept '
          'row its persistent reference and each row is kept or refused on its own',
 'use_when': 'letting a model write several connected records in one call (what a source says, what is '
             'asserted, how the one bears on the other) when the rows must refer to each other before any of '
             'them has a persistent reference, and a revised row must be told from a new one',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'says': "aliased(schema, revision=False) turns a record's form into the form of a row in a commit: it adds "
         'a required alias (a bare name: a letter, then letters, digits, underscores) and, for a revisable '
         'record (revision=True), a required expected_revision, the revision being replaced, 0 for a new '
         'record key (a conflict returns the current revision). REASONING_SCHEMA is the commit: sections '
         'terms, source_subjects, contexts, observations, hypotheses, assessments, annotation_updates and '
         'interpretation_accounts, each an array of such rows; six of them (all but contexts and '
         'interpretation_accounts) must be present, and each may be an empty array. A row refers to an '
         'earlier row by @alias in any reference field (the description of the REF form says @alias is for a '
         'reasoning commit only; the commit resolves a string that starts with @ in a field named ref or '
         'dependencies or ending _ref or _refs); everywhere else a reference is a persistent identifier.\n'
         'What the model fills and what code fills. The model gives the scientific content of a row. Code '
         "gives what is not the model's to say: a term's namespace (source_local) and accession, a source "
         "subject's accession (both made with identity from the source, the label and the anchor), the empty "
         'sequence, length and term and context fields of a source subject, and its molecule (its reference '
         'type when that is a molecule, otherwise none), the quotation of every anchor (see '
         'source_location_inputs), the owner and scope of an interpretation account (bound by the runtime '
         'and never supplied in the record), and the origin: terms, source subjects, contexts and '
         'observations are stored as extracted, hypotheses, assessments, accounts and annotation updates as '
         'reasoning (an observation that carries a visual anchor is stored as reasoning). Native tool output '
         "(of the observation's native_ fields, native_blast, native_blast_pairwise, "
         'native_blast_standard_database, native_blast_database, native_cmsearch and native_minimap2) is '
         "removed from the model's form: the code's comment says native output is published by the adapter "
         "and never synthesized by the model. native_hmmer and native_infernal stay in the form's "
         'definition; the store refuses them unless the observation is written with tool origin from the '
         "native tool's source (native_hmmer_requires_native_tool_source, "
         'native_infernal_requires_native_tool_source).\n'
         'How a commit is processed (commit_reasoning of the store). The commit is signed by its payload and '
         'scope: the same operation key with the same input returns the stored result, and with a different '
         'input is refused. Sections are taken in a fixed order (terms, source subjects, contexts, '
         'observations, hypotheses, assessments, accounts, annotation updates), rows in their order; each '
         'row is validated, its aliases are resolved to the persistent references of rows kept so far (an '
         'alias not yet kept is unresolved_alias; a repeated alias is duplicate_alias), and it is stored. A '
         'row that fails is reported with its section, its index and a code; a revision conflict is reported '
         'with its detail; the rows that were kept stay kept. The status is completed when every row was '
         'kept, partial when some were and some were not, invalid when none was kept. The result carries '
         'each alias with the persistent reference it became, so a later commit names that reference and not '
         'the alias. Some notices are kept without refusing: an assessment of inferred extent with no target '
         'footprint is recorded and noticed (inferred_extent_requires_target_footprint).\n'
         'Use it where connected records written together would otherwise need their identifiers before they '
         "exist, and where a row that fails must not undo its neighbours. The A105 head's reason tool is the "
         "library's use of it: the head fills the commit together with evidence_processing, the grader's "
         'input, and the interpretation is saved with its subscoring sheet in one transaction; an '
         'interpretation is refused unless its sheet is saved with it '
         '(applicable_evidence_requires_grading), every assessment must carry its typed '
         'investigation_finding, and a commit with every section empty and no declared absence of applicable '
         'evidence is rejected.\n'
         'Fixed numbers: none of its own.',
 'seen_in': (('records/*_evidence_domain.py',
              "REASONING_SCHEMA and aliased are the same in all five copies (the model's commit form); the "
              'A105 Episodes bind the experimental-activity copy'),
             ('gene_annotation_episode/state.py',
              'commit_reasoning: the signature, the order of sections, alias resolution, row-by-row keeping, '
              'the status and the result; reasoning_schema projects the form'),
             ('literature/literature_reasoning.py',
              'REASON_DESCRIPTION and reason_schema: what the reason tool is shown and what it takes (the '
              'typed commit with evidence_processing, and a source lead where one is commissioned); '
              'empty_commit'),
             ('literature/literature_required_grading.py',
              "execute: the commit and the grader's sheet are saved together in one transaction; the "
              'refusals for applicable evidence without grading and for an assessment without its finding'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              "reason: the unit hands the model's arguments to the credit code of the Episode; the decision "
              "passes the summary's reasoning_schema on only when the tool chosen is reason"),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'grade_reasoning: the commit and its subscoring sheets are saved before the unit ends'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              "reasoning_schema: the form is carried in the Episode's summary for the decision")),
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/source_location_inputs/a_model_chooses_the_position_in_a_source_and_the_host_reads_the_exact_words_so_a_quotation_is_never_copied_by_the_model.py',
               'how the anchors of these rows are filled: the model gives a position and the host reads the '
               'exact words'),
              ('records/lessons/sequence_homology_evidence_domain/obj/a_record_is_a_closed_form_over_closed_vocabularies_and_what_does_not_fit_is_refused_whole_with_one_error_naming_the_place_and_the_rule.py',
               'the closed records each row is made of, and how a row that does not fit is refused with the '
               'place and the rule'),
              ('records/lessons/sequence_homology_evidence_domain/identity/a_reference_is_made_from_the_content_so_the_same_content_is_the_same_reference_and_keeping_it_again_changes_nothing.py',
               'how a kept row gets its persistent reference and a commit its signature, so the same '
               'operation key with other input is refused'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               "why the commit's grading is saved with it by code in the same unit, never a step the model "
               'chooses'))}
