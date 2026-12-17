LESSON = {'topic': 'When two located statements are one candidate, a whole and its part, rivals, or none of these: '
          'yes-or-no rules on the letters they share, their type, strand and frame, with the degrees left to '
          'the scores; and the candidates settled from all the statements held, whatever their order',
 'use_when': 'candidates that are a kind of thing at a place (a feature on a sequence, a region of a text, '
             'an interval of time) called by several tools that differ a little in where they put it; '
             'deciding when two calls are the same candidate so that small differences refine one candidate '
             'instead of making two; deciding which candidates compete for the same place and which may '
             'overlap without notice; matching a tool that counts an end mark with one that cannot see it',
 'files': ('credit.py', 'messages/internal_summary.py'),
 'says': 'Whether two located statements are one candidate, a whole and its part, rivals, or none of these '
         'is decided by yes-or-no rules on the letters they share, their type, their strand and their frame: '
         'two calls are one slot or they are not, a claim is in a slot or it is not, two slots are rivals or '
         'they are not, and rivals are judged against each other as units. The degrees are in the scores. '
         'The slots are then settled from all the statements held, whatever the order they came in.\n'
         '\n'
         "A statement has a 'kind', 'segments' (start and end, zero-based, the end not included; start is "
         'always the lower position whatever the strand; several segments when it is read from joined '
         "stretches) and a 'strand' ('+', '-', or '.' when it names none). The measures: positions (its "
         'segments as a tuple, equal tuples being the same positions), low and high (its lowest position and '
         "the one after its highest), letters (the sum of its segments' lengths), shared_letters (the "
         'overlap summed over every pair of segments, type and strand not looked at), inside (each segment '
         'of one lies in one segment of the other; a segment spanning the gap between two is not inside), '
         'strands_agree (the same strand, or either names none, so a statement that does not say its strand '
         "can be the same feature as, sit in, or lie within one that does), same_frame (each statement's "
         'letters read before the first shared letter in reading order differ by a multiple of 3; it needs '
         'shared letters and reads the strand from the first, so its callers ask it only for two statements '
         'read in codons on named strands).\n'
         '\n'
         'ONE CANDIDATE. same_reading: one type, strands that agree, at least one shared letter, and, both '
         'read in codons on named strands, one frame; it asks no share of the length, and is used where '
         "saying the same of the same letters is what counts (a search's hits that read their shared letters "
         'alike are gathered into one statement; a waiting claim earns only over earlier claims of its '
         'reading). same_slot, for two calls that claim both ends: the same reading, and then two coding '
         'calls on named strands are one slot whatever their share, because separate genes do not overlap in '
         'one frame; any other type, and a coding call with no strand, must share at least SAME_SHARE (0.8) '
         'of the letters of the LONGER call, of the longer because a feature can lie wholly inside another '
         'of its type and be another feature. Two calls can differ a little (200-500 against 197-503) and '
         'still be one feature, so sameness needs a threshold of overlap, and for coding features a frame. '
         'SAME_SHARE is a tolerance inside the scoring: higher keeps more near calls apart, lower joins more '
         'into one.\n'
         '\n'
         'A WHOLE AND ITS PART. within is by type, not by size (the lesson on nested candidates); nested '
         'asks it both ways, and a whole and its part are never rivals.\n'
         '\n'
         'RIVALS. rivals: only slots of what a stretch is made into compete (COMPETING: gene, coding '
         'sequence, tRNA, rRNA), and two that are one slot or nested never do. When either is a tRNA or an '
         "rRNA (RNA_UNITS) they are rivals if they share more than RNA_SHARE (half) of the RNA gene's "
         'letters, of the shorter when both are; any other two are rivals if they share RIVAL_LETTERS (60) '
         'letters or more. Strands are not looked at, so a gene on the other strand can be a rival. Other '
         'RNA genes, regulatory elements, transcription units, mobile elements, repeats and the parts of a '
         'protein have no rivals. Why: rivals are to capture anything that conflicts; reading frames never '
         'overlap in a mammal, almost never in bacteria and archaea, and often in a virus, especially on '
         'opposite strands; a different frame allows complete overlap; a few shared letters between '
         'neighbours are normal; regulatory elements and domains are marked with no rival notice. 60 is the '
         'length above which overlaps of genes of one direction in bacteria and archaea were found to be '
         'wrong start codons (Palleja, Harrington and Bork 2008), and it lies above 84 per cent of the gene '
         'overlaps of viruses (Schlub and Holmes 2020). RNA genes have their own share because a tRNA is '
         'about 75 letters, so 60 letters would notice almost nothing; the half is a setting (higher notices '
         'fewer conflicts of RNA genes, lower more). These cutoffs decide only which pair a test is paid for '
         'telling apart and which rivals a row lists; no choice of an Episode turns on them. A rival is no '
         'verdict: overlap_facts keeps with each rival of a row the plain facts (shared_letters, same_type, '
         'same_strand, which needs both strands named and equal, and same_frame) for whoever judges the pair '
         'later, when the organism is known; a gene inside another in a different frame (phage phiX174 gene '
         'E in gene D) shows same_strand true and same_frame false.\n'
         '\n'
         'AN END AT THE STOP CODON. stated_to_the_stop_codon moves a coding statement that claims the end it '
         "is read to (the upper end on '+', the lower on '-') and ends one codon before a stop codon over "
         "that codon (on '-' with the stops reverse-complemented, and only with three letters before it); a "
         'statement already ending with a stop, or of another type, is as it was. A protein alignment that '
         "reaches the last residue of a known protein ends before the stop codon, while a gene finder's call "
         'includes it; stated as they come the two ends are three letters apart and such a claim never sits '
         "in the call's slot. feature_table applies it under the genetic code held, so only once a test made "
         'under a code is held.\n'
         '\n'
         'SETTLED WHATEVER THE ORDER. In target_table the calls are gathered into slots first, from all the '
         'statements held: two calls of one slot in one group, and calls joined through a chain of such '
         'pairs. Each slot keeps every position called for it as a version with the weighted support of the '
         'calls that stated exactly it, and takes the positions of the best supported (the earliest on a '
         'tie), so a later, better supported call moves it; its strand is the strand its calls name. The '
         'same records always give the same slots, positions, scores and waiting claims, except where a tie '
         'is broken by which came first. Grouped in arrival order, calls of one gene that came apart would '
         'stay two rows after a later call bridged them; settled from everything held, the bridge joins '
         'them. The slots need not be perfect in one go: what matters is that they are the right units for '
         'later findings, and refinement comes through the iterations of the credit. Its cost is that the '
         'credit can step down when a join removes an entry. positions also matches a held feature record to '
         "a slot's version (feature_refs) and lets the step that keeps feature records see whether a "
         "record's positions moved; that step translates a coding row only when its letters are a multiple "
         'of three.',
 'shows': 'from function_library.grading.feature_candidates import overlap_facts, rivals, same_slot, '
          'stated_to_the_stop_codon, within\n'
          '\n'
          "def at(kind, start, end, strand='+', ends=True):\n"
          "    return {'kind': kind, 'strand': strand, 'segments': [{'start': start, 'end': end}],\n"
          "            'claims_start': ends, 'claims_end': ends}\n"
          '\n'
          '# Two coding calls on one strand that read their shared letters in one frame are one candidate, '
          'whatever their share.\n'
          "assert same_slot(at('CDS', 0, 300), at('CDS', 150, 600))\n"
          '# Shifted by one letter they read another frame: two candidates, and with 60 shared letters or '
          'more, rivals.\n'
          "assert not same_slot(at('CDS', 0, 300), at('CDS', 1, 301)) and rivals(at('CDS', 0, 300), "
          "at('CDS', 1, 301))\n"
          "assert overlap_facts(at('CDS', 0, 300), at('CDS', 1, 301)) == {\n"
          "    'shared_letters': 299, 'same_type': True, 'same_strand': True, 'same_frame': False}\n"
          '# Other types need a share of the longer call; a short overlap of neighbours is no conflict.\n'
          "assert same_slot(at('tRNA', 0, 75), at('tRNA', 2, 76)) and not rivals(at('CDS', 0, 300), "
          "at('CDS', 250, 601))\n"
          '# Nesting is by type: a peptide in frame inside a coding sequence is within it; two coding '
          'sequences never nest.\n'
          "assert within(at('mature_peptide', 30, 120), at('CDS', 0, 300)) and not within(at('CDS', 30, "
          "120), at('CDS', 0, 300))\n"
          '# A protein alignment that stops one codon before a stop codon is stated at the stop codon.\n'
          "sequence = 'ATG' + 'GCA' * 3 + 'TAA' + 'GGG'\n"
          "(moved,) = stated_to_the_stop_codon([at('CDS', 0, 12)], sequence, ['TAA', 'TAG', 'TGA'])\n"
          "assert moved['segments'] == [{'start': 0, 'end': 15}]\n",
 'runs': 'python',
 'seen_in': (('grading/feature_candidates.py',
              'positions, low, high, letters, shared_letters, inside, strands_agree, same_frame, '
              'same_reading, same_slot, rivals, overlap_facts, stated_to_the_stop_codon; _groups and _slot '
              'settle the slots from all the calls held'),
             ('grading/feature_types.py', 'the types read in codons and the hierarchy the rules read'),
             ('grading/blast_claims.py',
              "same_reading and shared_letters used to gather a search's hits into places"),
             ('tools/feature_record_keeping.py',
              'positions and letters used to keep one feature record per slot and to see whether it moved')),
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/rivals_kept_and_told_apart.py',
               'the Episode that keeps rivals and is paid for telling the leading pair apart, and what its '
               'model sees of them'),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               'how a whole has the support of its parts, and how claims sit in a slot or wait'),
              ('grading/lessons/feature_candidates/held_readings/one_reading_of_the_whole_sequence_weighed_by_the_organism.py',
               'the genetic code held, under which stop codons are read and gene findings are weighed'),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'the credit paid over these slots, and the step down when a join removes an entry'))}
