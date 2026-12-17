LESSON = {'topic': 'A reading Episode that fills forms earns by the share of the fields its forms asked that its held '
          'records state for the first time; reading earns nothing, a repeat earns nothing, and judging what '
          'was stated is not its work',
 'use_when': 'giving credit to an Episode that gathers values into forms for a grader above it, where each '
             'new field stated is progress and how good the evidence is gets judged by the Episode that '
             'holds the sheet; deciding what such an Episode earns for, what it returns upward, and how its '
             'stop rule is bound',
 'files': ('credit.py', 'yield_estimator.py', 'messages/final_to_parent.py', 'messages/internal_summary.py'),
 'with': ('field_counts',),
 'says': 'The credit of a reading Episode is newly_stated over asked, from field_counts of the records it '
         'holds. A field is asked when the form of a kind that was filled asks it; it is newly stated at the '
         'first held record of that kind that states it, and only then. So the credit rises by what a go '
         'adds to what is held and by nothing else: reading a window earns nothing by itself, a second '
         'extraction of facts already held adds nothing, and a go that names no method and holds no record '
         'earns zero. This is the credit of work that gathers things that each add to what is held: progress '
         'is each new thing, and how good the whole is gets judged elsewhere.\n'
         "What it does not do is judge. The leaf's credit is its own progress in lessening uncertainty, the "
         "fields of the grader's input now filled. Whether a stated field is good evidence, which experiment "
         'it belongs to and what it is worth for the claim is the work of the page above, which groups the '
         "records into graders, converts them and updates the sheet; the page's own resolution of the sheet "
         'stays the authoritative credit. That is why the credit here counts fields and never their values.\n'
         'Two consequences of counting a field once per kind. The credit measures how much of the form of '
         'each kind named is filled, not how many experiments were found: a later window that reports '
         'another experiment of a kind already held states the same fields, adds nothing here, and earns on '
         'the page where its facts meet the sheet. And two kinds named for one text are counted apart, so '
         "the second kind's fields are new even where the names of fields coincide.\n"
         'newly_stated_share is the plain ratio, 0 when nothing was asked, never clamped or rescaled: '
         'newly_stated can not exceed asked, so it does not need to be. max_potential, which the loop uses '
         'to bound what a unit could earn, is 1 minus the credit held (no less than 0) for the one action '
         "extract, whatever its arguments, since the model's answer decides what is stated and no argument "
         'narrows it, and 0 for any other action.\n'
         'How the Episode stops: its yield estimator is the completion controller with target 1.0, so it '
         'ends when the forecast of the credit still to come is at or below its cost, plus one more '
         'condition, that no item is left on its input list (see the lesson on the held source and the input '
         'list). The cost and the parameters of the completion rule are settings of the Episode for the '
         'case, not decisions taken from it.\n'
         'What goes up: the credit, the three counts as a finding (stated, newly_stated, asked) and, when '
         'the parent asks for them, the references of the records that stand. Controlled data only; no text '
         'of the source goes up. The page reads the counts and the methods named beside the window or '
         'candidate each leaf was given, and groups the records by reference.\n'
         'Fixed numbers: target 1.0 is every asked field stated, the whole of the form; the ratio and the '
         'bound of the potential are definitions. No decision of an Episode turns on them.',
 'seen_in': (('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/credit.py',
              'credit and max_potential for one passage'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/credit.py',
              'the same credit for one table region'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/credit.py',
              'the same credit over all the windows of a document: a field counts once at the first record '
              'of its kind that states it, in any window'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/yield_estimator.py',
              'completion controller, target 1.0, one item on the list'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/yield_estimator.py',
              'the same with one item for each commissioned window'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/final_to_parent.py',
              'credit, counts and record references go up; no text'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              'child_returns: what the page is shown of each leaf, and the grouping of the leaf records it '
              'holds'),
             ('literature/literature_identity_extraction.py',
              'stated_fields and asked_fields: the rule of what a record states and what its form asked'),
             ('literature/literature_leaf_list_stop.py',
              'ListBoundCompletionYieldController: the completion controller plus the empty input list')),
 'shows': 'import json\n'
          'from function_library.literature import literature_leaf_extraction as leaf\n'
          'from function_library.literature import literature_spr_extraction as spr\n'
          '\n'
          "chunk = 'SPR showed that ParB binds PopZ with a KD of 20 nM.'\n"
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None,\n"
          "                 'reason': 'not_stated_in_passage', **({'unit': None} if name in spr.UNITS else "
          '{})}\n'
          '          for name in spr.field_names()}\n'
          "answer['kd'] = {'status': 'stated', 'value': 20, 'unit': 'nM', 'quote': 'a KD of 20 nM', "
          "'support': 'direct', 'reason': None}\n"
          "record = spr.record_from_answer(spr.validate_answer(answer, chunk), chunk, 0, 'spr:paper:0-52', "
          "'paper', 'claim')\n"
          '\n'
          'class Held:\n'
          '    def get_artifact(self, ref):\n'
          '        return json.dumps(record)\n'
          '\n'
          "once = leaf.field_counts(Held(), ['first'])\n"
          "twice = leaf.field_counts(Held(), ['first', 'second'])    # the same facts extracted again\n"
          'print(once, leaf.newly_stated_share(once))\n'
          "print(twice['stated'] == 2 * once['stated'], twice['newly_stated'] == once['newly_stated'])   # "
          'stated doubles, newly stated does not\n'
          "print(leaf.newly_stated_share({'stated': 0, 'newly_stated': 0, 'asked': 0}))\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/extraction_state/one_standing_record_per_experiment_and_what_its_fields_count.py',
               'the state the counts are taken from'),
              ('literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py',
               'the stop rule this credit is bound to: the completion controller toward 1.0 with an empty '
               'input list as one more condition'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/credit_is_the_share_of_the_forms_filled_over_all_windows.py',
               'the reader of many windows, where this share can fall when a later window names a new '
               'method, and why a designer who takes the share as credit holds it at the most it has '
               'reached'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit_the_most_resolution_any_sheet_update_reached.py',
               'the credit of the page above, which judges what the records are worth: the most resolution '
               'any sheet update reached'))}
