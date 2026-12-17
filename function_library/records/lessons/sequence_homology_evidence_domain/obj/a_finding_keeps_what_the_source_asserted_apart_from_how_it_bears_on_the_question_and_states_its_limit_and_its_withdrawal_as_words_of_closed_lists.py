LESSON = {'topic': 'A finding keeps what the source asserted apart from how it bears on the question, and states its '
          'limit and its withdrawal as words of closed lists, never as prose',
 'use_when': 'recording what an Episode learned from a source as a typed finding that later steps count, '
             "correct or withdraw, where the source's claim, the question it is used for and the limit on "
             'that use must not be mixed',
 'files': ('task.py',),
 'says': 'A finding is not a second report. It is an optional field of the assessment record, '
         "investigation_finding, so that it is revised with the assessment (the code's comment: recorded in "
         'the existing assessment revision, not in a second review or reporting process; no unrestricted '
         'prose crosses this boundary). Its parts: source_claim, what the source itself reported: subject '
         'references (at least one), a predicate from the closed PREDICATES list, a typed value (ATOM) and '
         "context references; the assessment's own hypothesis is the target question, so the claim is not "
         'read as a measurement of the target. qualification, the limit on using it for this question, one '
         'kind of a closed list: none, measurement_does_not_establish_claim, different_source_subject, '
         'conditions_limit_transfer, alternatives_not_discriminated, prediction_not_measurement, '
         'assumption_not_established, confounding_unresolved, with the context and assumption records it '
         'rests on. status, retained or withdrawn, and for a withdrawn finding a withdrawal_reason from a '
         'closed list (source_misread, wrong_subject, wrong_condition, wrong_unit, unsupported_claim, '
         'duplicate_information, superseded_evidence; not_withdrawn otherwise). same_source_claim_as_ref, '
         'which names an earlier finding of the same claim when names or representations differ, and '
         'replaces_refs, which names the earlier findings this one corrects.\n'
         'What the form says about its own meaning (its description): a valid negative or non-transferable '
         'finding stays retained; withdrawn means no longer relied upon, with a concrete reason; the link to '
         "an earlier finding is the Episode's explicit interpretation and not automatically proven "
         'equivalence; quotes, identifiers, copies of accounts and scoring opinions are not new '
         'information.\n'
         'Use it where several records may state one claim in different words and where a mistake must be '
         'correctable without erasing it: the claim is kept as the source made it, the limit is a word of a '
         'closed list, and a correction is a typed link to the exact earlier finding. The finding code that '
         'reads these forms states what it does not do: its identity keys remove quotation and registration '
         'identity and do not prove that a biological interpretation is true or recognize arbitrary '
         'synonyms; the host checks references and declared relationships and gives no scientific verdict, '
         'score or rule of continuation. In the A105 grading route an assessment without its typed finding '
         'is refused (evidence_assessment_source_finding_required); the form itself leaves the field '
         'optional.\n'
         'Fixed numbers: none; the closed lists are the vocabulary of the form.',
 'seen_in': (('records/*_evidence_domain.py',
              'SOURCE_CLAIM, FINDING_QUALIFICATIONS, FINDING_WITHDRAWAL_REASONS and the '
              'investigation_finding property of the assessment form, the same in all five copies'),
             ('findings/scientific_findings.py',
              'FindingIdentity: the typed identity of a finding, over source claim, question and '
              'qualification, with no verdict'),
             ('findings/finding_validity.py',
              'the derived view of current corrections over the assessment revisions and their typed '
              'correction links'),
             ('literature/literature_required_grading.py',
              'execute: every assessment row of a commit must carry its investigation_finding')),
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/aliased/a_model_commits_typed_rows_that_name_each_other_by_local_alias_and_each_row_is_kept_or_refused_on_its_own.py',
               'the commit in which an assessment and its finding are written, each row kept or refused on '
               'its own'),
              ('findings/lessons/scientific_findings/FindingIdentity/a_finding_is_keyed_by_its_meaning_alone_so_quoting_importing_or_reassessing_it_again_adds_nothing.py',
               "how a finding is keyed by its question, the source's claim and its qualification, and how "
               'same_source_claim_as_ref joins two representations into one claim'),
              ('findings/lessons/finding_validity/FindingValidity/what_still_stands_is_worked_out_from_revisions_and_correction_links_never_stored_as_a_flag.py',
               'how replaces_refs and later revisions decide which findings still stand, worked out from the '
               'links and never stored as a flag'))}
