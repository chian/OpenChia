LESSON = {'topic': 'A held thing of the same kind, inputs and settings is found before a job would make it again: a '
          'key made by code says what counts as the same, the launch check shows the decider the held row, '
          'and the credit prices the repeat at nothing; where the key is the row itself, a repeat is the '
          'next revision of one record',
 'use_when': 'a step is about to launch a slow or costly job (a search, an alignment, a database build, an '
             "outside service's application) and should look first for a result already held from the same "
             'inputs and settings, the way workflow systems cache their steps; deciding what makes two '
             'requests the same, and what a repeat costs and earns',
 'files': ('task.py', 'credit.py', 'messages/msg_to_child.py'),
 'with': ('reuse_key',),
 'says': 'Before a job that would make a thing is launched, compute the key of what it would make (its kind, '
         'the references of what it would use, its settings) and look among the held rows for one with that '
         'key. A hit means the thing is already held: the decider is shown that row instead of a launch, and '
         "the credit pays the repeat nothing. What counts as 'the same' is decided once, by code, in what "
         'goes into the key.\n'
         '\n'
         'How it works. reuse_key(kind, used, settings) is the SHA-256 of the canonical JSON of the kind, '
         'the sorted set of the references in used, and the settings; an unknown kind raises. The inputs '
         'count as a set (their order and repeats do not change the key); the settings are taken as given, '
         "so a caller sorts any list it puts there (the alignment's candidates, the MetaCATS groups). "
         'record_product stores the key in every row; find_reusable(reader, kind, used, settings) selects '
         'the held rows with that key and returns the first in receipt order, or None. Which of several '
         'equal-keyed rows comes first is a choice no Episode makes: they were made from the same inputs and '
         'settings. The lineage (derived_from), the activity (generated_by) and the locations are not in the '
         'key, so a thing made by another job, or returned by a child, from the same inputs and settings is '
         'found as well. The key says only that the same inputs and settings were given; it says nothing of '
         'how good the result is.\n'
         '\n'
         'The design is in choosing used and settings: put in used every input the thing is a function of, '
         "and in settings every parameter that would change it. The library's choices: an alignment by [the "
         "target's sequence, the search, the feature group file] with the application, aligner, alphabet and "
         'sorted candidates; a search report by [the query sequence] with the application, program and '
         'database; a MetaCATS report by [the group file] with the application, the p-value and the sorted '
         'group names; a profile scan or a classification by [the query sequence, the artifact of the '
         "reference database's manifest, which stands for that database, and the taxonomy's artifact where "
         "one is read] with the run's settings; a graded sheet by the graded artifacts with the provider and "
         "the sheet's schema; a clustering's settings carry the digest of the mcl executable, so another "
         'build of the program is another key, while the search and alignment keys name no program version. '
         "Because an artifact's reference is the digest of its bytes, a step can compute the reference of an "
         "input it has not stored yet (feature_group_ref, group_artifact_ref: 'artifact_' and the SHA-256 of "
         'the file it would stage) and look before anything is made.\n'
         '\n'
         "What a hit does. In the head's credit a repeat is priced at nothing while the choice stays "
         'offered: metacats_refused calls reusable_report, so a MetaCATS report of groups already held has '
         'max potential 0; msa_refused gives 0 to an alignment whose held product names the same search in '
         'used and the same sorted candidates in its settings (it reads the alignment rows the internal '
         'summary lists, by those two parts of the key, not by the whole key). Both also count as a repeat a '
         "commission already made whose job is not being continued. The outside-service job child's "
         "check_launch, when it is given the held row, adds '<kind>_already_held' with that row's reference "
         'to the things to fix, so the decider sees the row it already has. The lookup sees only rows the '
         'Episode holds, which is why the head hands its alignment rows down with a commission. The '
         'all-against-all child does it by kind instead of key: a step whose kind is already held has max '
         'potential 0, and its database, matrix and committed clustering are each credited once.\n'
         '\n'
         "What prepared_data adjusts. Its key is the row's own identity: data_key, made by the preparation "
         "form as the first 24 hexadecimal characters of a digest of the kind, the SHA-256 of the input's "
         "bytes and every option; the executable's digest is recorded in the row but is not in the key. A "
         'preparation launch looks up no held row (preparation_problems checks none): a repeated build runs, '
         'and its row is the next revision of the same record, so a build retried after a failure turns the '
         'same row usable. prepared_credit keeps a repeat from being paid: it counts distinct usable keys '
         'and leaves out the keys the parent already held (the all-against-all child, which needs one '
         'database, credits it by its kind being held instead). The 24 characters only shorten the label; no '
         'decision turns on them.\n'
         '\n'
         'Circumstance. Look a thing up by a key kept in its label (data_products) where the job is slow, '
         'costly or run on an outside service, where several things may be made from the same inputs with '
         'different settings, and where the decider should be shown what it already has before it spends on '
         "a launch. Make the key the row's own identity (prepared_data) where one request has one record "
         'whose latest outcome is what counts, and the repeat is kept from earning by a credit over distinct '
         'keys.',
 'shows': 'from function_library.records.data_products import find_reusable, reuse_key\n'
          '\n'
          "key = reuse_key('protein_sequences', ['artifact_b', 'artifact_a', 'artifact_a'], {'program': "
          "'blastp'})\n"
          "assert key == reuse_key('protein_sequences', ['artifact_a', 'artifact_b'], {'program': "
          "'blastp'})\n"
          "assert key != reuse_key('protein_sequences', ['artifact_a', 'artifact_b'], {'program': "
          "'blastx'})\n"
          '\n'
          'class Table:\n'
          "    rows = [{'id': 'row_1', 'reuse_key': key}]\n"
          '    def select(self, where=None):\n'
          '        return [r for r in self.rows if where is None or all(r[k] == v for k, v in '
          'where.items())]\n'
          'class Reader:\n'
          '    def table(self, declaration):\n'
          '        return Table()\n'
          '\n'
          "assert find_reusable(Reader(), 'protein_sequences', ['artifact_a', 'artifact_b'], {'program': "
          "'blastp'})['id'] == 'row_1'\n"
          "assert find_reusable(Reader(), 'protein_sequences', ['artifact_a'], {'program': 'blastp'}) is "
          'None',
 'runs': 'python',
 'seen_in': (('records/data_products.py',
              'reuse_key and find_reusable; record_product stores the key in every row'),
             ('records/prepared_data.py',
              "the adjusted form: data_key is the table's key, so a repeat revises one row; prepared_credit "
              'counts distinct usable keys less known_keys'),
             ('forms/blast_preparation_job.py',
              "compile_preparation: the 24-character key from the kind, the input's digest and the options"),
             ('tools/bvbrc_msa_alignment.py',
              'reusable_alignment, settings_of and feature_group_ref: the key computed before anything is '
              'staged'),
             ('tools/bvbrc_blast_search.py',
              'reusable_search and search_settings: the query sequence, program and database'),
             ('tools/bvbrc_metacats_search.py', 'reusable_report, settings_of and group_artifact_ref'),
             ('tools/bvbrc_job_child.py',
              "check_launch: a held product it is given becomes '<kind>_already_held' with the row's "
              'reference'),
             ('tools/all_vs_all_run.py',
              'cluster: the software digest in the settings; a try whose bytes are held is the same '
              'clustering'),
             ('grading/sequence_homology_evidence_tool_grading_artifacts.py',
              'record_grading_product: the same artifacts graded by the same grader give the same key'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'msa_refused and metacats_refused: a held repeat priced at 0, still offered'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              '_bvbrc_msa: the held alignment rows handed down with the commission, so that the child holds '
              'them'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/credit.py',
              'max_potential 0 for a step whose kind is held')),
 'leads_to': (('records/lessons/data_products/record_product/a_made_thing_is_one_typed_row_with_its_provenance_passed_and_asked_for_by_reference.py',
               'the row the key is kept in: how it is written, passed and asked for by kind, and the two '
               'forms of it'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'the credit design a repeat priced at nothing is one case of, with the other ways the same '
               'evidence comes back and how each is paid once'),
              ('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'the credit over distinct usable keys that keeps a repeated build of the prepared form from '
               'earning'))}
