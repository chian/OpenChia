LESSON = {'topic': "The key of a prepared product is a digest of the input's bytes, the kind and every option, so the "
          'same request always has the same name',
 'use_when': 'naming a built artifact (a database, a masked set) so that asking again for the same thing '
             'finds the same record, is held under the same key and earns no second credit, without anyone '
             'choosing a name',
 'files': ('task.py', 'credit.py'),
 'says': "compile_preparation computes the plan's key as the first 24 hexadecimal characters of a digest of "
         "the kind, the sha256 of the input's bytes and the options. For a database build the options are "
         'exactly the molecule, parse_seqids, hash_index and db_version; for masking they are every field of '
         'the commission except input_ref, so a changed window, level or output format is a different key. '
         'The input enters by the digest of its bytes, not by the reference that names it: the same FASTA '
         'stored twice under two references is the same product. For a database build the key is also the '
         "database's title (makeblastdb -title), so there is no human-chosen name and no free text in the "
         'commission. The key is what the record of the product is keyed by (records/prepared_data.py), and '
         "what the record's credit counts: a usable record is progress once per distinct key, and a repeat "
         'of a held key and a record that is not usable earn nothing (prepared_credit). So a resumed or '
         'repeated request writes the same row and cannot be paid twice. Use this when what an Episode may '
         'ask for is a closed set of values: a digest of those values and of the input is then a complete '
         'name. It is the wrong name where a result depends on something that is not in the digest (a '
         "program's version or the resource it ran on): the plan records the executable's digest and the "
         'record names the resource, but the key does not include them. The length 24 only shortens the '
         'label; no decision of an Episode turns on it.',
 'seen_in': (('records/prepared_data.py',
              'PREPARED_DATA is keyed by data_key, and prepared_credit counts distinct usable keys not '
              'already held'),
             ('jobs/blast_preparation_run.py', "establish_prepared writes the row under the plan's key")),
 'leads_to': (('forms/lessons/blast_preparation_job/compile_preparation/what_is_known_before_launch_names_the_product_and_is_what_the_build_is_checked_against.py',
               'the whole preparation this key is one part of: the input counted and refused before launch, '
               'and the build established only by checks that can succeed, each a comparison with those '
               'counts'),)}
