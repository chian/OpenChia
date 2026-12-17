LESSON = {'topic': 'Which experiment a passage describes is asked of the model as a second small form beside the '
          "kind's own: features written as the text writes them, each with a unique quote, a name never "
          'taken for a database identifier; code checks them, stores its own normalized values at the top of '
          'the record, and assigns identity later by grouping',
 'use_when': 'a model reads many passages of one document and the records must later be joined into one case '
             'per experiment (or sample, or patient) with nothing in the text naming the case; deciding who '
             'names the case, what the model is asked about which molecule and which conditions, what code '
             'stamps instead of asking, how a name is kept apart from a database identifier so that code can '
             "find the molecule's record, and what is refused",
 'files': ('task.py', 'credit.py'),
 'says': "The model never names or numbers the experiment. Beside the form of the experiment's kind it fills "
         "one more block (answer_schema_with_identity puts it under the key 'identity'; split_answer takes "
         'it off again) whose fields say which experiment the passage reports: the target molecule and its '
         "partner, the partner's role, for each of the two molecules its database identifier, the database, "
         'the organism, the residue range and the mutations, the tag class, species class, immobilized side '
         'and buffer class, temperature, pH and ionic strength class, where the result is reported (the kind '
         'of place, its number, its panel letter) and which part of the paper the passage is. None of it is '
         'prose. Code assigns identity afterwards, by grouping the records of one document that do not '
         'conflict on these features, so a grouping can be redone from records that are never edited and a '
         'later split or merge loses nothing.\n'
         "The block is derived from the record contract's own list of identity fields, so no second list is "
         'kept in step. What code knows or no passage states is not asked: the experiment type (the form is '
         "already one kind's), source_ref (stamped from the page), the chunk's absolute byte span (from the "
         'chunk offset), the four preparation references (references to records, which no passage states: '
         'None with the reason not stated) and the reasons of the unavailable fields (derived).\n'
         'Every field is stated (a value, a unit only where the field has one, a quote, a support word) or '
         "unavailable (a reason and nothing else), as in every kind's form, and its quote must occur in the "
         'passage exactly once. The reasons are two, not stated and ambiguous or conflicting in the passage. '
         'The model gives each value as the text writes it; code derives what is stored:\n'
         '- A name (target, partner) is given exactly as written, tag or fusion prefix included, and the '
         'model is told not to normalize it. Because a name recurs in a passage, its quote is the short '
         'unique span that shows the passage naming it in its role, and code checks that the name lies '
         'inside that quote and is a name (one line, at most 120 characters and 12 words). Code stores '
         'normalize_identity_ref of it (case folded, white space collapsed, the dashes papers use made a '
         "hyphen); the model's own typing is never what is stored. The four text fields of each molecule "
         '(identifier, organism, residue range, mutations) are held to the same rules.\n'
         '- A number must be written in its quote (7.4 and 7.40, 25 and 25.0 both count). A temperature is '
         'given with its unit, C or K, and code converts it to degrees Celsius, so the stored identity '
         'number carries no unit and nothing later guesses one. A temperature must lie in -50 to 150 C, a pH '
         'in 0 to 14, a figure, table or section number is a whole number up to 999, and a panel letter must '
         "follow a digit in its quote ('Figure 3B').\n"
         '- A word of a closed list (a database, a role, a class, the kind of place) can be no other word: '
         'the schema lets none through.\n'
         'Three rules hold between fields: the partner is never the target (compared without fused tags, so '
         'His-X and X are one molecule); a partner role needs a partner; a panel letter needs a number. '
         'Anything wrong raises IdentityRefused naming the field, the fault and, where it helps, what to do '
         "('make the quote longer so it occurs once'). Nothing is repaired or dropped quietly: an answer "
         'that breaks a rule yields no record. A value whose quote only implies it is not refused; it is '
         'kept with its support word and judged later.\n'
         'A name alone is not a database identifier. The identifier is stated only when the passage writes '
         'an accession, a locus tag or a gene identifier for this molecule, and is left unavailable when the '
         'passage gives only the name (the database is then gene_name_only); an identifier of the partner, a '
         "reagent or a cited molecule is not the target's, and an organism named for another experiment, a "
         "cited study or the expression host is not this experiment's. The block is built around names and "
         'identifiers rather than sequences because papers name a protein and almost never give its '
         'sequence: the form hands code what the paper wrote, and code walks from it to a database record '
         'and its sequence (by the identifier when there is one, else by the name with the organism). A '
         'result whose protein cannot be tied to a sequence still counts, at the bottom of a gradual scale, '
         'and is never refused.\n'
         'Every kind is asked every one of these features, and of them the target is the one the later match '
         'of an experiment to a claim requires; every experiment has one, the molecule the assay is about. A '
         'grader none of whose records states a target bears on no candidate and gets no score. So the form '
         'defines it hard (the protein being assayed, not a reagent, antibody, tag, buffer component, '
         'instrument, control protein, a molecule only cited, or what an antibody is raised against) and '
         'allows unavailable when the passage names none. The partner is optional.\n'
         "with_identity then copies the kind's record and adds, at its top level beside source_ref and "
         'experiment_type, the stored identity keys (a field not stated is None with its reason, never 0 and '
         'never left out); for each stated field a span span_identity_<field> holding the quote and its byte '
         'span in the whole source, found by code from the chunk offset; and identity_provenance, the span '
         "reference and the support word of each stated field. The kind's own record is not changed. These "
         'are exactly what the grouping and the merge read later: the keys to compare, the spans and the '
         'weakest support to carry.\n'
         'Fixed numbers: the 120 characters and 12 words of a name, the ranges of temperature, pH and label '
         "number, and the first 200 characters kept of a schema error's message. They say what a value can "
         'be at all, inside automatic checking code; no decision of an Episode turns on them.',
 'with': ('identity_answer_schema',
          'answer_schema_with_identity',
          'split_answer',
          'IdentityRefused',
          'quote_span',
          'identity_record_keys',
          'identity_spans',
          'with_identity'),
 'shows': 'from function_library.literature import literature_identity_extraction as ide\n'
          '\n'
          "chunk = 'ParB binds PopZ at 25 C in Figure 3B. ParB binds PopZ tightly.'\n"
          "schema = ide.identity_answer_schema()['properties']\n"
          "print(schema['subject_database']['properties']['value']['anyOf'][0]['enum'])   # a closed list, "
          'with gene_name_only\n'
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None,\n"
          "                 'reason': 'not_stated_in_passage', **({'unit': None} if 'unit' in "
          "schema[name]['properties'] else {})}\n"
          '          for name in ide.ASKED}\n'
          "answer['target_id'] = {'status': 'stated', 'value': 'ParB', 'quote': 'ParB binds PopZ at', "
          "'support': 'direct', 'reason': None}\n"
          "answer['temperature_c'] = {'status': 'stated', 'value': 298.15, 'unit': 'K', 'quote': 'at 25 C', "
          "'support': 'direct', 'reason': None}\n"
          'try:\n'
          '    ide.validate_identity_answer(answer, chunk)\n'
          'except ide.IdentityRefused as refusal:\n'
          '    print(refusal)             # the number 298.15 is not written in its quote\n'
          "answer['temperature_c'].update(value=25, unit='C')\n"
          "record = {'experiment_type': 'spr', 'source_ref': 'paper', 'spans': {}}\n"
          'leaf = ide.with_identity(record, ide.validate_identity_answer(answer, chunk), chunk, 1000)\n'
          "print(leaf['target_id'], leaf['temperature_c'], leaf['partner_id'], "
          "leaf['unavailable_reasons']['partner_id'])\n"
          "print(leaf['spans']['span_identity_target_id'], leaf['identity_provenance']['target_id'])\n"
          "print(record)                  # the kind's own record is not changed\n"
          "answer['partner_id'] = {'status': 'stated', 'value': 'ParB', 'quote': 'ParB binds PopZ tightly', "
          "'support': 'direct', 'reason': None}\n"
          'try:\n'
          '    ide.validate_identity_answer(answer, chunk)\n'
          'except ide.IdentityRefused as refusal:\n'
          '    print(refusal)             # the partner is the other molecule\n',
 'runs': 'python',
 'seen_in': (('literature/literature_identity_extraction.py',
              'MEANING: what each field is and is not, in the words the model reads; ASKED and NOT_ASKED: '
              "the contract's fields less what code stamps; validate_identity_answer: every check and the "
              'three rules between fields; identity_record_keys, identity_spans and with_identity: what is '
              'stored and where'),
             ('literature/literature_row_contract.py',
              'IDENTITY_FIELDS, SUBJECT_DATABASES, SUBJECT_TEXT_FIELDS, NAME_MAX_CHARS and NAME_MAX_WORDS, '
              'the temperature and pH ranges; normalize_identity_ref, comparable_identity_name and '
              'canonical_value, the rules code applies to what the model gives'),
             ('literature/literature_leaf_extraction.py',
              'IDENTITY_PARAGRAPH, the same rules in the instructions every kind gets; answer_schema and '
              "keep_leaf_record, where the block is added to the kind's form and checked on the very text "
              'the model read; leaf_record, where with_identity is called'),
             ('literature/literature_identity.py',
              'identity_compare and group_leaf_records: what code does with the stored features'),
             ('literature/literature_grader_record.py',
              'merged_record: reads the identity keys, their spans and identity_provenance when the records '
              'of one experiment are joined'),
             ('literature/literature_subject_resolution.py',
              'resolve_subject: the walk from the identifier, database, name and organism the model recorded '
              'to a database record and its sequence'),
             ('literature/literature_target.py',
              'SUBJECT_UNIDENTIFIED_STANDING: where a result whose protein has no sequence stands, low but '
              'not refused')),
 'leads_to': (('literature/lessons/literature_identity/group_leaf_records/records_of_one_experiment_are_grouped_by_what_both_state_and_merged_without_picking.py',
               'what code does with these features: the grouping into one grader per experiment and the '
               'merge of its records'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               "the quote rule this block shares with every kind's form"),
              ('literature/lessons/literature_leaf_extraction/extraction_instructions/one_instruction_text_per_kind_and_shared_rules_added_to_each.py',
               "the identity paragraph added to every kind's instructions"),
              ('literature/lessons/literature_leaf_extraction/extraction_state/one_standing_record_per_experiment_and_what_its_fields_count.py',
               'how the identity keys count among the fields a record states, and which record stands for '
               'one window'),
              ('literature/lessons/literature_subject_closeness/closeness_of_features/how_close_the_assayed_protein_is_to_the_target_is_measured_from_what_the_paper_gives_and_scales_its_standing_never_gating.py',
               'why the identifier and the organism are asked: the walk from them to a sequence, and how '
               'close that sequence is to the target'))}
