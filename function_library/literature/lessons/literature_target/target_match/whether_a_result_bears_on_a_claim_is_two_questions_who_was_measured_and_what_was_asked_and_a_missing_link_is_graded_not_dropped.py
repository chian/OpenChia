LESSON = {'topic': 'Whether one experiment bears on a claim is two questions answered by code from controlled fields, '
          'who was measured (same, related, different, not stated) and what was asked (relevant, unresolved, '
          'irrelevant); a result counts only when both let it, a missing link is graded rather than thrown '
          'out, and a relation that holds both ways is also met with the roles swapped',
 'use_when': 'deciding by code whether one reported measurement may support or oppose a claim about a thing, '
             "where the thing measured may go by another name or be only a relative of the claim's thing, a "
             'measurement can be on exactly the right thing and still have tested another relation, a link '
             'the source left unstated should be graded rather than discarded, and some relations (binding) '
             'hold both ways while others (an enzyme and its substrate) do not',
 'files': ('task.py',),
 'with': ('is_partner_route', 'assayed_molecule'),
 'says': 'A result supports or opposes a claim only when two separate checks let it, both made by code from '
         'controlled fields and never by a model: target_match asks who was measured, relevance asks what '
         'was asked. Each returns one word and exactly one reason code from a fixed list, and a result is on '
         'the row only when its target match is same or related and its relevance is relevant or unresolved '
         "(the contract's on_row). Both are needed: an ultracentrifugation run of one protein alone, with no "
         'partner, no interaction stated and no measured effect, is on exactly the right protein for the '
         'claim that it binds another protein, and it never tested binding; and an experiment on the right '
         'relation can have been run on another protein. Keep the two apart wherever one measurement is held '
         'up against claims: each answers to different fields, and either can fail alone.\n'
         "Who was measured. target_match(record, claim, subject_closeness) reads the experiment's type, "
         "target and partner and the claim's predicate, subject and partner. No target stated gives "
         'not_stated. When the assayed protein was not identified (closeness None) the names decide, '
         'compared after comparable_identity_name (case, spacing and fused tags such as eYFP or His6 at '
         'either end folded away): equal names are same, and so is the swapped route below; anything else is '
         'different. When it was identified the sequence decides and a name no longer excludes: at or above '
         'EXACT_SEQUENCE_CLOSENESS it is same (target_sequence_identical when the names differ), below it '
         'related, even when the names agree. So once a closeness is measured no result is different: a '
         'protein under another name can be the exact sequence, one under the same name can be a relative, '
         'and a distant one is related and is placed on the score by its closeness, down to the floor. The '
         'aim is the exact sequence the data belong to, so as to know how close the real evidence is to the '
         "claim's protein.\n"
         'What was asked. relevance(record, claim) checks in this order: irrelevant when the experiment '
         "type's class of evidence does not carry the claim's predicate (one predicate word can belong to "
         'several classes, each with its own row, and each type to one class; a class none of whose types a '
         'paper reports holds no row, which the score leaves out); relevant when the claim names no partner '
         '(a reaction term, or a claim about its subject alone); relevant when both name a partner and it is '
         'the same; irrelevant when the partners differ and the swapped route below does not hold; '
         'unresolved when the claim names a partner and the record names none but an interaction was stated '
         'or an effect measured; irrelevant when nothing of the kind was measured. The partner is compared '
         'by name only.\n'
         'The page asks them in that order: relevance first; then the assayed protein is identified, only '
         'when a target is stated and the result is not irrelevant, since other results never score and need '
         'no lookup; then target_match with the closeness that identification measured. A result kept off '
         'the row is still made and validated, with direction unknown.\n'
         "Variation, a relation that holds both ways. For a predicate in the contract's SYMMETRIC_PREDICATES "
         "(binding is; catalysis and transport are not), a record whose target is the claim's partner and "
         "whose partner is the claim's subject, both stated, measured the claim's pair with the roles "
         'swapped. is_partner_route is then true, target_match answers same and relevance relevant, both '
         "with the reason partner_route, and assayed_molecule answers 'partner', so the page sends the "
         "partner's identity fields (name, identifier, database, organism) to the lookup and the protein "
         "identified is the one the paper names as partner, which is the claim's subject; when identified, "
         "its closeness decides same or related as above. The row and the score still belong to the claim's "
         'subject. A designer wants this adjustment wherever a relation does not depend on which thing is '
         'called the subject. Where it does (an enzyme and its substrate), the subject is fixed and the '
         "route is closed: a record whose target is the claim's substrate is matched on that target like any "
         'other (different by name, or placed by its own closeness when it was identified); whether such an '
         "experiment tested the claim's question is relevance's, not the target's. A pair named only by the "
         "target does not qualify: the record's partner must be stated and be the claim's subject.\n"
         'Variation, a missing link. A link the source did not state is graded, not discarded, and the two '
         'checks grade it differently. A missing partner is unresolved: the experiment measured an '
         'interaction and may be the very one the claim is about, so it enters the row as a relevant result '
         'does, with no extra factor and no threshold. A missing identification of the assayed protein '
         '(nothing found, or no target sequence to compare with) leaves the names to decide who was '
         'measured, and the result then stands at the bottom of the closeness scale, because only evidence '
         'on an identifiable sequence should count for much. A related protein is kept and counted less. '
         'What stays off every row is what is irrelevant, different or not_stated.\n'
         'What it raises. not_stated, irrelevant and unresolved are words of the vocabulary, not errors. '
         'Input outside the contract (a type or predicate outside its vocabulary, a molecule that is not a '
         'name, a claim with a field it does not have, a closeness outside 0..1) raises ValueError and is '
         'refused, never read as irrelevant or different.\n'
         'Fixed number: EXACT_SEQUENCE_CLOSENESS = 0.99, only the line between the labels same and related. '
         'Every number of the score scales with the closeness itself, so nothing changes at the line, and '
         '0.99 leaves room for the rounding of a closeness that comes out exactly 1.0 over identical '
         'sequences. It takes no decision from an Episode. relevance holds no number.',
 'shows': 'from function_library.literature.literature_relevance import relevance\n'
          'from function_library.literature.literature_target import assayed_molecule, target_match\n'
          '\n'
          "claim = {'predicate': 'binds', 'subject_id': 'PopZ', 'partner_id': 'ParB'}\n"
          '# who was measured\n'
          "record = {'experiment_type': 'spr', 'target_id': 'PopZ-eYFP', 'partner_id': 'ParB'}\n"
          "assert target_match(record, claim, None)['reasons'] == ['target_names_agree']        # the fused "
          'tag is folded away\n'
          "other = {**record, 'target_id': 'Other'}\n"
          "assert target_match(other, claim, None)['target_match'] == 'different'              # no "
          'sequence: the names decide\n'
          "assert target_match(other, claim, 1.0)['reasons'] == ['target_sequence_identical']   # the exact "
          'sequence under another name\n'
          "assert target_match(other, claim, 0.0)['target_match'] == 'related'                # once "
          "measured, nothing is 'different'\n"
          "assert target_match(record, claim, 0.6)['target_match'] == 'related'               # same name, a "
          'related sequence\n'
          '# what was asked\n'
          "alone = {'experiment_type': 'auc', 'target_id': 'PopZ', 'partner_id': None, 'statement': None, "
          "'effect_measured': False}\n"
          "assert relevance(alone, claim)['reasons'] == ['no_partner_in_experiment']          # right "
          'protein, binding never tested\n'
          "assert relevance({**alone, 'statement': 'interaction_detected'}, claim)['relevance'] == "
          "'unresolved'\n"
          "assert relevance({**alone, 'partner_id': 'Other'}, claim)['reasons'] == ['other_partner']\n"
          "assert relevance({**alone, 'experiment_type': 'spectro_direct'}, claim)['reasons'] == "
          "['experiment_type_cannot_test_predicate']\n"
          '# the pair named the other way round\n'
          "swapped = {'experiment_type': 'spr', 'target_id': 'ParB', 'partner_id': 'PopZ'}\n"
          "assert target_match(swapped, claim, None)['reasons'] == ['partner_route'] and "
          "assayed_molecule(swapped, claim) == 'partner'\n"
          "assert relevance({**swapped, 'statement': None, 'effect_measured': False}, claim)['reasons'] == "
          "['partner_route']\n"
          "assert target_match(swapped, {**claim, 'predicate': 'catalyzes'}, None)['target_match'] == "
          "'different'   # not symmetric\n",
 'runs': 'python',
 'seen_in': (('literature/literature_target.py',
              'target_match, is_partner_route, assayed_molecule and EXACT_SEQUENCE_CLOSENESS: who was '
              'measured, by the sequence when the assayed protein was identified and by the names when it '
              'was not; the swapped route and which molecule is looked up'),
             ('literature/literature_relevance.py',
              'relevance: what was asked, the class of the experiment type against the predicate and then '
              'the partner; the unresolved grade for an interaction measured with no partner named; it '
              'imports is_partner_route, so the swapped route is one rule for both checks'),
             ('literature/literature_row_contract.py',
              'on_row, TARGET_MATCH_ON_ROW, RELEVANCE_ON_ROW, SYMMETRIC_PREDICATES, '
              'CLAIM_PREDICATES_BY_CLASS and comparable_identity_name: the vocabulary both checks read and '
              'the rule that both must pass'),
             ('literature/literature_page_update.py',
              '_results_of_grader and _identified_subject: relevance first, identification only for a stated '
              "target that is not irrelevant, SUBJECT_KEYS picks the target's or the partner's identity "
              'fields by assayed_molecule, then target_match with the measured closeness')),
 'leads_to': (('literature/lessons/literature_subject_closeness/closeness_of_features/how_close_the_assayed_protein_is_to_the_target_is_measured_from_what_the_paper_gives_and_scales_its_standing_never_gating.py',
               'where the closeness that decides same or related comes from, and how a related or '
               'unidentified result is counted less'),
              ('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               'the page that makes one result for each claim and leaves off the row what these checks keep '
               'out'),
              ('literature/lessons/literature_claim/claim_of_hypothesis/a_claim_names_molecules_only_and_is_read_from_a_hypothesis_with_names_the_caller_supplies.py',
               'what the claim argument holds: three fields that name molecules only'),
              ('literature/lessons/literature_direction/direction_and_ratio/a_measured_result_supports_by_where_its_best_determined_quantity_sits_on_its_own_scale_and_only_a_stated_non_detection_opposes.py',
               'what happens to a result that passes both checks and is on the row'))}
