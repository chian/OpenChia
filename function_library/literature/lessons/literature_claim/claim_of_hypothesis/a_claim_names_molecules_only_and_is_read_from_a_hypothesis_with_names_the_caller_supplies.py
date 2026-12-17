LESSON = {'topic': 'A claim is three controlled fields that name molecules only, read from a hypothesis record with '
          'the names the caller supplies; a hypothesis that is no claim is refused, never read as a claim '
          'with a null',
 'use_when': 'reducing a proposed answer that is held as a record pointing at other records (a subject, a '
             'predicate, a partner) to the small claim that evidence is then judged against, without a '
             'number, a prediction or a threshold in it',
 'files': ('task.py',),
 'with': ('validate_claim', 'record_name'),
 'seen_in': (('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'hypothesis_claim: collects the names of the subject record and of the record the value points '
              'at (record_name of each) and calls claim_of_hypothesis; a hypothesis that is no claim raises, '
              'since the commission is wrong'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              'commission_claim: the same reading, to show the model the claim it is commissioned around'),
             ('literature/literature_page_update.py',
              "page_update: takes {assertion_ref: claim}; the claim's subject_id is the target every result "
              'is matched against, and its predicate decides which classes of evidence are needed '
              '(classes_of_predicate)'),
             ('literature/literature_row_contract.py',
              'CLAIM_FIELDS, CLAIM_PREDICATES_BY_CLASS, is_name and normalize_identity_ref, which the claim '
              'is checked against')),
 'says': "A claim is read as 'subject predicate partner' and holds exactly three fields: predicate, "
         'subject_id and partner_id. It names molecules only. It carries no number, no physical prediction '
         "and no threshold: whether a result is about the claim's target, and whether it tests the claim's "
         'question, are decided from the subject, the partner and the predicate, and how far a measurement '
         'speaks for the claim is graded from the measurement itself, on the scale of its own method.\n'
         'Reading it. A hypothesis record holds record references (subject_refs, a typed value, '
         'context_refs), not names, so the caller reads the name each referenced record carries and passes '
         'names = {record ref: name}. record_name does that for the three record types a claim can point at: '
         'a term or reference record keeps its name in its label, an input record in its name; any other '
         'type is no molecule of a claim and raises. claim_of_hypothesis then takes the predicate as it '
         "stands, the subject's name from the single entry of subject_refs, and the partner's name from the "
         'record the value points at. Names are returned normalized (case folded, spaces collapsed) so that '
         'every later level compares them by equality.\n'
         'What it refuses, by raising: a hypothesis that is not a mapping; one with not exactly one subject '
         '(the claim has one subject); a value that is not a reference to a record (a number, or an enum '
         'such as absent, is no partner, and is refused, never turned into a null partner); a name missing '
         'from names or not a string. validate_claim refuses a claim with fields other than the three, a '
         'predicate no class of evidence bears, or a subject or partner that is not a normalized molecule '
         'name (the partner may be null).\n'
         'The one place a partner is dropped on purpose: for a predicate in TERM_PARTNER_IS_NOT_A_MOLECULE '
         "('catalyzes'), a value that is a term reference gives partner null, because such a term can be a "
         'reaction, which is not a molecule, and this module is given the names of the records, not their '
         'term types. The relevance step then does not look at the partner and the target alone decides. A '
         "value that is a reference to a molecule record stays the partner, so the evidence's stated "
         "substrate must then agree with it. Where a design's claims can point at something that may not be "
         "a molecule, this is the pattern: decide by predicate whether the partner is kept, and carry 'no "
         "partner' as null.\n"
         'The fixed limits belong to the form of a name, set in the contract: a molecule name is one line of '
         'at most 120 characters and 12 words, because a longer string is a sentence, not a name. They guard '
         'the controlled field and no decision of an Episode turns on them.',
 'shows': 'from function_library.literature.literature_claim import claim_of_hypothesis, record_name, '
          'validate_claim\n'
          '\n'
          "hypothesis = {'subject_refs': ['t1'], 'predicate': 'binds', 'value': {'type': 'reference', 'ref': "
          "'r1'}, 'context_refs': []}\n"
          "names = {'t1': record_name({'record_type': 'term', 'label': '  HSP90 '}), 'r1': "
          "record_name({'record_type': 'reference', 'label': 'Hfq (E. coli)'})}\n"
          'claim = claim_of_hypothesis(hypothesis, names)\n'
          "assert claim == {'predicate': 'binds', 'subject_id': 'hsp90', 'partner_id': 'hfq (e. coli)'} and "
          'validate_claim(claim)\n'
          "reaction = {'subject_refs': ['t1'], 'predicate': 'catalyzes', 'value': {'type': 'term_ref', "
          "'ref': 'x'}, 'context_refs': []}\n"
          "assert claim_of_hypothesis(reaction, {'t1': 'ADH1', 'x': 'ethanol oxidation'})['partner_id'] is "
          'None\n'
          "absent = {'subject_refs': ['t1'], 'predicate': 'binds', 'value': {'type': 'enum', 'value': "
          "'absent'}, 'context_refs': []}\n"
          'try:\n'
          "    claim_of_hypothesis(absent, {'t1': 'ADH1'})\n"
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a value that is no partner must be refused')\n",
 'runs': 'python',
 'leads_to': [('literature/lessons/literature_target/target_match/whether_a_result_bears_on_a_claim_is_two_questions_who_was_measured_and_what_was_asked_and_a_missing_link_is_graded_not_dropped.py',
               "how the claim's subject, partner and predicate decide by code whether a result bears on it: "
               'who was measured and what was asked'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "the call that takes the claims read here, with a document's finalized graders, to rows, "
               'scores and credit'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/taken_from_the_parent_and_handed_back_as_controlled_values.py',
               'the page Episode that receives the proposed annotation a claim is read from, and hands the '
               "claim's scores back up as controlled values")]}
