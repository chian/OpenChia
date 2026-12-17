LESSON = {'topic': 'Records of one source are grouped by code into one grader per experiment (merge by default, split '
          'only where both records state an identity feature and it differs), every grader is finalized, '
          'incomplete ones too, and its records are joined field by field without picking: a repeat counts '
          'once with all its spans and a difference is held as conflicting',
 'use_when': 'several passages of one document each give a partial record of an experiment (the setup in '
             'one, the result in another, a value repeated), nothing says which records belong together, and '
             'code must group them, redo the grouping whenever more arrive, and join each group into one '
             'record for its grader; deciding between merging unless something differs and splitting unless '
             'something agrees, what counts as the same name or the same number, what to do when the pieces '
             'disagree, how to keep every quote behind a value, and whether an incomplete group is scored',
 'files': ('task.py', 'credit.py'),
 'says': 'Three steps, all automatic code on records that are never changed: group the records into graders, '
         "finalize every grader, join each grader's records into one. A grader is only a grouping, derived "
         'again from all the records at every update, so a later split or merge loses nothing.\n'
         'GROUPING (group_leaf_records, judging pairs with identity_compare). Records are split into blocks '
         'by document and kind, which must match. Inside a block the default is to MERGE: with no conflict '
         'the whole block is one grader and no name is needed to join. A pair splits only when both records '
         'state an identity-bearing feature and the values differ: the target, the partner, the figure or '
         'table label, the temperature, the pH, the ionic strength class. A feature either side leaves out '
         'is missing, and missing is never a conflict, because a passage that does not state a feature says '
         'nothing for or against it. A difference in a measured value (two dissociation constants) never '
         'splits: it stays inside one grader as a conflicting field and the sheet judges it. Merging is the '
         'default because many papers hold one experiment of a kind and never name it; the cost is that two '
         'same-kind experiments with no stated difference count as one until something differing arrives, '
         'which undercounts evidence and never overcounts it.\n'
         'A table, not branches, says for each feature which fields it reads, how they compare and whether '
         'the feature can split; a new feature is a new row. Four ways of comparing: equal; equal as names, '
         'after the name is made comparable (case folded, white space collapsed, the dashes papers use made '
         'a hyphen, and a fluorescent, affinity or dye tag fused at the start or end removed, so ChpT and '
         'mCherry-ChpT are one molecule and a pair never splits on spelling); equal within a tolerance, '
         'strictly closer than 1 degree or 0.2 pH, the temperature put in its canonical unit first and a '
         'value that is not a finite number counted as not stated; overlapping byte spans (spans that only '
         'touch do not overlap), which is recorded and never splits. The other features (role, tag class, '
         'species, immobilized side, buffer, preparation references, panel letter, section) are compared and '
         "kept in the grader's identity_summary and never split anything.\n"
         'The order depends on the records only. When a block holds conflicts, records are taken stating the '
         'most bearing features first, then by record reference; each joins an existing group in which it '
         'conflicts with NO member, preferring the group with the most members it agrees with on target, '
         'partner or label, then the earliest, and otherwise opens a new group. A record that states nothing '
         'that could conflict never bridges two conflicting records into one group, which grouping by '
         'connected pairs would do. grader_ref is a digest of the document, the kind and the sorted member '
         'references, so the same members always give the same reference and a grader whose members grew has '
         'a new one; the caller therefore regroups all records from the same base each time instead of '
         'adding to an earlier update. The record reference a caller supplied is only the member reference, '
         'never an identity. A grader whose identity_summary holds a conflict of a bearing feature is '
         "refused by the contract's check.\n"
         'FINALIZING (finalize_grader) returns a new record marked final, refuses one already final, and the '
         'update of the sheet refuses a grader that is not. Every grader is finalized, incomplete ones '
         'included: a field no member states stays unavailable as not stated, what is already stated is '
         'scored and credited now, and a later record that fills a field earns the change in resolution '
         'while a repeat of a held fact earns nothing. The one grouping left out is a finding grounded in '
         'the source that it holds no applicable experiment, which never reaches this function. A grader '
         'with no stated target is finalized like any other and bears on no candidate.\n'
         'JOINING, built twice with one rule and two adjustments. The rule, over the members that STATE a '
         'field: the same value counts once, with one reference per distinct byte span of the source, so the '
         'same sentence read from two overlapping chunks is one piece of evidence and every distinct quote '
         'behind the value is kept; different values make the field conflicting with the reason '
         'ambiguous_or_conflicting_in_passage, and nothing is picked; a field no member states is '
         'unavailable with not_stated_in_passage; a member that found the field ambiguous makes it '
         "conflicting only when no member states it. Fields are found by the generic structure every kind's "
         'record shares (quantities, other operands carrying status, value, unit and source_refs, facts, the '
         'plain choices named by choice_support, the identity keys), so neither join knows a kind of '
         'experiment. Molecule names are joined as comparable names. Members are never changed, the result '
         'does not depend on their order, and a member that cites a span it does not hold, or a locator not '
         "of the form 'bytes a-b of the source', raises.\n"
         '- state_grader_fields gives a statement per field listing EVERY value with its spans. Before '
         'values are compared it puts each number in the canonical unit of its quantity (concentration in '
         'nM, time in s, temperature in C, K by an offset), so 1 uM and 1000 nM are one value; the key is '
         'rounded to 12 significant digits against float noise; a unit outside the table is equal only to '
         'the identical value and unit, never converted by a guess; a series is the same only element by '
         "element in order. A unit's quantity is found by the table that holds the unit, so no unit name may "
         'appear in two tables. A fact answered not_applicable counts as not stated. Its result is what '
         "group_leaf_records lists as the grader's conflicting_field_names; nothing downstream reads that "
         'list, and what is graded is the merged record below, so the two can differ.\n'
         "- merged_record (literature_grader_record) gives ONE record in the shape every kind's record has, "
         "which the kind's grade function reads as if it had been extracted in one piece; it is the record "
         "that is graded. Its adjustments: a conflicting field is made unavailable in the record's own terms "
         '(an operand with no value, a fact answered unknown, a choice None) and every reason is also kept '
         'in unavailable_field_reasons, because a fact and a choice have no place for a reason; a chosen '
         'value carries the WEAKEST support among the members stating it, so it is never recorded as better '
         "backed than its poorest statement; the operand's other parts come from the first member stating "
         'it; a fact answered not_applicable is a stated answer, which keeps that criterion not_applicable; '
         'a preparation reference stands only when exactly one distinct one is stated, else None, which '
         'later reads as not independent. Values are compared as written with their unit, with no canonical '
         'unit: 1 uM and 1000 nM from two passages make the field conflicting here although '
         'state_grader_fields counts them as one. The identity keys get rules of their own: names carried '
         'without fused tags (compared as written, one molecule spelled with and without its tag would leave '
         'the merged target unavailable as conflicting and the result off the row), the other text keys '
         'normalized, temperature and pH the same when all stated values lie closer than the tolerance (the '
         "first is kept), span_start and span_end the hull of the members' spans, and each key's provenance "
         'listing every span behind it with the weakest support. A merged choice keeps its value and support '
         'and its quotes stay among the spans, but nothing in the record points from the choice to them: '
         'what a criterion must cite belongs in a fact or a quantity. A top-level field outside the shared '
         "structure is not carried. experiment_ref and assertion_ref are set to the grader's reference. A "
         'wrong grouping is not repaired: members of another kind, document or record version, a repeated '
         'member reference, or no members raise.\n'
         'So: to show or flag what disagrees, list every value with its place (the statement); to grade, '
         'hand the grader one record of its own input shape with disagreement already turned into '
         'unavailable and support carried at its weakest (the merged record).\n'
         "Fixed numbers: the tolerances of 1 degree and 0.2 pH (marked in the contract for an expert's "
         'review; narrow or widen them where the sources state conditions more or less precisely), the unit '
         'table, the 12 significant digits, the 24 hexadecimal characters of the grader reference, the order '
         'of support classes and the order key. All sit inside automatic grouping and merging code; no '
         'decision of an Episode turns on them.',
 'with': ('identity_compare', 'state_grader_fields', 'finalize_grader'),
 'shows': 'from function_library.literature.literature_identity import group_leaf_records, finalize_grader, '
          'state_grader_fields\n'
          'from function_library.literature.literature_grader_record import merged_record\n'
          '\n'
          'def record(ref, **stated):\n'
          "    return {'experiment_ref': ref, 'source_ref': 'doc1', 'experiment_type': 'spr', **stated}\n"
          '\n'
          "a = record('r1', target_id='PopZ-GFP', temperature_c=25)\n"
          "b = record('r2', target_id=' popz ', temperature_c=25.5)\n"
          "c = record('r3', temperature_c=37)\n"
          "d = record('r4')                                  # states nothing that could conflict\n"
          'graders = group_leaf_records([a, b, c, d])\n'
          "print([g['member_record_refs'] for g in graders])   # [['r1', 'r2', 'r4'], ['r3']]\n"
          'again = group_leaf_records([d, c, b, a])          # any arrival order gives the same graders\n'
          "assert [g['grader_ref'] for g in again] == [g['grader_ref'] for g in graders]\n"
          'final = finalize_grader(graders[0])\n'
          "assert final['finalized'] and not graders[0]['finalized']\n"
          '\n'
          'def member(ref, start, kd, unit, support):\n'
          "    return {'version': 1, 'experiment_type': 'spr', 'experiment_ref': ref, 'source_ref': 'paper', "
          "'assertion_ref': 'c',\n"
          "            'preparations': {}, 'quantities': {'kd': {'value': kd, 'unit': unit, 'status': "
          "'point', 'reason': None,\n"
          "                'measurement_keys': [], 'source_refs': ['span_kd'], 'origin': 'stated', "
          "'native_component': None, 'support': support}},\n"
          "            'choice_support': {}, 'facts': {},\n"
          "            'spans': {'span_kd': {'locator': f'bytes {start}-{start + 10} of the source', "
          "'quote': f'KD of {kd}'}}}\n"
          '\n'
          "same = merged_record('spr', [member('r1', 10, 20, 'nM', 'direct'), member('r2', 10, 20, 'nM', "
          "'implied')], 'grader1')\n"
          "print(same['quantities']['kd']['support'], same['quantities']['kd']['source_refs'])   # one "
          'value, one span, the weaker support\n'
          "units = [member('r1', 10, 1, 'uM', 'direct'), member('r2', 300, 1000, 'nM', 'direct')]\n"
          "print(state_grader_fields(units)['quantities.kd']['conflicting'])   # False: one value in the "
          'canonical unit\n'
          "print(merged_record('spr', units, 'grader1')['unavailable_field_reasons'])   # conflicting: "
          'compared as written\n',
 'runs': 'python',
 'seen_in': (('literature/literature_identity.py',
              'identity_compare and its four ways of comparing; group_leaf_records and _group_block, the '
              'order and the joining of groups; state_grader_fields and _dedupe_key, the statement with '
              'values in the canonical unit; finalize_grader'),
             ('literature/literature_grader_record.py',
              "merged_record: the same join made into one record of the kind's shape; MOLECULE_NAME_FIELDS, "
              'the names joined without tags; _resolve, values compared as written with their unit; '
              '_weakest; _identity, tolerance and span hull; _merge_choice, a choice left with no reference '
              'to its spans'),
             ('literature/literature_identity_extraction.py',
              'with_identity: the identity keys, their span_identity_<field> spans and identity_provenance '
              'that every record carries at its top level, which are what the grouping and the merge read'),
             ('literature/literature_row_contract.py',
              'IDENTITY_FEATURES (the table: fields, way of comparing, whether it splits), '
              'IDENTITY_MUST_MATCH, IDENTITY_NUMBER_TOLERANCE, POSITIVE_TIE_FEATURES, '
              'IDENTITY_UNIT_CANONICAL, comparable_identity_name, SUPPORT_WEAKEST_ORDER, SKIPPED_GRADER, '
              'validate_grader_ref'),
             ('literature/literature_page_update.py',
              'page_update: refuses a grader that is not finalized; for each finalized one, merged_record '
              "first, then the kind's grade function and converter"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'update_sheet: regroups every record the page holds from the base it was given, finalizes '
              'every grader and hands them to page_update'),
             ('literature/literature_*_record.py',
              "each kind's record keeps the shared structure the two joins find fields by; a field outside "
              'it is not carried')),
 'leads_to': (('literature/lessons/literature_identity_extraction/validate_identity_answer/which_experiment_a_passage_describes_is_asked_as_written_and_quoted_and_code_assigns_identity.py',
               'where the identity features the grouping compares come from, and why the model never names '
               'the experiment'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'the shape of the record that goes into the join, and why a value not reported is never 0'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/records_kept_unchanged_and_regrouped_into_one_grader_per_experiment.py',
               'the same grouping seen from the Episode that calls it at every update'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               "what is done with each finalized grader's merged record: graded, converted and put on the "
               "claim's sheet"),
              ('literature/lessons/literature_resolution/criterion_resolution/one_verdict_read_as_weight_for_the_score_and_as_resolution_for_credit.py',
               'how a criterion is read once its field was merged to unavailable: an unknown verdict counts '
               "its kind's unknown weight in the score and nothing toward credit"),
              ('literature/lessons/literature_target/target_match/whether_a_result_bears_on_a_claim_is_two_questions_who_was_measured_and_what_was_asked_and_a_missing_link_is_graded_not_dropped.py',
               'what reads the merged target, and why a grader with no target bears on no candidate'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               "the whole chain from a paper to a claim's score, and why grading waits for the page: this "
               "grouping needs every record of the paper, so the claim's one sheet is filled there and only "
               'numbers and references go up'))}
