LESSON = {'topic': 'A closed vocabulary of ours, and how an outside word enters it: the one list of feature types '
          "with its nesting by type, a table that matches a database's own type to ours and gives None for a "
          'value not confirmed yet, and the list of wordings that say nothing is known, which name no '
          'candidate and are counted',
 'use_when': 'an Episode states, scores or passes up a word from a fixed set (the type of a feature, a '
             'category, a kind) while its evidence comes from outside sources that use their own words; '
             "matching a database's own vocabulary onto one's own without guessing a value nobody has "
             "confirmed; recognising the names a database gives when nothing is known ('hypothetical "
             "protein', 'uncharacterized protein') so they are counted and not taken for an answer; a form "
             'field that names a type; deciding whether two located candidates are rivals or one holds the '
             'other',
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py', 'messages/internal_summary.py'),
 'says': 'The point. Every word an Episode scores or passes on about what a thing is comes from one closed '
         "list of the code base's own, held once, and every outside word is put into that list by a small "
         'table of data that guesses nothing. Three tables, one for each kind of word, show the one design '
         "with two adjustments: the list itself (feature_types); the matching of one outside database's type "
         'to a type of the list (database_feature_types); and the outside wordings that say nothing is known '
         '(uncharacterized_labels). What all three do alike. Each holds data and at most one lookup: it '
         'reads no file, asks no model and makes no choice. Each is a fact of the code base or of a '
         'database, with no number to tune, so none takes a decision from an Episode. The two that match an '
         'outside word (database_feature_types and uncharacterized_labels) match the whole value, never a '
         'word found inside it. And each gives what it does not settle a place of its own, so that it stays '
         "visible instead of being dropped or guessed: the list has its own words for 'says nothing' "
         "('sequence_region', a stretch that states no type; the strand '.', a statement that names no "
         'strand); an outside type not matched yet is None; a label of ignorance is a match that is counted. '
         'What to do with that place is decided by each reader, and the readers differ (below); the tables '
         'decide nothing. THE LIST (feature_types: data only, imports nothing). KINDS, the types a feature '
         'may have; ABOVE, for each type every type that can hold it, the nearest first and sequence_region '
         "last; CODING ('CDS'); PROTEIN_PARTS (mature_peptide, protein_domain, protein_site, protein_motif, "
         "protein_structural_element), which within a coding sequence are read in its frame; STRANDS ('+', "
         "'-', '.'). It is held once, publicly, by the feature calling code, and everything that names a "
         "type reads it: the feature record of each evidence domain takes its 'kind' from an enum made of "
         'KINDS; the converters of tools type their statements with it (a gene finder states CODING only); '
         'the feature calling credit writes ABOVE into its own record (types_above) and counts a nucleotide '
         "search's possible readings as two strands times KINDS; the sequence homology head's return form "
         'offers only KINDS for a type (a choice field); and the return forms of feature calling and of the '
         'root offer only KINDS and STRANDS for the type and strand of a feature call and of a claim that '
         'waits (choice fields, read through feature_candidates). So a designer who needs a new type adds it '
         'here, once, and no Episode keeps a list of its own. The nesting is by type, not by size: within a '
         'gene a motif, a secondary structure or a protein region (an ATP binding site) is nested, but two '
         'proteins are not, so no type is under itself and two coding sequences that share letters are never '
         'one inside the other. A regulatory element is under neither a gene nor a mobile element: what '
         'links a gene with its regulatory elements is the transcription unit (an operon is one). Mobile '
         'element and repeat stand alone under sequence_region, which is above every type. mature_peptide (a '
         'protein cut out of the translated one) sits under the coding sequence and above protein domains, '
         'sites, motifs and structural elements; tRNA and rRNA are kinds of ncRNA; an RNA structural element '
         'can sit in any RNA gene. ABOVE lists what CAN hold a type and nothing requires it: every type can '
         'stand alone when what would hold it has not been found. Its readers in the scoring of feature '
         "calls (feature_candidates): within (a slot lies within another when the other's type is in its "
         'ABOVE, their strands agree, its letters are inside, and a part of a protein is in the coding '
         "sequence's frame), so that a whole has the support of its parts and nested candidates are never "
         'rivals (rivals are slots of the competing types, gene, CDS, tRNA and rRNA, that are neither one '
         'slot nor nested and share enough letters); measurable (a test that covers some types can measure a '
         'slot of one of those types or of a type above or below one: a gene finder that states coding '
         'sequences speaks to a gene and to a protein domain, not to a tRNA); and every ordering that puts '
         'the outer type first (slots tied on score, the statements of one test, the slots a test is the '
         'first to call), which counts the types above each (len(ABOVE[kind])). The hierarchy is for located '
         'candidates that can both nest and compete, as feature calls are; among candidate taxa, too, nested '
         'candidates are never rivals. ADJUSTMENT 1: AN OUTSIDE TYPE, MATCHED BY A TABLE OF CONFIRMED VALUES '
         "THAT GROWS (database_feature_types). bvbrc_feature_kind(value) gives our type for BV-BRC's own "
         "feature_type of a genome feature, from BVBRC_FEATURE_TYPE ('CDS' -> CDS, 'mat_peptide' -> "
         "'mature_peptide'), and None for a value the table does not hold, matched as the database writes it "
         "('cds' is None too). The table holds only values that plainly match one of our types by name and "
         'were confirmed as values the database really uses; the module names what each entry stands on (the '
         "database's own client code filtering on it, the feature ids of stored real hits carrying it as "
         'their type, stored real hits of a search carrying it). It is to be extended: a value is added when '
         'it is confirmed and its type decided. A value not in it is never counted as absent and never put '
         "under a guessed type, and the database's value stays in the stored records exactly as given. Its "
         'two readers each treat None as they need: the BLAST claim converter (blast_claims) passes over a '
         'hit whose type is not matched, as it passes over a hit of a nucleotide database that states no '
         'type (an entry of a database of whole genomes): such a hit states no feature and makes no claim, '
         'while a hit of a protein database that states no type at all is a coding sequence. '
         'candidate_measurements counts the types of the hits behind each candidate annotation, with '
         'hits_with_unmapped_feature_type and hits_without_feature_type kept apart, the three counts adding '
         "up to the candidate's hits; the sequence homology head can return them to its parent as "
         "candidate_hit_feature_kinds, types of the list and counts only, never the database's own words, "
         'and they enter no score and no credit there; the parent keeps them on its rows, where they enter '
         'no score. A designer wants this adjustment for an outside vocabulary whose values are not known in '
         'full: the table grows as values are confirmed, and where things are counted by type, what is not '
         "matched yet is counted apart. The scan converter's table of a database's RNA family types "
         '(infernal_calls.RFAM_TYPE_KIND) is the other case: it holds every type label of the release it was '
         'read from, the labels being few, and a label it lacks raises KeyError. So as the code stands an '
         'unknown label leaves the whole scan without a call sheet, while an unknown type drops one hit of a '
         'search. ADJUSTMENT 2: OUTSIDE WORDS THAT SAY NOTHING IS KNOWN (uncharacterized_labels). '
         'is_uncharacterized_label(name) is True when the whole name, with case, the British spelling '
         "'uncharacterised' and spacing set apart, IS one of UNCHARACTERIZED_LABELS: 'hypothetical protein', "
         "'conserved hypothetical protein', 'uncharacterized protein', 'putative uncharacterized protein', "
         "'protein of unknown function', the standard wordings of the sequence databases for function "
         "unknown. A name that says more ('DUF2497 domain-containing protein', 'hypothetical protein YqgF': "
         'a family, a domain, a locus) is not one: it states something about the protein. Such a label is a '
         'label of ignorance, not of positive knowledge: it says that proteins like the target exist and '
         'nobody has characterized them. So it names no candidate, earns no credit and is told apart from '
         'nothing; but it is counted, so that many uncharacterized matches stay visible, as the start of a '
         'separate investigation (what the organisms that carry such a conserved protein all lack a gene '
         'for, for instance). Unlike adjustment 1, case, spelling and spacing are set apart here before the '
         'whole name is compared; the type of adjustment 1 is compared exactly as the database writes it. '
         'Its readers again choose: candidate_measurements drops every such name from the candidates and '
         'counts a hit all of whose names are such labels as uncharacterized, kept with its value and its '
         'protein family (uncharacterized_hit_count, uncharacterized_best_value, uncharacterized_families in '
         "the head's own view and its return); the BLAST claim converter passes such a hit over as making no "
         "call, neither agreeing nor disagreeing with the calls around it, but keeps 'conserved hypothetical "
         "protein' as a call, by the rule of reading a hit list its description states (unknowns are not "
         'counted as calls, except conserved hypotheticals). Fixed numbers: none. The lists and tables are '
         'facts of the code base and of the databases, held inside code that scores and reads, and no '
         'decision of an Episode turns on them.',
 'shows': 'from function_library.grading.database_feature_types import bvbrc_feature_kind\n'
          'from function_library.grading.feature_types import ABOVE, CODING, KINDS, PROTEIN_PARTS, STRANDS\n'
          'from function_library.grading.uncharacterized_labels import is_uncharacterized_label\n'
          '\n'
          '# the one list: every type has what can hold it, sequence_region above all, nesting by type\n'
          "assert set(KINDS) == set(ABOVE) and STRANDS == ('+', '-', '.')\n"
          "assert ABOVE['sequence_region'] == () and all(kind == 'sequence_region' or ABOVE[kind][-1] == "
          "'sequence_region' for kind in KINDS)\n"
          'assert all(kind not in ABOVE[kind] for kind in KINDS)          # no type is nested in itself\n'
          "assert 'gene' not in ABOVE['regulatory_element'] and 'transcription_unit' in "
          "ABOVE['regulatory_element']\n"
          'assert all(CODING in ABOVE[part] for part in PROTEIN_PARTS)     # every part of a protein can sit '
          'in a coding sequence\n'
          '\n'
          '# an outside type: matched to a type of the list, or None when not confirmed yet, matched as '
          'written\n'
          "assert bvbrc_feature_kind('CDS') == CODING and bvbrc_feature_kind('mat_peptide') == "
          "'mature_peptide'\n"
          "assert bvbrc_feature_kind('tRNA') is None and bvbrc_feature_kind('cds') is None\n"
          '\n'
          '# a label of ignorance: the whole name, case, spelling and spacing apart; a name that says more '
          'is not one\n'
          "assert is_uncharacterized_label('  Uncharacterised   protein ')\n"
          "assert not is_uncharacterized_label('hypothetical protein YqgF')\n"
          "assert not is_uncharacterized_label('DUF2497 domain-containing protein')\n",
 'runs': 'python',
 'seen_in': (('grading/feature_types.py',
              'the list itself: KINDS, ABOVE (the nearest holder first, sequence_region last), CODING, '
              "PROTEIN_PARTS, STRANDS with '.'; data only, imports nothing; the hierarchy drawn in its "
              'docstring'),
             ('grading/database_feature_types.py',
              'adjustment 1: BVBRC_FEATURE_TYPE holds only confirmed values, each with what it stands on in '
              'the docstring; bvbrc_feature_kind gives None for a value not held; imports only CODING from '
              'the list'),
             ('grading/uncharacterized_labels.py',
              "adjustment 2: UNCHARACTERIZED_LABELS, the databases' standard wordings for function unknown; "
              "is_uncharacterized_label compares the whole name with case, 'uncharacterised' and spacing set "
              'apart; imports nothing'),
             ('grading/blast_claims.py',
              "_kind: a hit's type through bvbrc_feature_kind, a protein database's untyped hit a coding "
              'sequence, None passed over in hit_statements; _label: a label of ignorance makes no call '
              "except 'conserved hypothetical protein'; covers [CODING] for a protein database, every KIND "
              'for a nucleotide one'),
             ('grading/candidate_measurements.py',
              '_hit_feature_kinds: the three counts per candidate (matched types, unmapped, without a type) '
              'that add up to its hits; uncharacterized_hits and product_*: labels of ignorance dropped from '
              'the candidates and their hits counted with value and family'),
             ('grading/feature_candidates.py',
              "within, nested, rivals and measurable read ABOVE; _order, _statements and the credit's order "
              'of new slots put the outer type first by len(ABOVE[kind]); COMPETING and IN_CODONS are built '
              'from CODING and PROTEIN_PARTS'),
             ('grading/prodigal_calls.py', 'a gene finder states CODING only'),
             ('grading/infernal_calls.py',
              'RFAM_TYPE_KIND, the other way to hold an outside vocabulary: every label of the release, few '
              'in number; a label it lacks raises KeyError'),
             ('records/*_evidence_domain.py',
              "FEATURE_KINDS = list(KINDS), the enum of a feature record's 'kind' in every evidence domain"),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "the credit's record carries ABOVE as types_above; a nucleotide search's possible readings are "
              'two per type of KINDS'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              "the return form: a type is a choice among KINDS, the database's own values are not returned; "
              'the uncharacterized hits go up as counts, a best value and families'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              "the head's own view of each target carries the uncharacterized counts beside the candidates"),
             ('episodes/gene_annotation/feature_calling/messages/final_to_parent.py',
              'the return forms of a feature call and of a waiting claim: type a choice among KINDS, strand '
              "a choice among STRANDS ('.' when the call names none)"),
             ('episodes/gene_annotation/messages/final_to_parent.py',
              "the root's return forms of a feature call and of a waiting claim: type a choice among KINDS, "
              'strand a choice among STRANDS'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'sequence_homology_rows: the parent keeps the matched type counts, the unmapped count and the '
              "untyped count on each candidate's row; they enter no score")),
 'leads_to': (('grading/lessons/blast_claims/place_labels/sorting_annotations_into_calls_by_meaning.py',
               'where outside words are not a closed vocabulary: the wordings of positive names are sorted '
               "into calls by a model's reading of meaning, not by a table"),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'how the nesting by type is read in scoring: a whole has the support of its parts, and nested '
               'candidates never compete'),
              ('grading/lessons/candidate_measurements/candidate_table/facts_beside_the_scores_that_enter_no_credit.py',
               'where the matched types, the unmatched and untyped counts and the labels of ignorance are '
               'counted beside each candidate and enter no credit'),
              ('episodes/lessons/gene_annotation/reading_a_return_as_controlled_data.py',
               "why a parent keeps of a child's return only numbers, flags, record references and rows read "
               'by its own functions, so that no free text a model wrote reaches its decisions or its '
               'scoring'))}
