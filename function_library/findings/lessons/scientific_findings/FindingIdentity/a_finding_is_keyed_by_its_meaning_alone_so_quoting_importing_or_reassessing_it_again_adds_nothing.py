LESSON = {'topic': "A finding is kept under a key made of its meaning alone (its question, the source's own claim, "
          'its qualification), with a source known by the identifier it asserts of itself and two '
          'representations of one claim joined only when an Episode declares it, so quoting, importing or '
          'reassessing it again adds nothing',
 'use_when': 'counting or crediting the distinct things an Episode has found, when the same result can reach '
             'the record again as a new quotation, a new import, another route to the same paper or a '
             'revised assessment; deciding when two fetched records are the same source; normalising typed '
             'records into one comparable form for a key, a deduplication or a comparison; letting an '
             'Episode say that two differently worded records state one claim without code guessing it',
 'files': ('credit.py', 'messages/internal_summary.py'),
 'says': 'The point. FindingIdentity(store).finding(assessment) gives {"finding_key", "identity_version", '
         '"meaning"}. The meaning is three things and nothing else: the question (the assessment\'s '
         'hypothesis, normalised), the source claim (which source asserted what) and the qualification the '
         'Episode declared on the finding. The key is the digest of the meaning with the version name of '
         'these rules, so equal meaning gives an equal key whatever record carried it. Left out on purpose, '
         "as the code's comment says, because none is an extra unit of information: the relation to the "
         'target, applicability, disposition, revision, account, Episode and the quotation. So a '
         'requotation, a re-import, or a revision that changes only the relation or the opinion keeps its '
         'key; another question, another source, another assertion or another qualification makes a new one. '
         'Code only compares what Episodes declared: it does not recognise synonyms and does not say whether '
         "the finding is true (the module's docstring). Three rules build the meaning, and they are one "
         'design: each removes a difference of quotation or registration and keeps every difference of what '
         'was found.\n'
         '\n'
         'A source is known by what it asserts of itself (source()). In this order: (1) a record a tool made '
         "by selecting cells from one parent workbook is that workbook's original cells, so a page, filter "
         "or header selection is not a new source, and the article's DOI is not used, since one article's "
         "DOI could cover different supplements; (2) if the record's own publication identifiers hold two "
         'values in any one namespace, the identity is those values kept as conflicting, with provider, '
         'accession, version and artifact, never resolved by choosing one (the DOI is lower-cased only after '
         'this test, so two cases of one DOI inside one record are a conflict, while across records they '
         'agree); (3) otherwise the first of DOI (lower-cased), PubMed Central id, PubMed id, as given; an '
         'identifier in any other namespace is not used; (4) with none of these, provider, accession, '
         'version and the content artifact together, because a routing or request accession is not '
         'necessarily an identity the source asserts: such records merge only when all four agree. '
         'Bibliography text and quotation windows never count. So one paper reached by two requests or two '
         'providers is one source without any declaration.\n'
         '\n'
         'A reference is replaced by the identity of what it points to (value(), entity()). Merged: lists '
         'under keys ending in "_refs", and "roles" and "attributes", become sorted sets without repeats, '
         'since their order is no meaning; a float with an integral value becomes an integer, since 1 and '
         '1.0 state no different precision. Kept in order: every other list (mapping paths and construct '
         "order mean something) and a product's parents. Kept apart: an input or read subject by its own "
         'original identity, since two equal sequences or extents do not make the same material; a derived '
         'product by its sequence, molecule, derivation, contexts, footprint, mapping and parents, since the '
         'same original coverage is not enough; an artifact by its content reference; a term of a '
         'source-local vocabulary by its source, type and label, but a shared-vocabulary term by namespace, '
         'accession and type; a reference by its label if extracted and by accession (and member) if '
         'registered; a context, a source-local term and a reference also by their source. A record type the '
         'code has no rule for keeps its own identity rather than an equality guessed from its wording, so a '
         'new kind stays distinct until a rule for it is written.\n'
         '\n'
         'Two representations become one claim only when an Episode declares it (source_claim()). An '
         'assessment may name in same_source_claim_as_ref an earlier assessment of the same underlying '
         'claim; the chain is followed to the first record that names none, and its source and assertion are '
         "the source claim of every record on the way. So the later record's own source and wording no "
         'longer enter the key: two records whose sources differ in every field share one key once the later '
         'declares the earlier and their question and qualification match. The chain cannot loop, because '
         'each link names an already existing immutable record; it is followed with no limit on its length. '
         "Whether two claims are one is the declaring Episode's own reasoning; what is checked when the "
         'declaration is written is only that it names an assessment that carries a typed finding. A '
         'correction is another declaration with another effect (replaces_refs: the earlier finding leaves '
         'the current set), taught with finding validity.\n'
         '\n'
         'The circumstance. Use this where progress is a gathering of things that each add to what is held: '
         'credit is then paid per distinct key (project_finding_progress counts distinct keys of the known '
         'findings that are still valid), so restating a result earns nothing and a different result earns. '
         'A known finding keeps counting through a revision that changes only its representation or opinion '
         'when some current valid record has its key. The same source() keys lead sources, so a paper held '
         'under two records is one lead. Where the Episode instead improves one answer, progress is the rise '
         'of the best task score and a key of findings is not what is counted. Where only the Episode that '
         'read the sources can tell that two wordings say the same thing, give it the declaration; where a '
         'shared identifier already exists, source identity agrees without one.\n'
         '\n'
         'Use one FindingIdentity for one pass over the records: its caches of entities, sources and claims '
         'grow with what it meets and are never emptied, so they belong to one projection and are dropped '
         "with it. The version name is hashed into the key and written into the progress policy's record, so "
         'a change of these rules shows as a change of what the credit counts, and '
         'ScientificFindingProgress.received_axis_credit refuses a received projection whose policy record '
         'differs from its own, so a count made under other rules is not taken in. Fixed numbers: the 24 hex '
         'digits of the digest are a practical width of an identifier; no decision of an Episode turns on '
         'it.',
 'shows': 'from function_library.findings.scientific_findings import FindingIdentity\n'
          '\n'
          'class Store:\n'
          '    def __init__(self, rows):\n'
          '        self.rows = rows\n'
          '    def get(self, ref):\n'
          '        return self.rows[ref]\n'
          '\n'
          'def source(accession, identifiers):\n'
          '    return {"provider": "p", "accession": accession, "version": "1", "artifact_ref": "art_" + '
          'accession,\n'
          '            "publication_identifiers": identifiers}\n'
          '\n'
          'def assessment(ref, observation, value="dna", kind="none", same_as=None):\n'
          '    claim = {"subject_refs": ["in1"], "predicate": "binds", "value": value, "context_refs": []}\n'
          '    return {"id": ref, "hypothesis_ref": "hyp1", "observation_ref": observation,\n'
          '            "investigation_finding": {"same_source_claim_as_ref": same_as, "source_claim": '
          'claim,\n'
          '                                      "qualification": {"kind": kind}}}\n'
          '\n'
          'rows = {"in1": {"record_type": "input"},\n'
          '        "hyp1": {"record_type": "hypothesis", "subject_refs": ["in1"], "predicate": '
          '"localizes_to",\n'
          '                 "value": "membrane", "context_refs": []},\n'
          '        "src1": source("a1", [{"namespace": "doi", "value": "10.1/AB"}]),\n'
          '        "src2": source("a2", [{"namespace": "doi", "value": "10.1/ab"}]),\n'
          '        "src3": source("a3", []),\n'
          '        "obs1": {"source_ref": "src1"}, "obs2": {"source_ref": "src2"}, "obs3": {"source_ref": '
          '"src3"}}\n'
          'rows["as1"] = assessment("as1", "obs1")\n'
          'rows["as4"] = assessment("as4", "obs3", value="DNA", same_as="as1")\n'
          'identity = FindingIdentity(Store(rows))\n'
          'key = lambda row: identity.finding(row)["finding_key"]\n'
          '# the same claim of the same paper reached by another record: one key\n'
          'assert key(rows["as1"]) == key(assessment("as2", "obs2"))\n'
          '# another qualification is another finding\n'
          'assert key(rows["as1"]) != key(assessment("as3", "obs1", kind="different_source_subject"))\n'
          '# another source and wording: one key only when declared\n'
          'assert key(rows["as4"]) == key(rows["as1"])\n'
          'assert key(assessment("as5", "obs3", value="DNA")) != key(rows["as1"])\n'
          '# references become sets, 1.0 becomes 1, other lists keep their order\n'
          'assert identity.value({"subject_refs": ["in1", "in1"], "n": 1.0}) == '
          'identity.value({"subject_refs": ["in1"], "n": 1})',
 'runs': 'python',
 'seen_in': [('findings/scientific_findings.py',
              'FindingIdentity: finding() puts the meaning together and keys it; source() the order of '
              'source identity; value() and entity() the rule for sets, ordered lists, numbers and each '
              'record type; source_claim() follows the declared chain'),
             ('records/experimental_activity_evidence_domain.py',
              'canonical() and identity(): the sorted-key JSON text and the sha256 digest cut to 24 hex '
              'digits that make the key; the investigation_finding form, whose parts (source_claim, '
              'qualification, same_source_claim_as_ref) are what the key reads'),
             ('findings/investigation_progress.py',
              'one FindingIdentity per pass keys every current retained finding and every known one; credit '
              'is one unit per distinct key, and a known record whose key some current record holds still '
              'counts'),
             ('findings/finding_validity.py',
              'which assessments are current once corrections have replaced others; the pass keys only '
              'those'),
             ('literature/literature_reasoning.py',
              'relevant_lead_sources keys each lead by source() so one paper reached twice is one lead'),
             ('gene_annotation_episode/scientific_findings.py',
              'validate_finding: what is checked when a declaration is written: the named earlier record is '
              'an assessment with a typed finding; nothing checks that the two claims are one'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'finding_progress: the projection over the assessments the Episode holds, where distinct keys '
              'become credit')],
 'leads_to': (('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'how the distinct keys become the credit of a gathering Episode, and what a correction does '
               'to the count'),
              ('literature/lessons/experimental_activity_evidence_literature_investigation_prompt/experimental_activity_evidence_literature_investigation_prompt/a_finding_is_a_source_bound_proposition_asked_of_one_question_and_a_commit_writes_it_as_ordered_rows.py',
               'what the model is told one finding is, and when it declares two records one claim or one a '
               'correction of another'),
              ('records/lessons/sequence_homology_evidence_domain/obj/a_finding_keeps_what_the_source_asserted_apart_from_how_it_bears_on_the_question_and_states_its_limit_and_its_withdrawal_as_words_of_closed_lists.py',
               'the form in which the meaning this key reads is written'),
              ('findings/lessons/finding_validity/FindingValidity/what_still_stands_is_worked_out_from_revisions_and_correction_links_never_stored_as_a_flag.py',
               'the other declaration, replaces_refs, which takes a finding out of the current set where '
               'same_source_claim_as_ref only joins two records under one key'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'the same principle in the credits of the example Episodes: for every way the same evidence '
               'can come back, what counts as the same and how a repeat is priced at nothing'))}
