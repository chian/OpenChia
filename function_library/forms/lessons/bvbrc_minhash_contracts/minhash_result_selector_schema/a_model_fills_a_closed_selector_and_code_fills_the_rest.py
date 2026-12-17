LESSON = {'topic': 'A closed schema for a choice an Episode makes, whose conditions tie each field to the choice and '
          'to its evidence',
 'use_when': 'an Episode must say, in a structured reply, whether to use a saved result or the native one '
             'and which numbers it supplies, and the reply must be refused by the schema before any code '
             'looks at it',
 'files': ('task.py',),
 'says': 'minhash_result_selector_schema returns a fresh copy of a JSON schema that accepts either an empty '
         'object (nothing is supplied) or a selector. Every object in it is closed: all listed properties '
         'are required and no other is allowed, so the reply has one shape and a field cannot be left out or '
         'added. The selector holds a version constant, a mode (native_result or saved_sheet), a reference '
         'to a saved result and the list of pair-metadata records.\n'
         'The conditions keep the fields consistent with the choice instead of leaving it to the model: when '
         'the mode is native_result the saved-result reference must be null and otherwise it must be a '
         'reference, and for each of the four supplied numbers a null number requires that no evidence entry '
         'names it while a number requires exactly one. The identifiers are given as patterns anchored with '
         '(?![\\s\\S]) rather than a bare end anchor, so a trailing newline cannot slip through; the '
         'references carry a format and namespace marker (source, execution_result) naming the kind of '
         'identifier each is.\n'
         'The schema describes the shape; validate_minhash_result_selector states the same rules in code. A '
         'schema like this is for a reply that a model fills and a harness can check against a schema; where '
         'the structure comes from code the validator alone does the same refusing.',
 'shows': 'from function_library.forms.bvbrc_minhash_contracts import minhash_result_selector_schema\n'
          'schema = minhash_result_selector_schema()\n'
          "print(len(schema['oneOf']), schema['oneOf'][0]['additionalProperties'])\n"
          "schema['oneOf'].clear()\n"
          "print(len(minhash_result_selector_schema()['oneOf']))\n",
 'runs': 'python',
 'seen_in': (('forms/bvbrc_minhash_contracts.py',
              '_metadata_schema holds the per-record conditions (if the number is null then no evidence '
              "names it, else exactly one does) and the selector's own allOf holds the mode condition"),),
 'leads_to': (('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the same rules checked in code'),
              ('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'where this choice sits in what a parent is handed: the model fills the selector, and code '
               'checks that each supplied number binds to exactly one evidence entry and agrees with the '
               'selector before the saved numbers become facts'))}
