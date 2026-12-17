LESSON = {'topic': 'One record vocabulary is copied for each kind of evidence: the copies hold the same forms and '
          'functions, two of them also keep plain (which makes a value plain dicts and lists before it is '
          'validated, named or sent), and one adds a code pattern and drops parse_fasta',
 'use_when': "keeping the closed records and form functions for several kinds of evidence, each kind's "
             'tools, readers, Episodes and stored measurements built on their own copy; or a tool that takes '
             'arguments, a scope or a selection from the runtime as read-only mappings and tuples and must '
             'check them against a form, write them as canonical JSON for a name or a signature, or send '
             "them to a model's provider",
 'files': ('task.py', 'messages/read_from_parent.py'),
 'says': 'The vocabulary works the same in every copy. Five files hold it, one for each kind of evidence: '
         'records/sequence_homology_evidence_domain.py, evolutionary_history_evidence_domain.py, '
         'gene_context_evidence_domain.py, structural_homology_evidence_domain.py and '
         'experimental_activity_evidence_domain.py. Read side by side they hold the same forms '
         '(RECORD_SCHEMAS, REASONING_SCHEMA, ATOM, ANCHOR, VISUAL_ANCHOR, the closed lists, the feature '
         'kinds taken from the grading module) and the same functions (canonical, identity, obj, '
         'validate_schema, source_location_inputs, aliased, SequenceRecord, parse_sequences); their lessons '
         'live with the sequence-homology copy and hold for all five. The evolutionary-history copy differs '
         'from the sequence-homology copy only in its first line; the gene-context copy only in its '
         "docstrings and in how two lines are laid out. Each kind's code imports its own kind's copy, so a "
         "change to one kind's vocabulary is made in its copy and reaches no other, and a change meant for "
         'all is made in each.\n'
         'What was adjusted, and where. (1) The experimental-activity and structural-homology copies add '
         'plain(value): every mapping (any Mapping, not only dict) becomes a dict and every tuple or list a '
         'list, all the way down; any other value is returned as it is, and no dict or list of the original '
         'is shared, so what comes back may be checked, changed and written without touching it. The other '
         'three keep the same plain in forms/<kind>_evidence_communication.py, and their code takes it from '
         'there. Which module holds it changes nothing in what it does. (2) The experimental-activity copy '
         'adds CODE, a pattern for a closed machine code (a letter or underscore, then letters, digits and . '
         ': + / - _, at most 128 characters); its comment names sheet component keys, reasons and provider '
         'names; a designer takes it where such a name must be checked as a closed machine code. (3) The '
         'experimental-activity copy has no parse_fasta; the other four have it: it reads FASTA through '
         "parse_sequences, as DNA or, with protein, as protein; a designer keeps it where a kind's code "
         "reads FASTA. (4) The module's docstring and that of source_location_inputs are worded differently "
         'from copy to copy; none of this changes what the code does.\n'
         'When a designer wants plain. The schema validator takes only a dict as an object and a list as an '
         'array, and canonical cannot write a mapping that is not a dict: a read-only mapping view handed '
         'over by the runtime is refused by validate_schema as the wrong type, a tuple as not an array, and '
         'canonical raises TypeError on the mapping. So a value that may arrive in another container is made '
         'plain once, at the entry of the function that validates, names or signs it, and the rest of the '
         'function works on the result. The library does this where the runtime hands values over: the '
         "storage of each kind of experiment's measurements in the literature code writes args = "
         'plain(arguments) and signs canonical of the arguments with plain(context.scope); the '
         'required-grading action makes the commit, its evidence processing and the scope plain at its '
         'entry, and checks and stores the commit from the plain copy; the model transport writes the '
         'schemas it places in a description as sorted compact JSON of plain(value); the structural-homology '
         'execution contracts make a value plain before validating it and write their own canonical over '
         "plain(value), with ensure_ascii off so non-ASCII text is kept as itself, where this module's "
         'canonical writes it as escapes. plain repairs nothing else: a set, a custom object or a number '
         'that is not finite stays as it is and is refused later by canonical or the validator.\n'
         'Which code is built on which copy. Sequence homology is the widest: its readers, jobs, tools, '
         'forms, acquisition and the sequence-homology and organism-identification Episodes; it serves '
         'NATIVE_EXECUTION_OPERATIONS to the timing of native jobs. Experimental activity is bound by the '
         'experimental-activity Episodes (obj, validate_schema, source_location_inputs, identity, '
         'canonical), by its literature code (storage, grading, reasoning) and the findings code, and its '
         'plain by its literature code (the storage modules, the required-grading action and others) and the '
         'model transport. The evidence-axis contracts and tools of sequence homology and experimental '
         'activity import METRIC_NAMES, OBSERVATION_KINDS and RECORD_SCHEMAS. Evolutionary history is '
         'imported by its readers, forms, tools, acquisition and its own literature code; gene context by '
         'its readers, acquisition, forms, tools, tool-grading artifacts, literature assets and the '
         'publication of fetched results; structural homology by its acquisition (PUBLICATION_ID_PATTERNS, '
         'ContractError), tool-grading artifacts (ContractError, canonical), literature assets '
         '(ContractError) and execution contracts (plain).\n'
         'Fixed number: the 128 characters of CODE bound the length of a code; no decision of an Episode '
         'turns on it. plain has none.',
 'shows': 'import types\n'
          'from function_library.records.experimental_activity_evidence_domain import plain, canonical, '
          'validate_schema, ContractError\n'
          "handed = types.MappingProxyType({'scope': ('a', 'b'), 'n': 1})\n"
          'try:\n'
          "    validate_schema(handed, {'type': 'object'})\n"
          'except ContractError as error:\n'
          "    print('as handed over:', error.detail)\n"
          'value = plain(handed)\n'
          "assert value == {'scope': ['a', 'b'], 'n': 1} and type(value) is dict\n"
          "validate_schema(value, {'type': 'object'})\n"
          'assert canonical(value) == \'{"n":1,"scope":["a","b"]}\'',
 'runs': 'python',
 'seen_in': (('records/sequence_homology_evidence_domain.py',
              'the plainest copy: the shared forms and functions, parse_fasta, no plain; the base the shared '
              'lessons are written on'),
             ('records/evolutionary_history_evidence_domain.py',
              'the sequence-homology copy with another first line; its kind takes plain from '
              'forms/evolutionary_history_evidence_communication.py'),
             ('records/gene_context_evidence_domain.py',
              'the same code with its docstrings worded for its kind and two lines laid out on one; its kind '
              'takes plain from forms/gene_context_evidence_communication.py'),
             ('records/structural_homology_evidence_domain.py',
              "adds plain, with Mapping imported at the module's top; keeps parse_fasta"),
             ('records/experimental_activity_evidence_domain.py',
              'adds plain and CODE, has no parse_fasta; the copy bound by the experimental-activity Episodes '
              'and literature code'),
             ('forms/*_evidence_communication.py',
              'the same plain, kept here for sequence homology, gene context and evolutionary history'),
             ('forms/structural_homology_evidence_execution_contracts.py',
              'plain from the structural copy before validating, and its own canonical with ensure_ascii '
              'off'),
             ('model_exchange/experimental_activity_evidence_action_transport.py',
              "_json: sorted compact JSON of plain(value) placed in the description sent to the model's "
              'provider'),
             ('literature/literature_required_grading.py',
              'execute: the commit, its evidence processing and the scope made plain at the entry; the '
              'commit is checked and stored from the plain copy'),
             ('literature/experimental_activity_evidence_literature_*_storage.py',
              'the arguments and the scope made plain before they are checked and signed')),
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/obj/a_record_is_a_closed_form_over_closed_vocabularies_and_what_does_not_fit_is_refused_whole_with_one_error_naming_the_place_and_the_rule.py',
               'the forms all five copies share and how a value is refused against them, the refusal plain '
               'is there to prevent'),
              ('records/lessons/sequence_homology_evidence_domain/identity/a_reference_is_made_from_the_content_so_the_same_content_is_the_same_reference_and_keeping_it_again_changes_nothing.py',
               'what canonical asks of the plain value it is given, and the reference made from it'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the same plain where the other three kinds keep it, and the strict and normalising copies a '
               'form check may take instead'))}
