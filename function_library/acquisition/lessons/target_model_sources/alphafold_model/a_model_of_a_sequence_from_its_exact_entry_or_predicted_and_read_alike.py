LESSON = {'topic': 'A structure model for a sequence: the model of its exact entry, or a predicted model as the '
          'variant, both read alike from their own files',
 'use_when': 'an Episode has only a sequence and needs a model of its structure from a public source: taking '
             'the stored model of a database entry that holds exactly that sequence, or a prediction when no '
             "entry's model is to be had; reading how sure each model is of each residue on one scale; "
             "telling 'the source has nothing for this' apart from a failure",
 'files': ('task.py',),
 'says': "A model of a target's structure is found from its sequence alone by one of two paths that return "
         'the same facts, so a later step reads either alike: the model of a database entry whose sequence '
         "is exactly the target's, or a model predicted from the sequence itself. Either way the confidence "
         "is read from the model's own file and put on one scale, 'the source holds no model' comes back as "
         'a value, and every other failure raises.\n'
         'The path through an entry is two calls. uniprot_accessions_by_sequence(sequence) gives the entries '
         'that hold exactly this sequence, ordered reviewed first, then by annotation score, then by '
         "accession (the lesson on the exact match); no exact entry is {'status': 'not_found'}. "
         'alphafold_model(accession) then fetches the stored model of one entry: the prediction service is '
         'asked about the accession (the address built by alphafold_prediction_url, which refuses an '
         "identifier not of the service's form before any request); HTTP 404 means the service holds no "
         "model of the entry and comes back as {'status': 'not_found', 'accession'}; the reply must be "
         'exactly one entry for that accession; the file is taken only from the address that reply '
         'advertises, after _advertised_file_url has checked it, so this module builds no address of the '
         'service on its own. What a found model returns is everything the step keeps: the entry id and '
         "model version, the model's own sequence, the residues covered, the confidence mean and per residue "
         "worked out from the file, the service's own global figure kept apart from that mean "
         "('plddt_reported'), the address the file came from, and the file's bytes. The residue count read "
         "from the file is checked against the entry's own sequence: alphafold_model never sees the target, "
         "and it returns the model's sequence so that the caller can compare it with the target.\n"
         'The variant: esmfold_model(sequence) asks a prediction service for a model of the sequence and '
         'returns the same facts (residues, confidence mean and per residue, bytes), adjusted in five ways. '
         '(1) Its input is the sequence, sent as one POST; the sequence is refused before any request unless '
         'it is upper-case standard amino acids (the same test as the exact-match lookup), and the residue '
         "count read from the file must equal the sequence's length, so the model is of exactly that "
         'sequence. (2) It carries no entry id, version, reported global figure or address, because a '
         'prediction is no entry of a database, and a later test keyed by an accession is possible only for '
         "an entry's model, never for this one. (3) It has no not_found answer: every failure raises. (4) "
         'The service writes confidence on 0 to 1, and it is multiplied by ESMFOLD_PLDDT_SCALE to stand on 0 '
         "to 100 like the entry's model. (5) A sequence longer than ESMFOLD_MAX_LENGTH is refused with "
         'ValueError before any request.\n'
         "A designer wants the variant when no entry's model is to be had (no exact entry, or an entry the "
         "prediction service holds no model of) and a prediction will do in its place; the entry's model is "
         'what to take where a later step needs the accession and version of the model. Which source to try '
         'is left to the Episode that uses them: the job child that binds these offers each source not yet '
         'tried (a not_found is not asked again), offers the prediction only for a sequence within its '
         "limit, and tells its deciding model that only the entry's model carries an accession.\n"
         'Reading the confidence, for both: pdb_ca_confidence(pdb_bytes) takes the B-factor column of the '
         'C-alpha atom of each residue (ATOM records only), one (residue number, value) pair per residue, in '
         'file order, as the file writes it; _confidence then scales each value and rounds it to two places, '
         'takes the mean of the rounded values, and keeps the first and last residue numbers as the range '
         'covered. The mean is worked out from the file, not taken from what the service says about it. The '
         'reading refuses what it cannot read rightly: a file with no C-alpha atom, and a residue seen twice '
         '(keyed by chain, number and insertion code). Alternate locations are not told apart, so a file '
         'that has them, as an experimental structure may, is refused as a residue seen twice; the two '
         'prediction services write none. pLDDT says how sure the model is of itself; it is not similarity '
         'to anything, and a step that wants similarity does not take it from here.\n'
         'Failures, in every function of this file: _request returns the status and body whatever the '
         'status, and only a failure of the transport itself raises; a status the service should not give '
         "raises RuntimeError 'model_source_http_<status>:<service>'; a reply not of the documented form "
         'raises, with ValueError where the code checks the form (the prediction reply is not exactly one '
         'entry of the accession) and otherwise with the error of the read that failed (text that is not '
         'JSON, a field missing); a residue count that differs from the sequence raises ValueError. Nothing '
         "retries or repairs, and the step that called fails with the reason. The step's receipt keeps what "
         'the function returns and nothing is requested again on replay, so a value left out of the return '
         'is lost. Where the bytes of a reply that went badly must themselves be kept and checked later, the '
         'other design is right: a record that keeps the reply and describes what is wrong with it.\n'
         'How each request is made: one plain urllib request with a timeout, no redirect followed, a '
         'browser-like User-Agent that names no person, project or program (the structure service answers '
         "403 to a command-line client's agent, and the shared client of the structure sources sends its "
         'own, which is why that client is not used here), and no name, email, key or login. When one '
         'function makes two requests (the prediction, then the file) it sleeps between them.\n'
         'Fixed numbers: TRANSPORT_TIMEOUT_SECONDS (120) is a guard on one request; REQUEST_SPACING_SECONDS '
         '(3) is the pause between two requests of one function to one service; ESMFOLD_PLDDT_SCALE (100) is '
         "the ratio of the two services' scales, a fact of the format; two decimal places is how the values "
         'are kept. ESMFOLD_MAX_LENGTH (400) is the longest sequence the code sends to the prediction '
         'service, a limit on what the service is asked to take; the module marks it unverified (the service '
         "has a limit whose number no page reached gives; 400 is the figure recalled from the service's "
         'page; a sequence of 353 residues folded and nothing longer was tried), so a designer who learns '
         'the real limit changes it here. No decision of an Episode turns on any of them.',
 'shows': 'from function_library.acquisition.target_model_sources import ESMFOLD_MAX_LENGTH, '
          'alphafold_model, esmfold_model, pdb_ca_confidence\n'
          '\n'
          "line = 'ATOM  %5d  %-3s %3s %s%4d    %8.3f%8.3f%8.3f%6.2f%6.2f           %s'\n"
          "text = '\\n'.join([\n"
          "    line % (1, 'N', 'MET', 'A', 1, 0, 0, 0, 1, 48.31, 'N'),\n"
          "    line % (2, 'CA', 'MET', 'A', 1, 1, 0, 0, 1, 48.31, 'C'),\n"
          "    line % (3, 'CA', 'SER', 'A', 2, 2, 0, 0, 1, 62.22, 'C'),\n"
          "]).encode('ascii')\n"
          'assert pdb_ca_confidence(text) == [(1, 48.31), (2, 62.22)]\n'
          'try:\n'
          "    pdb_ca_confidence(b'REMARK nothing here')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'pdb_model_has_no_c_alpha_atoms'\n"
          'else:\n'
          "    raise AssertionError('a file with no C-alpha atoms must be refused')\n"
          'try:\n'
          "    esmfold_model('A' * (ESMFOLD_MAX_LENGTH + 1))\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'esmfold_sequence_longer_than_the_limit:' + str(ESMFOLD_MAX_LENGTH)\n"
          'else:\n'
          "    raise AssertionError('a sequence over the limit must be refused before any request')\n"
          'try:\n'
          "    alphafold_model('not an accession')\n"
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('an identifier not of the service form must be refused before any "
          "request')",
 'runs': 'python',
 'with': ('esmfold_model', 'pdb_ca_confidence'),
 'seen_in': (('acquisition/target_model_sources.py',
              'the same for every source: _request (one request, no redirect, status returned whatever it '
              'is), _refused (the failure text), _confidence (scale, round, mean, range) over '
              'pdb_ca_confidence, and the residue count compared after the reading; particular to '
              'alphafold_model: an accession in, 404 as not_found, exactly one entry, the advertised file, '
              'the pause between its two requests, entry id, version, reported figure and address returned, '
              "the count checked against the entry's own sequence; particular to esmfold_model: a sequence "
              'in and checked by _protein, the length limit, one POST, no not_found, ESMFOLD_PLDDT_SCALE, '
              'the count checked against the sequence given; uniprot_accessions_by_sequence: the first step '
              "of the entry's path"),
             ('acquisition/alphafold_acquisition.py',
              'alphafold_prediction_url and _advertised_file_url: the address of the prediction and the '
              'check of the file address the reply advertises, which alphafold_model uses rather than '
              'building its own'),
             ('tools/structure_search_child.py',
              'sources_offered: no source for a sequence PROTEIN_ALPHABET refuses, otherwise each source not '
              'yet tried whatever came of the try, and the prediction only within ESMFOLD_MAX_LENGTH; the '
              "get_model instructions to the deciding model: only the entry's model carries an accession and "
              "version, so the parent's tests keyed by an accession (its ligand transplants) are possible "
              'only for it, and a not_found is a completed unit that holds nothing and earns nothing')),
 'leads_to': (('acquisition/lessons/target_model_sources/uniprot_accessions_by_sequence/an_exact_sequence_is_found_by_a_checksum_and_then_compared.py',
               "the first step of the entry's path: how the entries that hold exactly the sequence are "
               'found'),
              ('acquisition/lessons/alphafold_acquisition/resolve_alphafold_file_selection/ask_only_for_what_a_kept_reply_advertised_and_keep_a_fetched_file_by_its_bytes_unread.py',
               'why the second request goes only to an address the first reply advertised, and the address '
               'check both paths share'),
              ('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'the other design for a failure: a reply that went badly kept and described rather than '
               'raised, where its bytes must be kept and checked later'),
              ('tools/lessons/structure_search_child/sources_offered/which_model_sources_are_still_worth_trying.py',
               "how these sources are offered to an Episode's deciding model, and the prediction left out "
               'over its length limit'))}
